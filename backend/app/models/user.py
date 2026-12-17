"""User ORM model including dietary preferences and allergies."""

from datetime import datetime, timezone
from typing import TYPE_CHECKING, List, Optional

from sqlalchemy import Boolean, DateTime, Integer, JSON, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    from app.models.ai_chat import AIChatMessage
    from app.models.fridge_item import FridgeItem
    from app.models.notification import Notification
    from app.models.recipe import Recipe
    from app.models.shopping_item import ShoppingListItem


class User(Base):
    """Registered user account and dietary profile."""

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    username: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    full_name: Mapped[Optional[str]] = mapped_column(String(150), nullable=True)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    # Dietary profile (stored as JSON arrays for flexibility across SQLite & Postgres)
    dietary_preferences: Mapped[Optional[List[str]]] = mapped_column(JSON, default=list)
    allergies: Mapped[Optional[List[str]]] = mapped_column(JSON, default=list)
    preferred_ai_model: Mapped[str] = mapped_column(String(50), default="openai", nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    fridge_items: Mapped[List["FridgeItem"]] = relationship(
        "FridgeItem", back_populates="owner", cascade="all, delete-orphan"
    )
    shopping_items: Mapped[List["ShoppingListItem"]] = relationship(
        "ShoppingListItem", back_populates="owner", cascade="all, delete-orphan"
    )
    recipes: Mapped[List["Recipe"]] = relationship(
        "Recipe", back_populates="owner", cascade="all, delete-orphan"
    )
    notifications: Mapped[List["Notification"]] = relationship(
        "Notification", back_populates="owner", cascade="all, delete-orphan"
    )
    ai_messages: Mapped[List["AIChatMessage"]] = relationship(
        "AIChatMessage", back_populates="owner", cascade="all, delete-orphan"
    )
