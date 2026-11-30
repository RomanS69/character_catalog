from abc import ABC, abstractmethod
from typing import Any


class CharacterSourceError(Exception):
    """Raised when the data source cannot be reached."""


class CharacterSource(ABC):
    """Interface for any provider of raw character data (API, file, stub)."""

    @abstractmethod
    def get_names(self) -> Any:
        """Return raw JSON data with all character names."""

    @abstractmethod
    def get_character(self, name: str) -> Any:
        """Return raw JSON data of one character."""
