"""Health and readiness endpoints."""

from typing import Dict

from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import get_db

router = APIRouter()


@router.get("/health", summary="Service and database health check")
def health_check(db: Session = Depends(get_db)) -> Dict[str, str]:
    """Verify the FastAPI service is running and database connectivity works."""
    db.execute(text("SELECT 1"))
    return {
        "status": "ok",
        "app": settings.APP_NAME,
        "environment": settings.APP_ENV,
        "database": "connected",
    }
