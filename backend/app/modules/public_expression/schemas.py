"""
Schemas Pydantic pour les sessions et tâches d'expression.
"""
from datetime import date, datetime
from uuid import UUID
from pydantic import Field
from app.shared.enums import ExpressionType
from app.shared.schemas.base import BaseSchema

# ===== EXPRESSION SESSION SCHEMAS =====
# ===== MONTHLY SESSION SCHEMAS =====

class MonthlySessionCreate(BaseSchema):
    """Création d'une session mensuelle."""
    month: date = Field(..., description="Premier jour du mois (ex: 2026-01-01)")
    name: str = Field(..., min_length=1, max_length=100, description="Ex: 'Janvier 2026'")

class MonthlySessionUpdate(BaseSchema):
    """Mise à jour d'une session mensuelle."""
    name: str | None = Field(None, min_length=1, max_length=100)
    is_active: bool | None = None

class MonthlySessionResponse(BaseSchema):
    """Response session mensuelle."""
    id: UUID
    month: date
    name: str
    is_active: bool
    created_at: datetime
    updated_at: datetime

class MonthlySessionDetailResponse(MonthlySessionResponse):
    """Response détaillée avec toutes les tâches."""
    ee_combinations: list["EECombinationResponse"] = []
    eo_task2_pool: list["EOTask2Response"] = []
    eo_task3_pool: list["EOTask3Response"] = []


# ===== EE COMBINATION SCHEMAS =====

class EECombinationCreate(BaseSchema):
    """Création d'une combinaison EE."""
    title: str = Field(..., min_length=1, max_length=500)
    order: int = Field(default=0, ge=0)
    
    # Tâche 1
    task1_instruction: str = Field(..., min_length=10)
    task1_correction: str | None = Field(None, min_length=10)
    task1_word_min: int = Field(default=60, ge=40, le=100)
    task1_word_max: int = Field(default=120, ge=60, le=120)
    
    # Tâche 2
    task2_instruction: str = Field(..., min_length=10)
    task2_correction: str | None = Field(None, min_length=10)
    task2_word_min: int = Field(default=120, ge=100, le=150)
    task2_word_max: int = Field(default=150, ge=120, le=180)
    
    # Tâche 3
    task3_title: str = Field(..., min_length=1, max_length=500)
    task3_document_1: str = Field(..., min_length=10)
    task3_document_2: str = Field(..., min_length=10)
    task3_correction: str | None = Field(None, min_length=10)
    task3_word_min: int = Field(default=150, ge=140, le=180)
    task3_word_max: int = Field(default=180, ge=160, le=200)

class EECombinationUpdate(BaseSchema):
    """Mise à jour d'une combinaison EE."""
    title: str | None = Field(None, min_length=1, max_length=500)
    order: int | None = Field(None, ge=0)
    
    task1_instruction: str | None = Field(None, min_length=10)
    task1_correction: str | None = Field(None, min_length=10)
    task1_word_min: int | None = Field(None, ge=40, le=100)
    task1_word_max: int | None = Field(None, ge=60, le=120)
    
    task2_instruction: str | None = Field(None, min_length=10)
    task2_correction: str | None = Field(None, min_length=10)
    task2_word_min: int | None = Field(None, ge=100, le=150)
    task2_word_max: int | None = Field(None, ge=120, le=180)
    
    task3_title: str | None = Field(None, min_length=1, max_length=500)
    task3_document_1: str | None = Field(None, min_length=10)
    task3_document_2: str | None = Field(None, min_length=10)
    task3_correction: str | None = Field(None, min_length=10)
    task3_word_min: int | None = Field(None, ge=140, le=180)
    task3_word_max: int | None = Field(None, ge=160, le=200)

class EECombinationResponse(BaseSchema):
    """Response combinaison EE."""
    id: UUID
    session_id: UUID
    title: str
    order: int
    
    task1_instruction: str
    task1_correction: str | None = None
    task1_word_min: int
    task1_word_max: int
    
    task2_instruction: str
    task2_correction: str | None = None
    task2_word_min: int
    task2_word_max: int
    
    task3_title: str
    task3_document_1: str
    task3_document_2: str
    task3_correction: str | None = None
    task3_word_min: int
    task3_word_max: int
    
    created_at: datetime
    updated_at: datetime


# ===== EO TASK 2 SCHEMAS =====

class EOTask2Create(BaseSchema):
    """Création d'un sujet Tâche 2 (EO)."""
    subject: str = Field(..., min_length=10)
    eo_task2_correction: str | None = Field(None, min_length=10)
    order: int = Field(default=0, ge=0)

class EOTask2Update(BaseSchema):
    """Mise à jour d'un sujet Tâche 2."""
    subject: str | None = Field(None, min_length=10)
    eo_task2_correction: str | None = Field(None, min_length=10)
    order: int | None = Field(None, ge=0)

