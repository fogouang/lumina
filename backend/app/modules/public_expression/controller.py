"""
Controller (routes) pour les sessions mensuelles et tâches d'expression.
"""
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy import update

from app.modules.public_expression.schemas import (
    MonthlySessionCreate,
    MonthlySessionUpdate,
    MonthlySessionResponse,
    MonthlySessionDetailResponse,
    EECombinationCreate,
    EECombinationUpdate,
    EECombinationResponse,
    EOTask2Create,
    EOTask2Update,
    EOTask2Response,
    EOTask3Create,
    EOTask3Update,
    EOTask3Response,
    SimulatorCorrectionRequest,
    SimulatorCombinedRequest,
    SimulatorCorrectionRequest,
    EECombinedCorrectionResponse, EEHistoryDetail,
)
from app.modules.public_expression.service import (
    MonthlySessionService,
    EECombinationService,
    EOTask2Service,
    EOTask3Service
)
from app.shared.database.session import DbSession
from app.shared.dependencies import CurrentUser
from app.shared.schemas.responses import SuccessResponse
from app.modules.corrections.ai_corrector import AICorrector
from app.shared.exceptions.http import BadRequestException
from pydantic import BaseModel

from app.modules.subscriptions.models import Subscription
from app.modules.subscriptions.repository import SubscriptionRepository
from app.modules.written_expressions.schemas import WrittenAttemptHistoryItem, WrittenAttemptHistoryListResponse
from app.modules.public_expression import repository as simulator_repository

router = APIRouter(prefix="/public-expressions", tags=["Public Expression"])


# ===== DEPENDENCIES =====

async def get_session_service(db: DbSession) -> MonthlySessionService:
    return MonthlySessionService(db)

async def get_ee_service(db: DbSession) -> EECombinationService:
    return EECombinationService(db)

async def get_eo_task2_service(db: DbSession) -> EOTask2Service:
    return EOTask2Service(db)

async def get_eo_task3_service(db: DbSession) -> EOTask3Service:
    return EOTask3Service(db)


# ===== MONTHLY SESSION ENDPOINTS =====

@router.post(
    "/sessions",
    response_model=SuccessResponse[MonthlySessionResponse],
    status_code=status.HTTP_201_CREATED,
    summary="Créer une session mensuelle"
)
async def create_session(
    data: MonthlySessionCreate,
    service: Annotated[MonthlySessionService, Depends(get_session_service)],
    current_user: CurrentUser
):
    """Créer une session mensuelle (admin uniquement)."""
    session = await service.create_session(data, current_user)
    
    return SuccessResponse(
        data=MonthlySessionResponse.model_validate(session),
        message="Session créée avec succès"
    )


@router.get(
    "/sessions",
    response_model=SuccessResponse[list[MonthlySessionResponse]],
    summary="Liste des sessions mensuelles"
)
async def get_sessions(
    active_only: bool = Query(True, description="Seulement les sessions actives"),
    service: Annotated[MonthlySessionService, Depends(get_session_service)] = None
):
    """Récupérer toutes les sessions mensuelles."""
    sessions = await service.get_sessions(active_only)
    
    return SuccessResponse(
        data=[MonthlySessionResponse.model_validate(s) for s in sessions],
        message=f"{len(sessions)} session(s) trouvée(s)"
    )


@router.get(
    "/sessions/{session_id}",
    response_model=SuccessResponse[MonthlySessionDetailResponse],
    summary="Détails d'une session avec toutes les tâches"
)
async def get_session_details(
    session_id: UUID,
    service: Annotated[MonthlySessionService, Depends(get_session_service)]
):
    """Récupérer une session avec toutes ses relations."""
    session = await service.get_session_with_relations(session_id)
    
    return SuccessResponse(
        data=MonthlySessionDetailResponse.model_validate(session),
        message="Session trouvée"
    )


@router.patch(
    "/sessions/{session_id}",
    response_model=SuccessResponse[MonthlySessionResponse],
    summary="Mettre à jour une session"
)
async def update_session(
    session_id: UUID,
    data: MonthlySessionUpdate,
    service: Annotated[MonthlySessionService, Depends(get_session_service)],
    current_user: CurrentUser
):
    """Mettre à jour une session (admin uniquement)."""
    session = await service.update_session(session_id, data, current_user)
    
    return SuccessResponse(
        data=MonthlySessionResponse.model_validate(session),
        message="Session mise à jour"
    )


