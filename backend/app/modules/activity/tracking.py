"""
Suivi des étudiants : vue admin (tous) et ambassadeur (ses filleuls).

Même définition de l'activité que la carte « Mon assiduité » (ActivityService) :
réponses CO/CE, expressions en série, simulateurs EE et EO.
Toutes les données sont calculées en quelques requêtes groupées (pas une par élève).
"""

from __future__ import annotations

import uuid
from collections import defaultdict
from datetime import date, datetime, time, timedelta

from sqlalchemy import func, select, union_all
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.activity.schemas import (
    ActivityDay,
    AttemptTrackingItem,
    OralExpressionTrackingItem,
    SeriesTrackingItem,
    SkillStats,
    StudentTrackingDetail,
    StudentTrackingRow,
    SubscriptionInfo,
    WrittenExpressionTrackingItem,
)
from app.shared.exceptions.http import NotFoundException
from app.modules.activity.service import TZ, _local_day
from app.modules.users.models import User, UserRole

# Seuils décidés : abonnement d'un mois, il faut pousser l'élève à travailler
ACTIVE_MAX_IDLE_DAYS = 1      # aujourd'hui ou hier
FOLLOW_UP_IDLE_DAYS = 2       # à relancer
RECENT_DAYS = 7               # fenêtre « jours actifs récents »
DETAIL_HEATMAP_WEEKS = 8      # calendrier de la fiche détailléelist_students

# Ordre d'affichage : les cas à traiter d'abord
STATUS_RANK = {"inactive": 0, "follow_up": 1, "never_started": 2, "active": 3}


def _status(last_activity: date | None, today: date) -> tuple[str, int | None]:
    if last_activity is None:
        return "never_started", None
    idle = (today - last_activity).days
    if idle <= ACTIVE_MAX_IDLE_DAYS:
        return "active", idle
    if idle <= FOLLOW_UP_IDLE_DAYS:
        return "follow_up", idle
    return "inactive", idle


def _stats(entries: list[tuple[datetime | None, float | None]]) -> SkillStats:
    """entries : (date, score) ; le score peut manquer (production pas encore corrigée)."""
    if not entries:
        return SkillStats()
    ordered = sorted(entries, key=lambda e: e[0] or datetime.min.replace(tzinfo=TZ))
    scores = [s for _, s in ordered if s is not None]
    if not scores:
        return SkillStats(count=len(ordered))
    return SkillStats(
        count=len(ordered),
        last_score=round(scores[-1], 1),
        best_score=round(max(scores), 1),
        average=round(sum(scores) / len(scores), 1),
        trend=round(scores[-1] - scores[-2], 1) if len(scores) >= 2 else None,
    )


