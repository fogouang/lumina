"""
Schémas du blog.
"""

from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import Field

from app.shared.schemas.base import BaseSchema

Theme = Literal["ecrit", "oral", "comprehension", "examen"]
Status = Literal["draft", "published"]


class ArticleListItem(BaseSchema):
    slug: str
    title: str
    excerpt: str
    theme: str
    is_pillar: bool
    cover_image_url: str | None = None
    cover_alt: str | None = None
    reading_minutes: int
    published_at: datetime | None = None
    updated_at: datetime


class ArticleListResponse(BaseSchema):
    items: list[ArticleListItem]
    total: int


class ArticleDetail(ArticleListItem):
    seo_title: str
    meta_description: str
    content_md: str
    author_name: str
    pillar: ArticleListItem | None = None  # page principale du thème (si ce n'est pas elle)
    related: list[ArticleListItem] = Field(default_factory=list)


class ArticleAdmin(BaseSchema):
    id: UUID
    slug: str
    title: str
    seo_title: str
    meta_description: str
    excerpt: str
    focus_keyword: str | None = None
    theme: str
    is_pillar: bool
    content_md: str
    cover_image_url: str | None = None
    cover_alt: str | None = None
    author_name: str
    reading_minutes: int
    status: str
    published_at: datetime | None = None
    created_at: datetime
    updated_at: datetime


class ArticleCreate(BaseSchema):
    title: str = Field(min_length=5, max_length=200)
    slug: str | None = Field(default=None, max_length=200)  # généré depuis le titre si vide
    seo_title: str = Field(min_length=5, max_length=70)
    meta_description: str = Field(min_length=50, max_length=170)
    excerpt: str = Field(default="", max_length=400)
    focus_keyword: str | None = Field(default=None, max_length=120)
    theme: Theme
    is_pillar: bool = False
    content_md: str = ""
    cover_image_url: str | None = Field(default=None, max_length=500)
    cover_alt: str | None = Field(default=None, max_length=200)
    author_name: str = Field(default="Équipe OCanada", max_length=100)
    status: Status = "draft"


class ArticleUpdate(BaseSchema):
    title: str | None = Field(default=None, min_length=5, max_length=200)
    slug: str | None = Field(default=None, max_length=200)
    seo_title: str | None = Field(default=None, min_length=5, max_length=70)
    meta_description: str | None = Field(default=None, min_length=50, max_length=170)
    excerpt: str | None = Field(default=None, max_length=400)
    focus_keyword: str | None = Field(default=None, max_length=120)
    theme: Theme | None = None
    is_pillar: bool | None = None
    content_md: str | None = None
    cover_image_url: str | None = Field(default=None, max_length=500)
    cover_alt: str | None = Field(default=None, max_length=200)
    author_name: str | None = Field(default=None, max_length=100)
    status: Status | None = None


class SitemapEntry(BaseSchema):
    path: str  # ex. /blog/expression-ecrite-tcf-canada-13-20
    lastmod: datetime