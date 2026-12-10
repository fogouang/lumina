"""
Routes de la remise à niveau.
"""

from fastapi import APIRouter

from app.modules.lessons.schemas import LessonCatalog, LessonDetail, LessonProgressResponse, LessonResultRequest
from app.modules.lessons.service import LessonService
from app.shared.database.session import DbSession
from app.shared.dependencies import CurrentUser
from app.shared.schemas.responses import SuccessResponse

router = APIRouter(prefix="/lessons", tags=["Lessons"])


@router.get("", response_model=SuccessResponse[LessonCatalog], summary="Catalogue de la remise à niveau")
async def get_catalog(db: DbSession, current_user: CurrentUser):
    catalog = await LessonService(db).catalog(current_user)
    return SuccessResponse(data=catalog, message="Catalogue récupéré")


@router.get("/{notion}", response_model=SuccessResponse[LessonDetail], summary="Une fiche de remise à niveau")
async def get_lesson(notion: str, db: DbSession, current_user: CurrentUser):
    lesson = await LessonService(db).get_lesson(current_user, notion)
    return SuccessResponse(data=lesson, message="Leçon récupérée")


@router.post(
    "/{notion}/result",
    response_model=SuccessResponse[LessonProgressResponse],
    summary="Enregistrer le résultat des exercices d'une fiche",
)
async def save_result(notion: str, data: LessonResultRequest, db: DbSession, current_user: CurrentUser):
    progress = await LessonService(db).save_result(current_user, notion, data.score, data.total)
    return SuccessResponse(data=progress, message="Résultat enregistré")