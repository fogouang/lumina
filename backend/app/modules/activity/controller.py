"""
Controller (routes) pour le suivi d'assiduité.
"""

from fastapi import APIRouter

from uuid import UUID

from app.modules.activity.schemas import (
    ActivitySummary,
    StudentTrackingDetail,
    StudentTrackingRow,
    WeeklyGoalUpdate,
)
from app.modules.activity.service import ActivityService
from app.modules.activity.tracking import StudentTrackingService
from app.shared.database.session import DbSession
from app.shared.dependencies import CurrentAmbassador, CurrentPlatformAdmin, CurrentUser
from app.shared.schemas.responses import SuccessResponse

router = APIRouter(prefix="/activity", tags=["Activity"])


@router.get(
    "/me",
    response_model=SuccessResponse[ActivitySummary],
    summary="Mon assiduité",
)
async def my_activity(db: DbSession, current_user: CurrentUser):
    """Calendrier d'activité, séries, semaine en cours et objectif."""
    summary = await ActivityService(db).get_summary(current_user)
    return SuccessResponse(data=summary, message="Activité récupérée")


@router.patch(
    "/me/goal",
    response_model=SuccessResponse[ActivitySummary],
    summary="Modifier mon objectif hebdomadaire",
)
async def update_my_goal(data: WeeklyGoalUpdate, db: DbSession, current_user: CurrentUser):
    summary = await ActivityService(db).update_goal(current_user.id, data.weekly_goal_days)
    return SuccessResponse(data=summary, message="Objectif mis à jour")


# ── Suivi des étudiants ──────────────────────────────────────────

@router.get(
    "/students",
    response_model=SuccessResponse[list[StudentTrackingRow]],
    summary="[Admin] Suivi de tous les étudiants",
)
async def admin_students_tracking(db: DbSession, admin: CurrentPlatformAdmin):
    rows = await StudentTrackingService(db).list_students()
    return SuccessResponse(data=rows, message=f"{len(rows)} étudiant(s)")


@router.get(
    "/ambassador/students",
    response_model=SuccessResponse[list[StudentTrackingRow]],
    summary="[Ambassadeur] Suivi de mes filleuls",
)
async def ambassador_students_tracking(db: DbSession, ambassador: CurrentAmbassador):
    rows = await StudentTrackingService(db).list_students(referrer_id=ambassador.id)
    return SuccessResponse(data=rows, message=f"{len(rows)} étudiant(s)")

@router.get(
    "/students/{user_id}",
    response_model=SuccessResponse[StudentTrackingDetail],
    summary="[Admin] Fiche de suivi d'un étudiant",
)
async def admin_student_detail(user_id: UUID, db: DbSession, admin: CurrentPlatformAdmin):
    detail = await StudentTrackingService(db).get_student_detail(user_id)
    return SuccessResponse(data=detail, message="Fiche récupérée")


@router.get(
    "/ambassador/students/{user_id}",
    response_model=SuccessResponse[StudentTrackingDetail],
    summary="[Ambassadeur] Fiche de suivi d'un filleul",
)
async def ambassador_student_detail(user_id: UUID, db: DbSession, ambassador: CurrentAmbassador):
    # Un ambassadeur ne voit que ses propres filleuls : sinon 404
    detail = await StudentTrackingService(db).get_student_detail(user_id, referrer_id=ambassador.id)
    return SuccessResponse(data=detail, message="Fiche récupérée")