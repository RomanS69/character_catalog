from abc import ABC, abstractmethod


class Renderer(ABC):
    """Base class for objects that turn data into console text."""

    @abstractmethod
    def render(self, item) -> str:
        """Return the text representation of the item."""
