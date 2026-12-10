"""
Service de la remise à niveau : catalogue, fiches, résultats et points faibles.
"""

import math
from collections import Counter
from datetime import date, datetime, timezone

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.corrections.prompts import GRAMMAR_NOTIONS
from app.modules.lessons.content import FAMILIES, load_lessons
from app.modules.lessons.models import LessonProgress
from app.modules.lessons.schemas import (
    LessonCatalog,
    LessonDetail,
    LessonFamily,
    LessonProgressResponse,
    LessonSummary,
    WeakPoint,
)
from app.modules.users.models import User
from app.shared.enums import UserRole
from app.shared.exceptions.http import ForbiddenException, NotFoundException

LOCKED_MESSAGE = "Cette leçon est réservée aux abonnés. Abonnez-vous pour accéder à toute la remise à niveau."
WEAK_POINTS_LIMIT = 3


class LessonService:
    def __init__(self, db: AsyncSession):
        self.db = db

    # ── Accès ─────────────────────────────────────────────────────

    async def has_full_access(self, user: User) -> bool:
        """Tout est ouvert aux admins et aux abonnements payés actifs. L'essai a un avant-goût."""
        if user.role == UserRole.PLATFORM_ADMIN:
            return True
        from app.modules.subscriptions.models import Subscription

        result = await self.db.execute(
            select(Subscription.id)
            .where(
                Subscription.user_id == user.id,
                Subscription.is_active == True,  # noqa: E712
                Subscription.is_trial == False,  # noqa: E712
                Subscription.end_date >= date.today(),
            )
            .limit(1)
        )
        return result.scalar_one_or_none() is not None

    def _get_lesson_or_404(self, notion: str) -> dict:
        lesson = load_lessons().get(notion)
        if not lesson:
            raise NotFoundException(resource="Lesson", identifier=notion)
        return lesson

    async def _assert_access(self, user: User, lesson: dict) -> None:
        if not lesson.get("free_preview") and not await self.has_full_access(user):
            raise ForbiddenException(detail=LOCKED_MESSAGE)

    async def _progress_by_notion(self, user_id) -> dict[str, LessonProgress]:
        result = await self.db.execute(select(LessonProgress).where(LessonProgress.user_id == user_id))
        return {p.notion: p for p in result.scalars().all()}

    # ── Catalogue ─────────────────────────────────────────────────

    async def catalog(self, user: User) -> LessonCatalog:
        lessons = load_lessons()
        full_access = await self.has_full_access(user)
        progress = await self._progress_by_notion(user.id)

        families: list[LessonFamily] = []
        for key, label in FAMILIES.items():
            items = []
            for lesson in lessons.values():
                if lesson.get("family") != key:
                    continue
                p = progress.get(lesson["notion"])
                items.append(
                    LessonSummary(
                        notion=lesson["notion"],
                        title=lesson["title"],
                        duration_minutes=lesson.get("duration_minutes", 4),
                        free_preview=bool(lesson.get("free_preview")),
                        locked=not full_access and not lesson.get("free_preview"),
                        best_score=p.best_score if p else None,
                        total=p.total if p else len(lesson.get("exercises", [])),
                        completed=bool(p and p.completed_at),
                    )
                )
            if items:
                families.append(LessonFamily(key=key, label=label, lessons=items))

        weak_points = await self.weak_points(user, lessons, full_access)
        return LessonCatalog(has_full_access=full_access, families=families, weak_points=weak_points)

    # ── Fiche ─────────────────────────────────────────────────────

    async def get_lesson(self, user: User, notion: str) -> LessonDetail:
        lesson = self._get_lesson_or_404(notion)
        await self._assert_access(user, lesson)
        progress = (await self._progress_by_notion(user.id)).get(notion)
        data = {k: v for k, v in lesson.items() if k != "free_preview"}
        return LessonDetail.model_validate({**data, "best_score": progress.best_score if progress else None})

    # ── Résultat des exercices ────────────────────────────────────

    async def save_result(self, user: User, notion: str, score: int, total: int) -> LessonProgressResponse:
        lesson = self._get_lesson_or_404(notion)
        await self._assert_access(user, lesson)

        progress = (await self._progress_by_notion(user.id)).get(notion)
        if progress is None:
            progress = LessonProgress(user_id=user.id, notion=notion, best_score=0, last_score=0, attempts=0)
            self.db.add(progress)

        score = min(score, total)
        progress.attempts = (progress.attempts or 0) + 1
        progress.last_score = score
        progress.total = total
        progress.best_score = max(progress.best_score or 0, score)
        # Notion acquise à partir de 80 % de bonnes réponses (4/5)
        if progress.completed_at is None and score >= math.ceil(total * 0.8):
            progress.completed_at = datetime.now(timezone.utc)

        await self.db.commit()
        return LessonProgressResponse(
            notion=notion,
            best_score=progress.best_score,
            last_score=progress.last_score,
            attempts=progress.attempts,
            completed=progress.completed_at is not None,
        )

    # ── Points faibles ────────────────────────────────────────────

    async def weak_points(self, user: User, lessons: dict, full_access: bool) -> list[WeakPoint]:
        """Notions les plus fautives dans toutes les corrections EE de l'élève."""
        from app.modules.exam_attempts.models import ExamAttempt
        from app.modules.public_expression.models import WrittenExpressionSimulatorAttempt
        from app.modules.written_expressions.models import WrittenExpression, WrittenExpressionAICorrection

        counts: Counter = Counter()

        def add(items) -> None:
            for item in items or []:
                if isinstance(item, dict) and item.get("notion"):
                    counts[item["notion"]] += 1

        # Simulateur
        sim = await self.db.execute(
            select(WrittenExpressionSimulatorAttempt.corrections_json).where(
                WrittenExpressionSimulatorAttempt.student_id == user.id
            )
        )
        for (items,) in sim.all():
            add(items)

        # Séries : les 3 tâches partagent la même liste d'erreurs, on n'en compte qu'une par tentative
        series = await self.db.execute(
            select(WrittenExpression.attempt_id, WrittenExpressionAICorrection.corrections_json)
            .join(WrittenExpressionAICorrection, WrittenExpressionAICorrection.expression_id == WrittenExpression.id)
            .join(ExamAttempt, ExamAttempt.id == WrittenExpression.attempt_id)
            .where(ExamAttempt.user_id == user.id)
        )
        seen = set()
        for attempt_id, data in series.all():
            if attempt_id in seen:
                continue
            seen.add(attempt_id)
            add(data.get("corrections", []) if isinstance(data, dict) else data)

        points = []
        for notion, count in counts.most_common(WEAK_POINTS_LIMIT):
            lesson = lessons.get(notion)
            points.append(
                WeakPoint(
                    notion=notion,
                    title=lesson["title"] if lesson else GRAMMAR_NOTIONS.get(notion, notion),
                    error_count=count,
                    available=lesson is not None,
                    locked=bool(lesson) and not full_access and not lesson.get("free_preview"),
                )
            )
        return points