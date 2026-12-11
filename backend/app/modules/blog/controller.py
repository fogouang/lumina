"""
Routes du blog : lecture publique (sans connexion) et gestion par l'admin.
"""

from uuid import UUID

from fastapi import APIRouter, Query

from app.modules.blog.schemas import (
    ArticleAdmin,
    ArticleCreate,
    ArticleDetail,
    ArticleListResponse,
    ArticleUpdate,
    SitemapEntry,
)
from app.modules.blog.service import BlogService
from app.shared.database.session import DbSession
from app.shared.dependencies import CurrentPlatformAdmin
from app.shared.schemas.responses import SuccessResponse

router = APIRouter(prefix="/blog", tags=["Blog"])


# ── Admin (déclarées avant les routes publiques à paramètre) ──────

@router.get("/admin/articles", response_model=SuccessResponse[list[ArticleAdmin]], summary="[Admin] Tous les articles")
async def admin_list(db: DbSession, admin: CurrentPlatformAdmin):
    return SuccessResponse(data=await BlogService(db).list_all(), message="Articles récupérés")


@router.get("/admin/articles/{article_id}", response_model=SuccessResponse[ArticleAdmin], summary="[Admin] Un article")
async def admin_get(article_id: UUID, db: DbSession, admin: CurrentPlatformAdmin):
    return SuccessResponse(data=await BlogService(db).get(article_id), message="Article récupéré")


@router.post("/admin/articles", response_model=SuccessResponse[ArticleAdmin], summary="[Admin] Créer un article")
async def admin_create(data: ArticleCreate, db: DbSession, admin: CurrentPlatformAdmin):
    return SuccessResponse(data=await BlogService(db).create(data), message="Article créé")


@router.patch("/admin/articles/{article_id}", response_model=SuccessResponse[ArticleAdmin], summary="[Admin] Modifier un article")
async def admin_update(article_id: UUID, data: ArticleUpdate, db: DbSession, admin: CurrentPlatformAdmin):
    return SuccessResponse(data=await BlogService(db).update(article_id, data), message="Article mis à jour")


@router.delete("/admin/articles/{article_id}", response_model=SuccessResponse[dict], summary="[Admin] Supprimer un article")
async def admin_delete(article_id: UUID, db: DbSession, admin: CurrentPlatformAdmin):
    await BlogService(db).delete(article_id)
    return SuccessResponse(data={"deleted": True}, message="Article supprimé")


# ── Public ────────────────────────────────────────────────────────

@router.get("/articles", response_model=SuccessResponse[ArticleListResponse], summary="Articles publiés")
async def list_articles(
    db: DbSession,
    theme: str | None = Query(default=None),
    limit: int = Query(default=12, ge=1, le=50),
    offset: int = Query(default=0, ge=0),
):
    return SuccessResponse(data=await BlogService(db).list_published(theme, limit, offset), message="Articles récupérés")


@router.get("/sitemap", response_model=SuccessResponse[list[SitemapEntry]], summary="Adresses du blog pour le sitemap")
async def sitemap(db: DbSession):
    return SuccessResponse(data=await BlogService(db).sitemap(), message="Sitemap récupéré")


@router.get("/articles/{slug}", response_model=SuccessResponse[ArticleDetail], summary="Un article publié")
async def get_article(slug: str, db: DbSession):
    return SuccessResponse(data=await BlogService(db).get_published(slug), message="Article récupéré")