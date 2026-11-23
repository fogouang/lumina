"""
Schemas Pydantic pour le suivi d'assiduité.
"""

from datetime import date

from pydantic import Field

from app.shared.schemas.base import BaseSchema


class ActivityDay(BaseSchema):
    """Une case du calendrier d'activité."""
    date: date
    count: int  # nombre d'actions ce jour-là (réponses + expressions)


class WeekByType(BaseSchema):
    """Nombre de jours de la semaine en cours où chaque épreuve a été pratiquée."""
    ce: int
    co: int
    ee: int
    eo: int


class ActivitySummary(BaseSchema):
    today: date
    heatmap: list[ActivityDay]          # du plus ancien au plus récent, aligné sur un lundi
    current_streak: int                 # jours consécutifs jusqu'à aujourd'hui (ou hier)
    best_streak: int
    active_days_this_week: int
    weekly_goal_days: int
    week_by_type: WeekByType
    last_activity_date: date | None
    total_active_days: int


class WeeklyGoalUpdate(BaseSchema):
    weekly_goal_days: int = Field(ge=1, le=7)
    

# ── Suivi des étudiants (admin + ambassadeurs) ─────────────────

from datetime import datetime
from typing import Literal
from uuid import UUID


class SkillStats(BaseSchema):
    """Résumé d'une épreuve. CO/CE sur 699, EE/EO sur 20."""
    count: int = 0
    last_score: float | None = None
    best_score: float | None = None
    average: float | None = None
    trend: float | None = None  # dernier score - précédent (progression)


class SubscriptionInfo(BaseSchema):
    is_trial: bool
    start_date: date
    end_date: date
    days_left: int  # négatif = expiré


class StudentTrackingRow(BaseSchema):
    user_id: UUID
    first_name: str
    last_name: str
    phone: str | None
    email: str | None
    registered_at: datetime
    referrer_name: str | None = None  # ambassadeur qui l'a apporté (vue admin)

    status: Literal["active", "follow_up", "inactive", "never_started"]
    last_activity_date: date | None
    days_idle: int | None
    active_days_last_7: int

    subscription: SubscriptionInfo | None

    co: SkillStats
    ce: SkillStats
    ee: SkillStats
    eo: SkillStats
    
class AttemptTrackingItem(BaseSchema):
    """Une tentative d'une série, avec ses scores par module passé."""
    attempt_id: UUID
    status: str
    started_at: datetime
    completed_at: datetime | None
    duration_seconds: int | None
    co_score: int | None = None
    co_correct: int | None = None
    co_total: int | None = None
    ce_score: int | None = None
    ce_correct: int | None = None
    ce_total: int | None = None


class SeriesTrackingItem(BaseSchema):
    series_id: UUID
    series_number: int | None
    series_title: str | None
    attempts_count: int
    best_co: int | None = None
    best_ce: int | None = None
    last_attempt_at: datetime
    attempts: list[AttemptTrackingItem]  # de la plus récente à la plus ancienne


class WrittenExpressionTrackingItem(BaseSchema):
    source: Literal["simulator", "series"]
    submitted_at: datetime
    overall_score: float | None
    cecrl_level: str | None
    structure_score: float | None = None  # /5
    cohesion_score: float | None = None   # /4
    vocabulary_score: float | None = None  # /4
    grammar_score: float | None = None    # /3
    task_score: float | None = None       # /4
    series_number: int | None = None
    subject: str | None = None  # début de la consigne de la tâche 1 (simulateur)


class OralExpressionTrackingItem(BaseSchema):
    completed_at: datetime
    task_number: int
    total_score: float
    capped: bool
    spoken_duration_seconds: int
    series_number: int | None = None


class StudentTrackingDetail(BaseSchema):
    student: StudentTrackingRow
    heatmap: list[ActivityDay]
    series: list[SeriesTrackingItem]
    written_expressions: list[WrittenExpressionTrackingItem]
    oral_expressions: list[OralExpressionTrackingItem]