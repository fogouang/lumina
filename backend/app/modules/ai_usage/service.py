"""
Enregistrement de la consommation de l'IA.
"""

import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.ai_usage.models import AIUsageLog


async def record_ai_usage(
    db: AsyncSession,
    *,
    user_id: uuid.UUID | None,
    feature: str,
    usage: dict | None,
) -> None:
    """Ajoute une ligne au journal. Le commit est fait par l'appelant."""
    if not usage:
        return
    db.add(
        AIUsageLog(
            user_id=user_id,
            feature=feature,
            model=usage.get("model"),
            input_tokens=int(usage.get("input_tokens") or 0),
            output_tokens=int(usage.get("output_tokens") or 0),
            cost_usd=float(usage.get("cost_usd") or 0),
            duration_seconds=float(usage.get("duration_seconds") or 0),
        )
    )