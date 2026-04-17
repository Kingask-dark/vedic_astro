"""
Authentication Service
=======================
Business logic for user registration, login, and profile retrieval.
"""

from uuid import UUID
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status

from app.models.user import User
from app.schemas.auth import UserRegister, UserLogin
from app.utils.security import hash_password, verify_password, create_access_token


async def register_user(data: UserRegister, db: AsyncSession) -> dict:
    """
    Register a new user account.

    - Checks for duplicate email.
    - Hashes the password with bcrypt.
    - Creates the User record.
    - Returns an access token + user profile.

    Raises:
        HTTPException 409: If email is already registered.
    """
    # Check for existing user with same email
    stmt = select(User).where(User.email == data.email)
    result = await db.execute(stmt)
    existing = result.scalar_one_or_none()

    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists.",
        )

    # Create the user
    user = User(
        email=data.email,
        hashed_password=hash_password(data.password),
        full_name=data.full_name,
    )
    db.add(user)
    await db.flush()
    await db.refresh(user)

    # Generate JWT
    token = create_access_token(user.id)

    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "created_at": user.created_at,
        },
    }


async def authenticate_user(data: UserLogin, db: AsyncSession) -> dict:
    """
    Authenticate a user with email + password.

    Returns an access token + user profile.

    Raises:
        HTTPException 401: If credentials are invalid.
    """
    stmt = select(User).where(User.email == data.email)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()

    if not user or not verify_password(data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )

    token = create_access_token(user.id)

    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "created_at": user.created_at,
        },
    }


async def get_user_by_id(user_id: UUID, db: AsyncSession) -> User:
    """
    Fetch a user by their UUID.

    Raises:
        HTTPException 404: If user is not found.
    """
    stmt = select(User).where(User.id == user_id)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found.",
        )

    return user
