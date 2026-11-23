# Schémas Pydantic pour la réponse
from pydantic import BaseModel


class MonthlyRevenueData(BaseModel):
    month: str
    revenue: float


class MonthlyUsersData(BaseModel):
    month: str
    nouveaux: int
    total: int


class MonthlySubscriptionsData(BaseModel):
    month: str
    actifs: int
    nouveaux: int


class AnalyticsData(BaseModel):
    monthly_revenue: list[MonthlyRevenueData]
    monthly_users: list[MonthlyUsersData]
    monthly_subscriptions: list[MonthlySubscriptionsData]
    

from app.shared.schemas.base import BaseSchema


class DashboardStats(BaseModel):
    total_users: int
    active_subscriptions: int
    total_revenue: float
    monthly_revenue: float
    total_payments: int
    active_series: int
    total_attempts: int

    # Consommation de l'IA (corrections EE : séries et simulateur)
    ai_corrections: int = 0
    ai_corrections_month: int = 0
    ai_cost_month_usd: float = 0
    ai_cost_total_usd: float = 0
    ai_avg_cost_usd: float = 0
    ai_avg_duration_seconds: float = 0