@router.delete(
    "/sessions/{session_id}",
    response_model=SuccessResponse[dict],
    summary="Supprimer une session"
)
async def delete_session(
    session_id: UUID,
    service: Annotated[MonthlySessionService, Depends(get_session_service)],
    current_user: CurrentUser
):
    """Supprimer une session (admin uniquement)."""
    await service.delete_session(session_id, current_user)
    
    return SuccessResponse(
        data={"deleted": True, "session_id": str(session_id)},
        message="Session supprimée"
    )


 
@router.get(
    "/ee/history",
    response_model=SuccessResponse[WrittenAttemptHistoryListResponse],
    summary="Historique Expression Écrite (simulateur et séries)",
)
async def get_written_expression_history(
    db: DbSession,
    current_user: CurrentUser,
    limit: int = Query(default=20, le=100),
    offset: int = Query(default=0, ge=0),
):
    """Toutes les EE de l'élève : simulateur et séries, de la plus récente à la plus ancienne."""
    from sqlalchemy import func, select

    from app.modules.exam_attempts.models import ExamAttempt
    from app.modules.public_expression.models import WrittenExpressionSimulatorAttempt
    from app.modules.series.models import Series
    from app.modules.written_expressions.models import (
        WrittenExpression,
        WrittenExpressionAICorrection as AI,
        WrittenExpressionManualCorrection as Manual,
    )

    items: list[WrittenAttemptHistoryItem] = []

    # Simulateur
    sim_rows = await db.execute(
        select(WrittenExpressionSimulatorAttempt).where(
            WrittenExpressionSimulatorAttempt.student_id == current_user.id
        )
    )
    for row in sim_rows.scalars().all():
        items.append(
            WrittenAttemptHistoryItem(
                attempt_id=row.id,
                series_id=row.series_id,
                overall_score=row.overall_score,
                cecrl_level=row.cecrl_level,
                created_at=row.created_at,
                source="simulator",
            )
        )

    # Séries : une ligne par tentative (3 tâches), note manuelle prioritaire
    series_rows = await db.execute(
        select(
            WrittenExpression.attempt_id,
            ExamAttempt.series_id,
            Series.number,
            func.max(WrittenExpression.submitted_at),
            func.avg(func.coalesce(Manual.score, AI.overall_score)),
            func.max(AI.cecrl_level),
        )
        .select_from(WrittenExpression)
        .join(ExamAttempt, ExamAttempt.id == WrittenExpression.attempt_id)
        .join(Series, Series.id == ExamAttempt.series_id)
        .outerjoin(AI, AI.expression_id == WrittenExpression.id)
        .outerjoin(Manual, Manual.expression_id == WrittenExpression.id)
        .where(ExamAttempt.user_id == current_user.id)
        .group_by(WrittenExpression.attempt_id, ExamAttempt.series_id, Series.number)
    )
    for attempt_id, series_id, number, submitted_at, score, level in series_rows.all():
        items.append(
            WrittenAttemptHistoryItem(
                attempt_id=attempt_id,
                series_id=series_id,
                overall_score=round(float(score), 1) if score is not None else None,
                cecrl_level=level,
                created_at=submitted_at,
                source="series",
                series_number=number,
            )
        )

    items.sort(key=lambda i: i.created_at, reverse=True)

    return SuccessResponse(
        data=WrittenAttemptHistoryListResponse(items=items[offset : offset + limit], total=len(items)),
        message="Historique récupéré",
    )
 
 
@router.get(
    "/ee/history/{source}/{attempt_id}",
    response_model=SuccessResponse[EEHistoryDetail],
    summary="Rouvrir une copie d'EE passée (simulateur ou série)",
)
async def get_written_expression_detail(
    source: str,
    attempt_id: UUID,
    db: DbSession,
    current_user: CurrentUser,
):
    from app.shared.exceptions.http import NotFoundException

    if source == "simulator":
        detail = await _simulator_detail(db, attempt_id, current_user.id)
    elif source == "series":
        detail = await _series_detail(db, attempt_id, current_user.id)
    else:
        detail = None

    if detail is None:
        raise NotFoundException(resource="WrittenExpression", identifier=str(attempt_id))
    return SuccessResponse(data=detail, message="Copie récupérée")


