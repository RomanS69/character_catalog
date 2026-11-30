import urllib.request
from pathlib import Path

from core.image_store import ImageStore, ImageStoreError


class FileImageStore(ImageStore):
    """Saves images as local files and reuses them (a simple cache)."""

    def __init__(self, folder: Path | None = None) -> None:
        self._folder = folder or Path.home() / ".character_catalog" / "images"

    def get_local_path(self, name: str, url: str) -> str:
        """Return the local file of the image, downloading it only if missing."""
        if not url:
            raise ImageStoreError("No image link.")
        suffix = Path(url).suffix or ".png"
        path = self._folder / (name.lower().replace(" ", "_") + suffix)
        if path.exists():
            return str(path)
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        try:
            self._folder.mkdir(parents=True, exist_ok=True)
            with urllib.request.urlopen(request, timeout=10) as response:
                path.write_bytes(response.read())
        except OSError as error:
            raise ImageStoreError(f"Cannot save image: {error}") from error
        return str(path)
