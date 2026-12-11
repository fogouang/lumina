"""
Service du blog : lecture publique et gestion admin.
"""

import re
import unicodedata
from datetime import datetime, timezone
from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.blog.models import Article
from app.modules.blog.schemas import (
    ArticleAdmin,
    ArticleCreate,
    ArticleDetail,
    ArticleListItem,
    ArticleListResponse,
    ArticleUpdate,
    SitemapEntry,
)
from app.shared.exceptions.http import BadRequestException, NotFoundException

WORDS_PER_MINUTE = 200


def slugify(text: str) -> str:
    """« Tâche 3 : exemples corrigés » → « tache-3-exemples-corriges »."""
    normalized = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "-", normalized.lower()).strip("-")[:200]


def reading_minutes(content_md: str) -> int:
    return max(1, round(len(content_md.split()) / WORDS_PER_MINUTE))


class BlogService:
    def __init__(self, db: AsyncSession):
        self.db = db

    # ── Public ────────────────────────────────────────────────────

    def _published(self):
        return select(Article).where(Article.status == "published", Article.published_at.is_not(None))

    async def list_published(self, theme: str | None, limit: int, offset: int) -> ArticleListResponse:
        query = self._published()
        count_query = select(func.count(Article.id)).where(
            Article.status == "published", Article.published_at.is_not(None)
        )
        if theme:
            query = query.where(Article.theme == theme)
            count_query = count_query.where(Article.theme == theme)

        rows = await self.db.execute(query.order_by(Article.published_at.desc()).limit(limit).offset(offset))
        total = (await self.db.execute(count_query)).scalar_one()
        return ArticleListResponse(
            items=[ArticleListItem.model_validate(a, from_attributes=True) for a in rows.scalars().all()],
            total=total,
        )

    async def get_published(self, slug: str) -> ArticleDetail:
        article = (await self.db.execute(self._published().where(Article.slug == slug))).scalar_one_or_none()
        if not article:
            raise NotFoundException(resource="Article", identifier=slug)

        # Page principale du thème (maillage interne du cluster)
        pillar = None
        if not article.is_pillar:
            pillar_row = await self.db.execute(
                self._published()
                .where(Article.theme == article.theme, Article.is_pillar == True)  # noqa: E712
                .order_by(Article.published_at.desc())
                .limit(1)
            )
            pillar_article = pillar_row.scalar_one_or_none()
            pillar = ArticleListItem.model_validate(pillar_article, from_attributes=True) if pillar_article else None

        # 3 articles liés du même thème
        related_rows = await self.db.execute(
            self._published()
            .where(Article.theme == article.theme, Article.id != article.id, Article.is_pillar == False)  # noqa: E712
            .order_by(Article.published_at.desc())
            .limit(3)
        )

        detail = ArticleDetail.model_validate(article, from_attributes=True)
        detail.pillar = pillar
        detail.related = [ArticleListItem.model_validate(a, from_attributes=True) for a in related_rows.scalars().all()]
        return detail

    async def sitemap(self) -> list[SitemapEntry]:
        rows = await self.db.execute(self._published().order_by(Article.published_at.desc()))
        return [SitemapEntry(path=f"/blog/{a.slug}", lastmod=a.updated_at) for a in rows.scalars().all()]

    # ── Admin ─────────────────────────────────────────────────────

    async def list_all(self) -> list[ArticleAdmin]:
        rows = await self.db.execute(select(Article).order_by(Article.updated_at.desc()))
        return [ArticleAdmin.model_validate(a, from_attributes=True) for a in rows.scalars().all()]

    async def _get_or_404(self, article_id: UUID) -> Article:
        article = await self.db.get(Article, article_id)
        if not article:
            raise NotFoundException(resource="Article", identifier=str(article_id))
        return article

    async def get(self, article_id: UUID) -> ArticleAdmin:
        return ArticleAdmin.model_validate(await self._get_or_404(article_id), from_attributes=True)

    async def _assert_slug_free(self, slug: str, exclude_id: UUID | None = None) -> None:
        query = select(Article.id).where(Article.slug == slug)
        if exclude_id:
            query = query.where(Article.id != exclude_id)
        if (await self.db.execute(query)).scalar_one_or_none():
            raise BadRequestException(detail=f"L'adresse « {slug} » est déjà utilisée par un autre article.")

    async def create(self, data: ArticleCreate) -> ArticleAdmin:
        slug = slugify(data.slug or data.title)
        if not slug:
            raise BadRequestException(detail="Impossible de générer l'adresse de l'article à partir du titre.")
        await self._assert_slug_free(slug)

        article = Article(**data.model_dump(exclude={"slug"}), slug=slug, reading_minutes=reading_minutes(data.content_md))
        if data.status == "published":
            article.published_at = datetime.now(timezone.utc)
        self.db.add(article)
        await self.db.commit()
        await self.db.refresh(article)
        return ArticleAdmin.model_validate(article, from_attributes=True)

    async def update(self, article_id: UUID, data: ArticleUpdate) -> ArticleAdmin:
        article = await self._get_or_404(article_id)
        changes = data.model_dump(exclude_unset=True)

        if "slug" in changes:
            new_slug = slugify(changes.pop("slug") or article.title)
            await self._assert_slug_free(new_slug, exclude_id=article.id)
            article.slug = new_slug

        for field, value in changes.items():
            setattr(article, field, value)

        if "content_md" in changes:
            article.reading_minutes = reading_minutes(article.content_md)
        # Première publication : on fixe la date ; elle ne change plus ensuite
        if article.status == "published" and article.published_at is None:
            article.published_at = datetime.now(timezone.utc)

        await self.db.commit()
        await self.db.refresh(article)
        return ArticleAdmin.model_validate(article, from_attributes=True)

    async def delete(self, article_id: UUID) -> None:
        article = await self._get_or_404(article_id)
        await self.db.delete(article)
        await self.db.commit()