def _split_task3(instruction: str) -> tuple[str, list[str]]:
    """Le simulateur enregistre la tâche 3 sous la forme « titre / Document 1 / Document 2 »."""
    import re

    parts = re.split(r"\n*Document\s*\d\s*:\s*\n?", instruction or "")
    title = parts[0].strip() if parts else ""
    documents = [p.strip() for p in parts[1:] if p.strip()]
    return title, documents


async def _simulator_detail(db, attempt_id, user_id) -> EEHistoryDetail | None:
    from app.modules.public_expression.models import WrittenExpressionSimulatorAttempt
    from app.modules.series.models import Series

    row = await db.get(WrittenExpressionSimulatorAttempt, attempt_id)
    if not row or row.student_id != user_id:
        return None

    title, documents = _split_task3(row.task3_instruction)
    series = await db.get(Series, row.series_id) if row.series_id else None

    correction = EECombinedCorrectionResponse.model_validate(
        {
            "global_assessment": {
                "overall_score": row.overall_score,
                "cecrl_level": row.cecrl_level,
                "appreciation": row.appreciation,
            },
            "criteria_scores": {
                "structure_score": row.structure_score,
                "structure_feedback": row.structure_feedback,
                "cohesion_score": row.cohesion_score,
                "cohesion_feedback": row.cohesion_feedback,
                "vocabulary_score": row.vocabulary_score,
                "vocabulary_feedback": row.vocabulary_feedback,
                "grammar_score": row.grammar_score,
                "grammar_feedback": row.grammar_feedback,
                "task_score": row.task_score,
                "task_feedback": row.task_feedback,
            },
            "task_feedbacks": row.task_feedbacks_json or {},
            "corrections": row.corrections_json or [],
            "suggestions": row.suggestions_json or [],
        }
    )

    return EEHistoryDetail(
        source="simulator",
        series_number=series.number if series else None,
        created_at=row.created_at,
        texts=[row.task1_content, row.task2_content, row.task3_content],
        subjects=[row.task1_instruction, row.task2_instruction, title],
        documents=documents,
        correction=correction,
    )


async def _series_detail(db, attempt_id, user_id) -> EEHistoryDetail | None:
    from sqlalchemy import select
    from sqlalchemy.orm import selectinload

    from app.modules.exam_attempts.models import ExamAttempt
    from app.modules.series.models import Series
    from app.modules.written_expressions.models import WrittenExpression

    attempt = await db.get(ExamAttempt, attempt_id)
    if not attempt or attempt.user_id != user_id:
        return None

    result = await db.execute(
        select(WrittenExpression)
        .where(WrittenExpression.attempt_id == attempt_id)
        .options(
            selectinload(WrittenExpression.task),
            selectinload(WrittenExpression.ai_correction),
            selectinload(WrittenExpression.manual_correction),
        )
    )
    # Dernière soumission de chaque tâche, dans l'ordre des tâches
    latest: dict = {}
    for expr in result.scalars().all():
        current = latest.get(expr.task_id)
        if current is None or expr.submitted_at > current.submitted_at:
            latest[expr.task_id] = expr
    expressions = sorted(latest.values(), key=lambda e: e.task.task_number)
    if not expressions:
        return None

    tasks = [e.task for e in expressions]
    task3 = tasks[2] if len(tasks) > 2 else None
    texts = [e.text_content for e in expressions] + [""] * (3 - len(expressions))
    subjects = [tasks[0].instruction_text if tasks else "", tasks[1].instruction_text if len(tasks) > 1 else ""]
    subjects.append((task3.title or task3.instruction_text) if task3 else "")
    documents = [d for d in ((task3.document_1, task3.document_2) if task3 else ()) if d]

    ai = next((e.ai_correction for e in expressions if e.ai_correction), None)
    correction = None
    if ai:
        manual = next((e.manual_correction for e in expressions if e.manual_correction), None)
        corrections = ai.corrections_json or {}
        suggestions = ai.suggestions_json or {}
        correction = EECombinedCorrectionResponse.model_validate(
            {
                "global_assessment": {
                    "overall_score": manual.score if manual and manual.score is not None else (ai.overall_score or 0),
                    "cecrl_level": ai.cecrl_level or "-",
                    "appreciation": ai.appreciation or "",
                },
                "criteria_scores": {
                    "structure_score": ai.structure_score or 0,
                    "structure_feedback": ai.structure_feedback or "",
                    "cohesion_score": ai.cohesion_score or 0,
                    "cohesion_feedback": ai.cohesion_feedback or "",
                    "vocabulary_score": ai.vocabulary_score or 0,
                    "vocabulary_feedback": ai.vocabulary_feedback or "",
                    "grammar_score": ai.grammar_score or 0,
                    "grammar_feedback": ai.grammar_feedback or "",
                    "task_score": ai.task_score or 0,
                    "task_feedback": ai.task_feedback or "",
                },
                "task_feedbacks": {
                    f"task{i + 1}": {"corrected_text": e.ai_correction.corrected_text if e.ai_correction else ""}
                    for i, e in enumerate(expressions)
                },
                "corrections": corrections.get("corrections", []) if isinstance(corrections, dict) else corrections,
                "suggestions": suggestions.get("suggestions", []) if isinstance(suggestions, dict) else suggestions,
            }
        )

    series = await db.get(Series, attempt.series_id)
    return EEHistoryDetail(
        source="series",
        series_number=series.number if series else None,
        created_at=max(e.submitted_at for e in expressions),
        texts=texts,
        subjects=subjects,
        documents=documents,
        correction=correction,
    )   
