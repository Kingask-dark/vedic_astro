"""
Authentication API Routes
==========================
POST /api/auth/register  — Register a new user
POST /api/auth/login     — Login and receive a JWT
GET  /api/auth/me        — Get current user profile
"""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.models.user import User
from app.schemas.auth import UserRegister, UserLogin, TokenResponse, UserResponse
from app.services.auth_service import register_user, authenticate_user
from app.api.deps import get_current_user

router = APIRouter()


@router.post("/register", response_model=TokenResponse, status_code=201)
async def register(data: UserRegister, db: AsyncSession = Depends(get_db)):
    """
    Register a new user account.

    Returns a JWT access token and user profile on success.
    """
    result = await register_user(data, db)
    return result


@router.post("/login", response_model=TokenResponse)
async def login(data: UserLogin, db: AsyncSession = Depends(get_db)):
    """
    Authenticate with email and password.

    Returns a JWT access token and user profile on success.
    """
    result = await authenticate_user(data, db)
    return result


@router.get("/me", response_model=UserResponse)
async def get_profile(current_user: User = Depends(get_current_user)):
    """
    Get the authenticated user's profile.

    Requires a valid Bearer token in the Authorization header.
    """
    return current_user
