"""Auth API endpoints - user authentication via X-User-Email header.

Google OAuth is handled by NextAuth.js on the frontend. The backend trusts
the X-User-Email header set by the authenticated frontend session.
"""

from datetime import datetime, timezone
from typing import Optional

from fastapi import APIRouter, Depends, Header, HTTPException
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.schemas.user import UserResponse

router = APIRouter()


def is_valid_domain(email: str) -> bool:
    """Check if email belongs to themany.com domain (case-insensitive)."""
    return email.lower().endswith("@themany.com")


def get_current_user(
    x_user_email: Optional[str] = Header(None),
    db: Session = Depends(get_db),
) -> Optional[User]:
    """Get or create user from X-User-Email header.

    If no header is provided, returns None.
    If header is present, looks up user by email (case-insensitive).
    If user doesn't exist, auto-creates with name derived from email prefix.
    Updates last_login_at on every call.
    """
    if not x_user_email:
        return None

    # Look up user by email (case-insensitive)
    user = db.query(User).filter(func.lower(User.email) == x_user_email.lower()).first()

    if not user:
        # Auto-create user from email
        name = x_user_email.split("@")[0]
        user = User(
            email=x_user_email.lower(),
            name=name,
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    # Update last_login_at
    user.last_login_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(user)

    return user


def require_user(
    user: Optional[User] = Depends(get_current_user),
) -> User:
    """Dependency that requires an authenticated user. Raises 401 if no user."""
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return user


@router.get("/me", response_model=UserResponse)
async def get_me(user: User = Depends(require_user)):
    """Get current authenticated user info."""
    return user


@router.post("/logout")
async def logout():
    """Logout endpoint - session managed by frontend."""
    return {"status": "ok"}
