from abc import ABC, abstractmethod


class ImageStoreError(Exception):
    """Raised when an image cannot be saved or found."""


class ImageStore(ABC):
    """Interface for a storage that keeps character images locally."""

    @abstractmethod
    def get_local_path(self, name: str, url: str) -> str:
        """Return the path of a local image file, downloading it if needed."""
