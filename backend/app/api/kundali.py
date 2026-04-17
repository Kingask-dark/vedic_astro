"""
Kundali API Routes
===================
POST /api/kundali/generate      — Generate a new Vedic Kundali
GET  /api/kundali/history       — List saved kundalis
GET  /api/kundali/{id}          — Get a specific kundali
POST /api/kundali/matchmaking   — Ashtakoot gun milan
"""

from uuid import UUID
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.models.user import User
from app.schemas.kundali import KundaliInput, KundaliResponse, KundaliListItem, MatchmakingInput, MatchmakingResponse
from app.services.kundali_service import generate_kundali, get_kundali_history, get_kundali_by_id, basic_matchmaking
from app.api.deps import get_current_user
from typing import List

router = APIRouter()


@router.post("/generate", response_model=KundaliResponse, status_code=201)
async def create_kundali(
    data: KundaliInput,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    Generate a complete Vedic Kundali with planetary positions,
    charts, dasha periods, yogas, and more.

    Requires authentication.
    """
    result = await generate_kundali(data, current_user.id, db)
    return result


@router.get("/history", response_model=List[KundaliListItem])
async def list_kundalis(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    List all saved kundalis for the authenticated user.

    Returns summaries ordered by creation date (newest first).
    """
    return await get_kundali_history(current_user.id, db)


@router.get("/{kundali_id}", response_model=KundaliResponse)
async def get_kundali(
    kundali_id: UUID,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    Retrieve a specific kundali by ID.

    Only returns kundalis belonging to the authenticated user.
    """
    return await get_kundali_by_id(kundali_id, current_user.id, db)


@router.post("/matchmaking", response_model=MatchmakingResponse)
async def matchmaking(
    data: MatchmakingInput,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    Perform Ashtakoot Gun Milan (8-factor matchmaking analysis)
    between two saved kundalis.

    Requires authentication. Both kundalis must belong to the user.
    """
    return await basic_matchmaking(data.bride_kundali_id, data.groom_kundali_id, current_user.id, db)
