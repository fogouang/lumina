"""
Articles du blog : rédigés et publiés depuis l'admin.
"""

from datetime import datetime

from sqlalchemy import Boolean, DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.shared.database.base import BaseModel


class Article(BaseModel):
    __tablename__ = "blog_articles"

    slug: Mapped[str] = mapped_column(String(200), unique=True, nullable=False, index=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)  # H1
    seo_title: Mapped[str] = mapped_column(String(70), nullable=False)  # balise <title>, 60 caractères visés
    meta_description: Mapped[str] = mapped_column(String(170), nullable=False)  # 140 à 155 caractères visés
    excerpt: Mapped[str] = mapped_column(String(400), nullable=False, default="")  # résumé des cartes
    focus_keyword: Mapped[str | None] = mapped_column(String(120), nullable=True)  # suivi SEO, non affiché

    # ecrit | oral | comprehension | examen
    theme: Mapped[str] = mapped_column(String(30), nullable=False, index=True)
    is_pillar: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)  # page principale du thème

    content_md: Mapped[str] = mapped_column(Text, nullable=False, default="")
    cover_image_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    cover_alt: Mapped[str | None] = mapped_column(String(200), nullable=True)
    author_name: Mapped[str] = mapped_column(String(100), nullable=False, default="Équipe OCanada")
    reading_minutes: Mapped[int] = mapped_column(Integer, nullable=False, default=1)

    # draft | published
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="draft", index=True)
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True, index=True)