class EOTask2Response(BaseSchema):
    """Response sujet Tâche 2."""
    id: UUID
    session_id: UUID
    subject: str
    eo_task2_correction: str | None = None
    order: int
    created_at: datetime
    updated_at: datetime


# ===== EO TASK 3 SCHEMAS =====

class EOTask3Create(BaseSchema):
    """Création d'un sujet Tâche 3 (EO)."""
    subject: str = Field(..., min_length=10)
    eo_task3_correction: str | None = Field(None, min_length=10)
    order: int = Field(default=0, ge=0)

class EOTask3Update(BaseSchema):
    """Mise à jour d'un sujet Tâche 3."""
    subject: str | None = Field(None, min_length=10)
    eo_task3_correction: str | None = Field(None, min_length=10)
    order: int | None = Field(None, ge=0)

class EOTask3Response(BaseSchema):
    """Response sujet Tâche 3."""
    id: UUID
    session_id: UUID
    subject: str
    eo_task3_correction: str | None = None
    order: int
    created_at: datetime
    updated_at: datetime
    

class SimulatorCombinedRequest(BaseSchema):
    task1_content: str
    task1_instruction: str
    task1_word_min: int
    task1_word_max: int
    task2_content: str
    task2_instruction: str
    task2_word_min: int
    task2_word_max: int
    task3_content: str
    task3_instruction: str  # title + docs combinés
    task3_word_min: int
    task3_word_max: int
    

class SimulatorCorrectionRequest(BaseSchema):
    task_number: int  # 1, 2 ou 3
    content: str
    instruction: str
    word_min: int
    word_max: int
    

# ── Correction combinée des 3 tâches (réponse de l'IA) ──────────

from pydantic import Field

from app.shared.schemas.base import BaseSchema


class EEGlobalAssessment(BaseSchema):
    overall_score: float
    cecrl_level: str
    appreciation: str = ""


class EECriteriaScores(BaseSchema):
    structure_score: float
    structure_feedback: str = ""
    cohesion_score: float
    cohesion_feedback: str = ""
    vocabulary_score: float
    vocabulary_feedback: str = ""
    grammar_score: float
    grammar_feedback: str = ""
    task_score: float
    task_feedback: str = ""


class EEConsigneElement(BaseSchema):
    element: str
    present: bool
    comment: str | None = None


class EETextNote(BaseSchema):
    """Passage exact d'un texte + explication (point fort ou note de la copie modèle)."""
    excerpt: str
    explanation: str = ""


class EEModelAnswer(BaseSchema):
    text: str = ""
    notes: list[EETextNote] = Field(default_factory=list)


class EENextLevel(BaseSchema):
    target: str | None = None
    actions: list[str] = Field(default_factory=list)


class EETaskFeedback(BaseSchema):
    corrected_text: str = ""
    main_strengths: list[str] = Field(default_factory=list)
    main_weaknesses: list[str] = Field(default_factory=list)
    consigne_elements: list[EEConsigneElement] = Field(default_factory=list)
    highlights: list[EETextNote] = Field(default_factory=list)
    model_answer: EEModelAnswer | None = None
    next_level: EENextLevel | None = None
    opinion_start: str | None = None  # tâche 3 : début de la partie opinion


class EECorrectionItem(BaseSchema):
    error: str  # passage exact du texte du candidat
    correction: str
    explanation: str = ""
    notion: str | None = None  # identifiant de GRAMMAR_NOTIONS (prompts.py)
    category: str | None = None
    task: str | int | None = None  # l'IA renvoie parfois 1 au lieu de "1"

class EEUsage(BaseSchema):
    """Consommation de la correction (visible en développement et par les admins)."""
    model: str | None = None
    input_tokens: int = 0
    output_tokens: int = 0
    cost_usd: float = 0
    duration_seconds: float = 0
    
class EECombinedCorrectionResponse(BaseSchema):
    global_assessment: EEGlobalAssessment
    criteria_scores: EECriteriaScores
    task_feedbacks: dict[str, EETaskFeedback] = Field(default_factory=dict)
    corrections: list[EECorrectionItem] = Field(default_factory=list)
    suggestions: list[str] = Field(default_factory=list)
    usage: EEUsage | None = None

class EEHistoryDetail(BaseSchema):
    """Une copie d'EE passée, avec sa correction, pour la rouvrir depuis l'historique."""
    source: str  # simulator | series
    series_number: int | None = None
    created_at: datetime
    texts: list[str]  # copies du candidat, tâches 1 à 3
    subjects: list[str]  # consignes des tâches 1 à 3
    documents: list[str] = Field(default_factory=list)  # tâche 3
    correction: EECombinedCorrectionResponse | None = None  # None : en attente de correction