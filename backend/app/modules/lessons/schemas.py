"""
Schémas de la remise à niveau.
"""

from pydantic import Field

from app.shared.schemas.base import BaseSchema


class LessonExample(BaseSchema):
    wrong: str
    right: str
    why: str = ""


class LessonExercise(BaseSchema):
    question: str
    options: list[str]
    answer: int  # index de la bonne réponse
    explanation: str = ""


class LessonDetail(BaseSchema):
    notion: str
    family: str
    title: str
    duration_minutes: int = 4
    rule: list[str]
    examples: list[LessonExample]
    trap: str = ""
    tip: str = ""
    exercises: list[LessonExercise]
    best_score: int | None = None


class LessonSummary(BaseSchema):
    notion: str
    title: str
    duration_minutes: int
    free_preview: bool
    locked: bool
    best_score: int | None = None
    total: int = 5
    completed: bool = False


class LessonFamily(BaseSchema):
    key: str
    label: str
    lessons: list[LessonSummary]


class WeakPoint(BaseSchema):
    notion: str
    title: str
    error_count: int
    available: bool  # une fiche existe pour cette notion
    locked: bool


class LessonCatalog(BaseSchema):
    has_full_access: bool
    families: list[LessonFamily]
    weak_points: list[WeakPoint]


class LessonResultRequest(BaseSchema):
    score: int = Field(ge=0, le=20)
    total: int = Field(ge=1, le=20)


class LessonProgressResponse(BaseSchema):
    notion: str
    best_score: int
    last_score: int
    attempts: int
    completed: bool