class StudentTrackingService:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def list_students(
        self,
        referrer_id: uuid.UUID | None = None,
        user_id: uuid.UUID | None = None,
    ) -> list[StudentTrackingRow]:
        """Tous les étudiants (admin), les filleuls d'un ambassadeur, ou un seul étudiant."""
        stmt = select(User).where(User.role == UserRole.STUDENT)
        if referrer_id is not None:
            stmt = stmt.where(User.referred_by_user_id == referrer_id)
        if user_id is not None:
            stmt = stmt.where(User.id == user_id)
        users = list((await self.db.execute(stmt)).scalars().all())
        if not users:
            return []

        ids = [u.id for u in users]
        today = datetime.now(TZ).date()

        subscriptions = await self._current_subscriptions(ids)
        last_activity, recent_days = await self._activity(ids, today)
        comprehension = await self._comprehension(ids)
        written = await self._written_expressions(ids)
        oral = await self._oral_expressions(ids)
        referrers = (
            await self._referrer_names({u.referred_by_user_id for u in users if u.referred_by_user_id})
            if referrer_id is None
            else {}
        )

        rows: list[StudentTrackingRow] = []
        for u in users:
            status, idle = _status(last_activity.get(u.id), today)
            sub = subscriptions.get(u.id)
            rows.append(
                StudentTrackingRow(
                    user_id=u.id,
                    first_name=u.first_name,
                    last_name=u.last_name,
                    phone=u.phone,
                    email=u.email,
                    registered_at=u.created_at,
                    referrer_name=referrers.get(u.referred_by_user_id),
                    status=status,
                    last_activity_date=last_activity.get(u.id),
                    days_idle=idle,
                    active_days_last_7=recent_days.get(u.id, 0),
                    subscription=(
                        SubscriptionInfo(
                            is_trial=sub.is_trial,
                            start_date=sub.start_date,
                            end_date=sub.end_date,
                            days_left=(sub.end_date - today).days,
                        )
                        if sub
                        else None
                    ),
                    co=_stats(comprehension[u.id]["co"]),
                    ce=_stats(comprehension[u.id]["ce"]),
                    ee=_stats(written.get(u.id, [])),
                    eo=_stats(oral.get(u.id, [])),
                )
            )

        # Les cas à traiter d'abord, puis les abonnements qui expirent le plus tôt
        rows.sort(
            key=lambda r: (
                STATUS_RANK[r.status],
                r.subscription.days_left if r.subscription else 9999,
            )
        )
        return rows

    # ------------------------------------------------------------------
    # Fiche détaillée
    # ------------------------------------------------------------------

    async def get_student_detail(
        self, user_id: uuid.UUID, referrer_id: uuid.UUID | None = None,
    ) -> StudentTrackingDetail:
        """Fiche d'un étudiant. Avec referrer_id, l'étudiant doit être un filleul de cet ambassadeur."""
        rows = await self.list_students(referrer_id=referrer_id, user_id=user_id)
        if not rows:
            raise NotFoundException(resource="Student", identifier=str(user_id))

        return StudentTrackingDetail(
            student=rows[0],
            heatmap=await self._heatmap(user_id),
            series=await self._series_detail(user_id),
            written_expressions=await self._written_detail(user_id),
            oral_expressions=await self._oral_detail(user_id),
        )

    async def _heatmap(self, user_id: uuid.UUID) -> list[ActivityDay]:
        """Calendrier en lecture seule : _activity_by_day ne crée aucune notification,
        contrairement à get_summary (qui notifierait l'élève à cause de l'admin)."""
        from app.modules.activity.service import ActivityService

        by_day = await ActivityService(self.db)._activity_by_day(user_id)
        today = datetime.now(TZ).date()
        monday = today - timedelta(days=today.weekday())
        start = monday - timedelta(weeks=DETAIL_HEATMAP_WEEKS - 1)
        return [
            ActivityDay(date=day, count=sum(by_day.get(day, {}).values()))
            for day in (start + timedelta(days=i) for i in range((today - start).days + 1))
        ]

    async def _series_detail(self, user_id: uuid.UUID) -> list[SeriesTrackingItem]:
        """Séries travaillées, avec chaque tentative (durée, scores CO/CE des modules passés)."""
        from app.modules.comprehension_answers.models import ComprehensionAnswer, ComprehensionResult
        from app.modules.exam_attempts.models import ExamAttempt
        from app.modules.questions.models import ComprehensionQuestion
        from app.modules.series.models import Series
        from app.shared.enums.questions import QuestionType

        attempts_result = await self.db.execute(
            select(ExamAttempt, Series.number, Series.title)
            .join(Series, Series.id == ExamAttempt.series_id)
            .where(ExamAttempt.user_id == user_id)
            .order_by(ExamAttempt.started_at.desc())
        )
        attempts = attempts_result.all()
        if not attempts:
            return []

        # Même règle que la liste : un module ne compte que s'il a été réellement passé
        module_was_taken = (
            select(ComprehensionAnswer.id)
            .join(ComprehensionQuestion, ComprehensionQuestion.id == ComprehensionAnswer.question_id)
            .where(
                ComprehensionAnswer.attempt_id == ComprehensionResult.attempt_id,
                ComprehensionQuestion.type == ComprehensionResult.type,
            )
            .exists()
        )
        results_result = await self.db.execute(
            select(ComprehensionResult)
            .join(ExamAttempt, ExamAttempt.id == ComprehensionResult.attempt_id)
            .where(ExamAttempt.user_id == user_id, module_was_taken)
        )
        results_by_attempt: dict = defaultdict(dict)
        for res in results_result.scalars().all():
            key = "co" if res.type == QuestionType.ORAL else "ce"
            results_by_attempt[res.attempt_id][key] = res

        series_map: dict = {}
        for attempt, number, title in attempts:
            res = results_by_attempt.get(attempt.id, {})
            co, ce = res.get("co"), res.get("ce")
            duration = (
                int((attempt.completed_at - attempt.started_at).total_seconds())
                if attempt.completed_at and attempt.status.value == "completed"
                else None
            )
            item = AttemptTrackingItem(
                attempt_id=attempt.id,
                status=attempt.status.value,
                started_at=attempt.started_at,
                completed_at=attempt.completed_at,
                duration_seconds=duration,
                co_score=co.score if co else None,
                co_correct=co.correct_count if co else None,
                co_total=co.total_questions if co else None,
                ce_score=ce.score if ce else None,
                ce_correct=ce.correct_count if ce else None,
                ce_total=ce.total_questions if ce else None,
            )
            entry = series_map.setdefault(
                attempt.series_id,
                {"number": number, "title": title, "attempts": []},
            )
            entry["attempts"].append(item)

        series: list[SeriesTrackingItem] = []
        for series_id, entry in series_map.items():
            items: list[AttemptTrackingItem] = entry["attempts"]
            co_scores = [a.co_score for a in items if a.co_score is not None]
            ce_scores = [a.ce_score for a in items if a.ce_score is not None]
            series.append(
                SeriesTrackingItem(
                    series_id=series_id,
                    series_number=entry["number"],
                    series_title=entry["title"],
                    attempts_count=len(items),
                    best_co=max(co_scores) if co_scores else None,
                    best_ce=max(ce_scores) if ce_scores else None,
                    last_attempt_at=items[0].started_at,
                    attempts=items,
                )
            )
        series.sort(key=lambda s: s.last_attempt_at, reverse=True)
        return series

    async def _written_detail(self, user_id: uuid.UUID) -> list[WrittenExpressionTrackingItem]:
        """EE du simulateur + EE en série (une entrée par tentative, note manuelle prioritaire)."""
        from app.modules.exam_attempts.models import ExamAttempt
        from app.modules.public_expression.models import WrittenExpressionSimulatorAttempt
        from app.modules.series.models import Series
        from app.modules.written_expressions.models import (
            WrittenExpression,
            WrittenExpressionAICorrection as AI,
            WrittenExpressionManualCorrection as Manual,
        )

        items: list[WrittenExpressionTrackingItem] = []

        sim_result = await self.db.execute(
            select(WrittenExpressionSimulatorAttempt).where(
                WrittenExpressionSimulatorAttempt.student_id == user_id
            )
        )
        for s in sim_result.scalars().all():
            items.append(
                WrittenExpressionTrackingItem(
                    source="simulator",
                    submitted_at=s.created_at,
                    overall_score=s.overall_score,
                    cecrl_level=s.cecrl_level,
                    structure_score=s.structure_score,
                    cohesion_score=s.cohesion_score,
                    vocabulary_score=s.vocabulary_score,
                    grammar_score=s.grammar_score,
                    task_score=s.task_score,
                    subject=(s.task1_instruction or "")[:120] or None,
                )
            )

        series_result = await self.db.execute(
            select(
                func.max(WrittenExpression.submitted_at),
                func.avg(func.coalesce(Manual.score, AI.overall_score)),
                func.max(AI.cecrl_level),
                func.avg(AI.structure_score),
                func.avg(AI.cohesion_score),
                func.avg(AI.vocabulary_score),
                func.avg(AI.grammar_score),
                func.avg(AI.task_score),
                func.max(Series.number),
            )
            .select_from(WrittenExpression)
            .join(ExamAttempt, ExamAttempt.id == WrittenExpression.attempt_id)
            .join(Series, Series.id == ExamAttempt.series_id)
            .outerjoin(AI, AI.expression_id == WrittenExpression.id)
            .outerjoin(Manual, Manual.expression_id == WrittenExpression.id)
            .where(ExamAttempt.user_id == user_id)
            .group_by(WrittenExpression.attempt_id)
        )

        def _f(v):
            return round(float(v), 1) if v is not None else None

        for submitted_at, overall, level, st, co, vo, gr, ta, number in series_result.all():
            items.append(
                WrittenExpressionTrackingItem(
                    source="series",
                    submitted_at=submitted_at,
                    overall_score=_f(overall),
                    cecrl_level=level,
                    structure_score=_f(st),
                    cohesion_score=_f(co),
                    vocabulary_score=_f(vo),
                    grammar_score=_f(gr),
                    task_score=_f(ta),
                    series_number=number,
                )
            )

        items.sort(key=lambda i: i.submitted_at, reverse=True)
        return items

    async def _oral_detail(self, user_id: uuid.UUID) -> list[OralExpressionTrackingItem]:
        from app.modules.expression_orale.models import ExpressionOraleAttempt
        from app.modules.series.models import Series

        result = await self.db.execute(
            select(ExpressionOraleAttempt, Series.number)
            .outerjoin(Series, Series.id == ExpressionOraleAttempt.series_id)
            .where(ExpressionOraleAttempt.student_id == user_id)
            .order_by(ExpressionOraleAttempt.completed_at.desc())
        )
        return [
            OralExpressionTrackingItem(
                completed_at=eo.completed_at,
                task_number=eo.task_number,
                total_score=eo.total_score,
                capped=eo.capped,
                spoken_duration_seconds=eo.spoken_duration_seconds,
                series_number=number,
            )
            for eo, number in result.all()
        ]
        
    # ------------------------------------------------------------------
    # Requêtes groupées
    # ------------------------------------------------------------------

    async def _current_subscriptions(self, ids: list[uuid.UUID]) -> dict:
        """Abonnement actif le plus long de chaque élève (essai ou payé)."""
        from app.modules.subscriptions.models import Subscription

        result = await self.db.execute(
            select(Subscription)
            .where(Subscription.user_id.in_(ids), Subscription.is_active == True)  # noqa: E712
            .order_by(Subscription.end_date)
        )
        current: dict = {}
        for sub in result.scalars().all():
            current[sub.user_id] = sub  # trié par end_date : le dernier gagne
        return current

    async def _activity(
        self, ids: list[uuid.UUID], today: date,
    ) -> tuple[dict[uuid.UUID, date], dict[uuid.UUID, int]]:
        """Dernier jour d'activité et nombre de jours actifs sur les 7 derniers jours.
        Mêmes sources que ActivityService._activity_by_day."""
        from app.modules.comprehension_answers.models import ComprehensionAnswer
        from app.modules.exam_attempts.models import ExamAttempt
        from app.modules.expression_orale.models import ExpressionOraleAttempt
        from app.modules.oral_expressions.models import OralExpression
        from app.modules.public_expression.models import WrittenExpressionSimulatorAttempt
        from app.modules.written_expressions.models import WrittenExpression

        events = union_all(
            select(ExamAttempt.user_id.label("uid"), ComprehensionAnswer.answered_at.label("ts"))
            .select_from(ComprehensionAnswer)
            .join(ExamAttempt, ExamAttempt.id == ComprehensionAnswer.attempt_id)
            .where(ExamAttempt.user_id.in_(ids)),
            select(ExamAttempt.user_id.label("uid"), WrittenExpression.created_at.label("ts"))
            .select_from(WrittenExpression)
            .join(ExamAttempt, ExamAttempt.id == WrittenExpression.attempt_id)
            .where(ExamAttempt.user_id.in_(ids)),
            select(ExamAttempt.user_id.label("uid"), OralExpression.created_at.label("ts"))
            .select_from(OralExpression)
            .join(ExamAttempt, ExamAttempt.id == OralExpression.attempt_id)
            .where(ExamAttempt.user_id.in_(ids)),
            select(
                WrittenExpressionSimulatorAttempt.student_id.label("uid"),
                WrittenExpressionSimulatorAttempt.created_at.label("ts"),
            ).where(WrittenExpressionSimulatorAttempt.student_id.in_(ids)),
            select(
                ExpressionOraleAttempt.student_id.label("uid"),
                ExpressionOraleAttempt.completed_at.label("ts"),
            ).where(ExpressionOraleAttempt.student_id.in_(ids)),
        ).subquery()

        day = _local_day(events.c.ts)

        last_result = await self.db.execute(
            select(events.c.uid, func.max(day)).group_by(events.c.uid)
        )
        last_activity = {uid: d for uid, d in last_result.all()}

        since = datetime.combine(today - timedelta(days=RECENT_DAYS - 1), time.min, tzinfo=TZ)
        recent_result = await self.db.execute(
            select(events.c.uid, func.count(func.distinct(day)))
            .where(events.c.ts >= since)
            .group_by(events.c.uid)
        )
        recent_days = {uid: n for uid, n in recent_result.all()}

        return last_activity, recent_days

    async def _comprehension(self, ids: list[uuid.UUID]) -> dict:
        """Scores CO/CE des tentatives terminées. Un module n'est retenu que si
        l'élève a répondu à au moins une question de ce type (évite les CE à 0
        créées automatiquement quand seule la CO a été passée)."""
        from app.modules.comprehension_answers.models import ComprehensionAnswer, ComprehensionResult
        from app.modules.exam_attempts.models import AttemptStatus, ExamAttempt
        from app.modules.questions.models import ComprehensionQuestion
        from app.shared.enums.questions import QuestionType

        module_was_taken = (
            select(ComprehensionAnswer.id)
            .join(ComprehensionQuestion, ComprehensionQuestion.id == ComprehensionAnswer.question_id)
            .where(
                ComprehensionAnswer.attempt_id == ComprehensionResult.attempt_id,
                ComprehensionQuestion.type == ComprehensionResult.type,
            )
            .exists()
        )

        result = await self.db.execute(
            select(ExamAttempt.user_id, ComprehensionResult.type, ComprehensionResult.score, ExamAttempt.completed_at)
            .join(ExamAttempt, ExamAttempt.id == ComprehensionResult.attempt_id)
            .where(
                ExamAttempt.user_id.in_(ids),
                ExamAttempt.status == AttemptStatus.COMPLETED,
                module_was_taken,
            )
        )

        data: dict = defaultdict(lambda: {"co": [], "ce": []})
        for uid, qtype, score, completed_at in result.all():
            key = "co" if qtype == QuestionType.ORAL else "ce"
            data[uid][key].append((completed_at, float(score)))
        return data

    async def _written_expressions(self, ids: list[uuid.UUID]) -> dict:
        """EE en série (une entrée par tentative, note manuelle prioritaire)
        + EE du simulateur. Notes sur 20."""
        from app.modules.exam_attempts.models import ExamAttempt
        from app.modules.public_expression.models import WrittenExpressionSimulatorAttempt
        from app.modules.written_expressions.models import (
            WrittenExpression,
            WrittenExpressionAICorrection,
            WrittenExpressionManualCorrection,
        )

        data: dict = defaultdict(list)

        score = func.coalesce(WrittenExpressionManualCorrection.score, WrittenExpressionAICorrection.overall_score)
        series_result = await self.db.execute(
            select(ExamAttempt.user_id, func.max(WrittenExpression.submitted_at), func.avg(score))
            .select_from(WrittenExpression)
            .join(ExamAttempt, ExamAttempt.id == WrittenExpression.attempt_id)
            .outerjoin(WrittenExpressionAICorrection, WrittenExpressionAICorrection.expression_id == WrittenExpression.id)
            .outerjoin(WrittenExpressionManualCorrection, WrittenExpressionManualCorrection.expression_id == WrittenExpression.id)
            .where(ExamAttempt.user_id.in_(ids))
            .group_by(ExamAttempt.user_id, WrittenExpression.attempt_id)
        )
        for uid, submitted_at, avg_score in series_result.all():
            data[uid].append((submitted_at, float(avg_score) if avg_score is not None else None))

        sim_result = await self.db.execute(
            select(
                WrittenExpressionSimulatorAttempt.student_id,
                WrittenExpressionSimulatorAttempt.created_at,
                WrittenExpressionSimulatorAttempt.overall_score,
            ).where(WrittenExpressionSimulatorAttempt.student_id.in_(ids))
        )
        for uid, created_at, overall in sim_result.all():
            data[uid].append((created_at, float(overall)))

        return data

    async def _oral_expressions(self, ids: list[uuid.UUID]) -> dict:
        """EO du simulateur (une entrée par tâche corrigée). Notes sur 20."""
        from app.modules.expression_orale.models import ExpressionOraleAttempt

        result = await self.db.execute(
            select(
                ExpressionOraleAttempt.student_id,
                ExpressionOraleAttempt.completed_at,
                ExpressionOraleAttempt.total_score,
            ).where(ExpressionOraleAttempt.student_id.in_(ids))
        )
        data: dict = defaultdict(list)
        for uid, completed_at, total in result.all():
            data[uid].append((completed_at, float(total)))
        return data

    async def _referrer_names(self, referrer_ids: set[uuid.UUID]) -> dict[uuid.UUID, str]:
        if not referrer_ids:
            return {}
        result = await self.db.execute(
            select(User.id, User.first_name, User.last_name).where(User.id.in_(referrer_ids))
        )
        return {uid: f"{first} {last}" for uid, first, last in result.all()}