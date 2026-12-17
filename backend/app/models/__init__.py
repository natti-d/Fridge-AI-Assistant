"""Export all ORM models so SQLAlchemy metadata discovers every table."""

from app.models.ai_chat import AIChatMessage
from app.models.fridge_item import FridgeItem
from app.models.notification import Notification
from app.models.recipe import Recipe
from app.models.shopping_item import ShoppingListItem
from app.models.user import User

__all__ = [
    "User",
    "FridgeItem",
    "ShoppingListItem",
    "Recipe",
    "Notification",
    "AIChatMessage",
]