# ===== EE COMBINATION ENDPOINTS =====

@router.post(
    "/sessions/{session_id}/ee",
    response_model=SuccessResponse[EECombinationResponse],
    status_code=status.HTTP_201_CREATED,
    summary="Créer une combinaison EE"
)
async def create_ee_combination(
    session_id: UUID,
    data: EECombinationCreate,
    service: Annotated[EECombinationService, Depends(get_ee_service)],
    current_user: CurrentUser
):
    """Créer une combinaison Expression Écrite (admin uniquement)."""
    combination = await service.create_combination(session_id, data, current_user)
    
    return SuccessResponse(
        data=EECombinationResponse.model_validate(combination),
        message="Combinaison EE créée avec succès"
    )


@router.get(
    "/sessions/{session_id}/ee",
    response_model=SuccessResponse[list[EECombinationResponse]],
    summary="Liste des combinaisons EE d'une session"
)
async def get_ee_combinations(
    session_id: UUID,
    service: Annotated[EECombinationService, Depends(get_ee_service)]
):
    """Récupérer toutes les combinaisons EE d'une session."""
    combinations = await service.get_combinations_by_session(session_id)
    
    return SuccessResponse(
        data=[EECombinationResponse.model_validate(c) for c in combinations],
        message=f"{len(combinations)} combinaison(s) trouvée(s)"
    )


@router.get(
    "/ee/{combination_id}",
    response_model=SuccessResponse[EECombinationResponse],
    summary="Détails d'une combinaison EE"
)
async def get_ee_combination(
    combination_id: UUID,
    service: Annotated[EECombinationService, Depends(get_ee_service)]
):
    """Récupérer les détails d'une combinaison EE."""
    combination = await service.get_combination_by_id(combination_id)
    
    return SuccessResponse(
        data=EECombinationResponse.model_validate(combination),
        message="Combinaison trouvée"
    )


@router.patch(
    "/ee/{combination_id}",
    response_model=SuccessResponse[EECombinationResponse],
    summary="Mettre à jour une combinaison EE"
)
async def update_ee_combination(
    combination_id: UUID,
    data: EECombinationUpdate,
    service: Annotated[EECombinationService, Depends(get_ee_service)],
    current_user: CurrentUser
):
    """Mettre à jour une combinaison EE (admin uniquement)."""
    combination = await service.update_combination(combination_id, data, current_user)
    
    return SuccessResponse(
        data=EECombinationResponse.model_validate(combination),
        message="Combinaison mise à jour"
    )


@router.delete(
    "/ee/{combination_id}",
    response_model=SuccessResponse[dict],
    summary="Supprimer une combinaison EE"
)
async def delete_ee_combination(
    combination_id: UUID,
    service: Annotated[EECombinationService, Depends(get_ee_service)],
    current_user: CurrentUser
):
    """Supprimer une combinaison EE (admin uniquement)."""
    await service.delete_combination(combination_id, current_user)
    
    return SuccessResponse(
        data={"deleted": True, "combination_id": str(combination_id)},
        message="Combinaison supprimée"
    )


