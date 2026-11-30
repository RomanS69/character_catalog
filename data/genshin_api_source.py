import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

from core.character_source import CharacterSource, CharacterSourceError


class GenshinApiSource(CharacterSource):
    """Gets raw character data from the genshin-db-api web service."""

    BASE_URL = "https://genshin-db-api.vercel.app/api/v5/characters"

    def get_names(self) -> Any:
        return self._request({"query": "names", "matchCategories": "true"})

    def get_character(self, name: str) -> Any:
        return self._request({"query": name})

    def _request(self, params: dict[str, str]) -> Any:
        """Send a GET request and return decoded JSON (None if not found)."""
        url = self.BASE_URL + "?" + urllib.parse.urlencode(params)
        try:
            with urllib.request.urlopen(url, timeout=10) as response:
                text = response.read().decode("utf-8")
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return None
            raise CharacterSourceError(f"Server error: {error.code}") from error
        except OSError as error:
            raise CharacterSourceError(f"Cannot reach the API: {error}") from error
        if not text.strip():
            return None
        return json.loads(text)
