from core.character import Character


class Catalog:
    """Stores stub (default) characters and characters created by the user."""

    def __init__(self) -> None:
        self._defaults = [
            Character("Twilight", 100, 50, "https://example.com/twilight.png"),
            Character("Luna", 200, 80, "https://example.com/luna.png"),
        ]
        self._user_characters: list[Character] = []

    def get_all(self) -> list[Character]:
        """Return default and user characters together."""
        return self._defaults + self._user_characters

    def get_user_characters(self) -> list[Character]:
        """Return only characters created by the user."""
        return self._user_characters

    def set_user_characters(self, characters: list[Character]) -> None:
        """Replace user characters (used after loading from a file)."""
        self._user_characters = characters

    def add(self, character: Character) -> None:
        """Add a new user character."""
        self._user_characters.append(character)

    def find(self, name: str) -> Character | None:
        """Find a character by name, ignoring letter case."""
        for character in self.get_all():
            if character.name.lower() == name.lower():
                return character
        return None
