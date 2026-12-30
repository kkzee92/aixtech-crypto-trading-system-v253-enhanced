"""Base strategy interface (v253)."""

from typing import Any, Dict
from abc import ABC, abstractmethod


class BaseStrategy(ABC):
    """Abstract base for asset-class strategies."""

    @abstractmethod
    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        """Return structured signal dict with action, confidence, size_hint, rationale."""
        pass