# ===== EO TASK 2 ENDPOINTS =====

@router.post(
    "/sessions/{session_id}/eo/task2",
    response_model=SuccessResponse[EOTask2Response],
    status_code=status.HTTP_201_CREATED,
    summary="Créer un sujet Tâche 2 (EO)"
)
async def create_eo_task2(
    session_id: UUID,
    data: EOTask2Create,
    service: Annotated[EOTask2Service, Depends(get_eo_task2_service)],
    current_user: CurrentUser
):
    """Créer un sujet Tâche 2 Expression Orale (admin uniquement)."""
    task = await service.create_task(session_id, data, current_user)
    
    return SuccessResponse(
        data=EOTask2Response.model_validate(task),
        message="Sujet Tâche 2 créé avec succès"
    )


@router.get(
    "/sessions/{session_id}/eo/task2",
    response_model=SuccessResponse[list[EOTask2Response]],
    summary="Liste des sujets Tâche 2 d'une session"
)
async def get_eo_task2_list(
    session_id: UUID,
    service: Annotated[EOTask2Service, Depends(get_eo_task2_service)]
):
    """Récupérer tous les sujets Tâche 2 d'une session."""
    tasks = await service.get_tasks_by_session(session_id)
    
    return SuccessResponse(
        data=[EOTask2Response.model_validate(t) for t in tasks],
        message=f"{len(tasks)} sujet(s) trouvé(s)"
    )


@router.patch(
    "/eo/task2/{task_id}",
    response_model=SuccessResponse[EOTask2Response],
    summary="Mettre à jour un sujet Tâche 2"
)
async def update_eo_task2(
    task_id: UUID,
    data: EOTask2Update,
    service: Annotated[EOTask2Service, Depends(get_eo_task2_service)],
    current_user: CurrentUser
):
    """Mettre à jour un sujet Tâche 2 (admin uniquement)."""
    task = await service.update_task(task_id, data, current_user)
    
    return SuccessResponse(
        data=EOTask2Response.model_validate(task),
        message="Sujet mis à jour"
    )


@router.delete(
    "/eo/task2/{task_id}",
    response_model=SuccessResponse[dict],
    summary="Supprimer un sujet Tâche 2"
)
async def delete_eo_task2(
    task_id: UUID,
    service: Annotated[EOTask2Service, Depends(get_eo_task2_service)],
    current_user: CurrentUser
):
    """Supprimer un sujet Tâche 2 (admin uniquement)."""
    await service.delete_task(task_id, current_user)
    
    return SuccessResponse(
        data={"deleted": True, "task_id": str(task_id)},
        message="Sujet supprimé"
    )


# ===== EO TASK 3 ENDPOINTS =====

@router.post(
    "/sessions/{session_id}/eo/task3",
    response_model=SuccessResponse[EOTask3Response],
    status_code=status.HTTP_201_CREATED,
    summary="Créer un sujet Tâche 3 (EO)"
)
async def create_eo_task3(
    session_id: UUID,
    data: EOTask3Create,
    service: Annotated[EOTask3Service, Depends(get_eo_task3_service)],
    current_user: CurrentUser
):
    """Créer un sujet Tâche 3 Expression Orale (admin uniquement)."""
    task = await service.create_task(session_id, data, current_user)
    
    return SuccessResponse(
        data=EOTask3Response.model_validate(task),
        message="Sujet Tâche 3 créé avec succès"
    )


@router.get(
    "/sessions/{session_id}/eo/task3",
    response_model=SuccessResponse[list[EOTask3Response]],
    summary="Liste des sujets Tâche 3 d'une session"
)
async def get_eo_task3_list(
    session_id: UUID,
    service: Annotated[EOTask3Service, Depends(get_eo_task3_service)]
):
    """Récupérer tous les sujets Tâche 3 d'une session."""
    tasks = await service.get_tasks_by_session(session_id)
    
    return SuccessResponse(
        data=[EOTask3Response.model_validate(t) for t in tasks],
        message=f"{len(tasks)} sujet(s) trouvé(s)"
    )


