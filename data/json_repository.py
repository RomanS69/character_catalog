import json
from dataclasses import asdict

from core.character import Character


class JsonRepository:
    """Saves and loads user characters in a JSON file."""

    def __init__(self, path: str = "characters.json") -> None:
        self._path = path

    def save(self, characters: list[Character]) -> None:
        """Write the characters to the file."""
        with open(self._path, "w", encoding="utf=8") as file:
            json.dump([asdict(c) for c in characters], file, indent=4)

    def load(self) -> list[Character]:
        """Read the characters from the file; return an empty list if no file."""
        try:
            with open(self._path, "r", encoding="utf-8") as file:
                return [Character(**item) for item in json.load(file)]
        except FileNotFoundError:
            return []
