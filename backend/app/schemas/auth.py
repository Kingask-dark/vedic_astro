"""
Pydantic schemas for authentication requests and responses.
"""

from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, EmailStr, Field


# ── Request Schemas ───────────────────────────────────────────

class UserRegister(BaseModel):
    """User registration request payload."""
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=128, description="Minimum 8 characters")
    full_name: str = Field(..., min_length=2, max_length=200)


class UserLogin(BaseModel):
    """User login request payload."""
    email: EmailStr
    password: str


# ── Response Schemas ──────────────────────────────────────────

class UserResponse(BaseModel):
    """User profile response."""
    id: UUID
    email: str
    full_name: str
    created_at: datetime

    model_config = {"from_attributes": True}


class TokenResponse(BaseModel):
    """JWT token response after successful authentication."""
    access_token: str
    token_type: str = "bearer"
    user: UserResponse