@router.patch(
    "/eo/task3/{task_id}",
    response_model=SuccessResponse[EOTask3Response],
    summary="Mettre à jour un sujet Tâche 3"
)
async def update_eo_task3(
    task_id: UUID,
    data: EOTask3Update,
    service: Annotated[EOTask3Service, Depends(get_eo_task3_service)],
    current_user: CurrentUser
):
    """Mettre à jour un sujet Tâche 3 (admin uniquement)."""
    task = await service.update_task(task_id, data, current_user)
    
    return SuccessResponse(
        data=EOTask3Response.model_validate(task),
        message="Sujet mis à jour"
    )


@router.delete(
    "/eo/task3/{task_id}",
    response_model=SuccessResponse[dict],
    summary="Supprimer un sujet Tâche 3"
)
async def delete_eo_task3(
    task_id: UUID,
    service: Annotated[EOTask3Service, Depends(get_eo_task3_service)],
    current_user: CurrentUser
):
    """Supprimer un sujet Tâche 3 (admin uniquement)."""
    await service.delete_task(task_id, current_user)
    
    return SuccessResponse(
        data={"deleted": True, "task_id": str(task_id)},
        message="Sujet supprimé"
    )
    


@router.post("/ai-correct-combined", response_model=SuccessResponse[EECombinedCorrectionResponse])
async def ai_correct_combined(
    data: SimulatorCombinedRequest,
    db: DbSession,
    current_user: CurrentUser = None
):
    # Vérifier 1 crédit minimum
    sub_repo = SubscriptionRepository(db)
    subs = await sub_repo.get_active_by_user(current_user.id)
    active_sub = next((s for s in subs if s.ai_credits_remaining >= 1), None)

    if not active_sub:
        raise BadRequestException(detail="Il vous faut au moins 1 crédit IA")

    from app.modules.corrections.prompts import get_combined_correction_prompt
    from app.modules.corrections.ai_providers.claude import ClaudeProvider

    prompt = get_combined_correction_prompt(
        task1_text=data.task1_content,
        task1_instruction=data.task1_instruction,
        task2_text=data.task2_content,
        task2_instruction=data.task2_instruction,
        task3_text=data.task3_content,
        task3_instruction=data.task3_instruction,
    )

    provider = ClaudeProvider()
    result = await provider.correct_combined(prompt)

    # ✅ NOUVEAU: valider la structure avant de consommer le crédit ou de
    # persister — même validation que le niveau série (request_ai_correction),
    # pour ne pas faire confiance aveuglément à la sortie du LLM.
    required_keys = ["global_assessment", "criteria_scores", "task_feedbacks", "corrections", "suggestions"]
    missing_keys = [key for key in required_keys if key not in result]
    if missing_keys:
        raise BadRequestException(
            detail=f"Réponse IA invalide. Clés manquantes: {', '.join(missing_keys)}."
        )

    for i in range(1, 4):
        task_key = f"task{i}"
        if task_key not in result["task_feedbacks"] or "corrected_text" not in result["task_feedbacks"][task_key]:
            raise BadRequestException(detail=f"corrected_text manquant pour {task_key}")

    required_criteria = [
        "structure_score", "structure_feedback",
        "cohesion_score", "cohesion_feedback",
        "vocabulary_score", "vocabulary_feedback",
        "grammar_score", "grammar_feedback",
        "task_score", "task_feedback",
    ]
    missing_criteria = [key for key in required_criteria if key not in result["criteria_scores"]]
    if missing_criteria:
        raise BadRequestException(detail=f"Critères manquants: {', '.join(missing_criteria)}")

    for key in ("overall_score", "cecrl_level", "appreciation"):
        if key not in result["global_assessment"]:
            raise BadRequestException(detail=f"{key} manquant dans global_assessment")

    # Décrémenter 1 crédit
    await db.execute(
        update(Subscription)
        .where(Subscription.id == active_sub.id)
        .values(ai_credits_remaining=active_sub.ai_credits_remaining - 1)
    )
    await db.commit()

    # ✅ NOUVEAU: persister la tentative — rien n'était sauvegardé avant,
    # la correction était renvoyée en direct puis perdue.
    from app.modules.public_expression.models import WrittenExpressionSimulatorAttempt

    attempt = WrittenExpressionSimulatorAttempt(
        student_id=current_user.id,
        series_id=getattr(data, "series_id", None),  # SimulatorCombinedRequest ne le transporte pas actuellement
        task1_instruction=data.task1_instruction,
        task1_content=data.task1_content,
        task2_instruction=data.task2_instruction,
        task2_content=data.task2_content,
        task3_instruction=data.task3_instruction,
        task3_content=data.task3_content,
        structure_score=result["criteria_scores"]["structure_score"],
        structure_feedback=result["criteria_scores"]["structure_feedback"],
        cohesion_score=result["criteria_scores"]["cohesion_score"],
        cohesion_feedback=result["criteria_scores"]["cohesion_feedback"],
        vocabulary_score=result["criteria_scores"]["vocabulary_score"],
        vocabulary_feedback=result["criteria_scores"]["vocabulary_feedback"],
        grammar_score=result["criteria_scores"]["grammar_score"],
        grammar_feedback=result["criteria_scores"]["grammar_feedback"],
        task_score=result["criteria_scores"]["task_score"],
        task_feedback=result["criteria_scores"]["task_feedback"],
        overall_score=result["global_assessment"]["overall_score"],
        cecrl_level=result["global_assessment"]["cecrl_level"],
        appreciation=result["global_assessment"]["appreciation"],
        task_feedbacks_json=result["task_feedbacks"],
        corrections_json=result.get("corrections", []),
        suggestions_json=result.get("suggestions", []),
    )
    db.add(attempt)

    from app.modules.ai_usage.service import record_ai_usage

    await record_ai_usage(db, user_id=current_user.id, feature="ee_simulator", usage=result.get("usage"))
    await db.commit()
    # La consommation n'est montrée qu'aux admins (et en développement, via un compte admin)
    from app.shared.enums import UserRole

    if current_user.role != UserRole.PLATFORM_ADMIN:
        result.pop("usage", None)
        
    return SuccessResponse(
        data=EECombinedCorrectionResponse.model_validate(result),
        message="Correction combinée effectuée",
    )


@router.post(
    "/ai-correct",
    response_model=SuccessResponse[dict],
    summary="Correction IA simulateur EE"
)
async def ai_correct_simulator(
    data: SimulatorCorrectionRequest,
    db: DbSession,
    current_user: CurrentUser = None
):
    """
    Corriger une tâche EE du simulateur avec l'IA.
    Consomme 1 crédit IA par tâche.
    """
    from app.modules.subscriptions.repository import SubscriptionRepository
    from sqlalchemy import update
    from app.modules.subscriptions.models import Subscription

    # Vérifier crédits
    sub_repo = SubscriptionRepository(db)
    subs = await sub_repo.get_active_by_user(current_user.id)
    active_sub = next((s for s in subs if s.ai_credits_remaining > 0), None)

    if not active_sub:
        raise BadRequestException(detail="Aucun crédit IA disponible")

    # Correction IA
    corrector = AICorrector()
    result = await corrector.correct_written_expression(
        text=data.content,
        task_instruction=data.instruction,
        word_count_min=data.word_min,
        word_count_max=data.word_max
    )

    # Décrémenter le crédit
    await db.execute(
        update(Subscription)
        .where(Subscription.id == active_sub.id)
        .values(ai_credits_remaining=active_sub.ai_credits_remaining - 1)
    )
    await db.commit()

    return SuccessResponse(
        data={
            "score":    result.get("overall_score"),
            "level":    result.get("cecrl_level"),
            "feedback": result.get("appreciation"),
            "corrections": result.get("corrections", []),
            "suggestions": result.get("suggestions", []),
            "corrected_text": result.get("corrected_text"),
            "details": {
                "structure":   {"score": result.get("structure_score"),  "feedback": result.get("structure_feedback")},
                "cohesion":    {"score": result.get("cohesion_score"),   "feedback": result.get("cohesion_feedback")},
                "vocabulary":  {"score": result.get("vocabulary_score"), "feedback": result.get("vocabulary_feedback")},
                "grammar":     {"score": result.get("grammar_score"),    "feedback": result.get("grammar_feedback")},
                "task":        {"score": result.get("task_score"),       "feedback": result.get("task_feedback")},
            }
        },
        message="Correction IA effectuée"
    )
    
from fastapi import Query
from app.modules.public_expression.repository import WrittenExpressionSimulatorAttemptRepository
from app.modules.written_expressions.schemas import (
    WrittenAttemptHistoryItem,
    WrittenAttemptHistoryListResponse,
)
 
