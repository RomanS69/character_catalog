from pathlib import Path

from core.character import Character
from data.json_repository import JsonRepository


def test_save_and_load_round_trip(tmp_path: Path) -> None:
    # Arrange
    repository = JsonRepository(str(tmp_path / "characters.json"))
    characters = [Character("Nova", 10, 5, "https://example.com/n.png")]
    # Act
    repository.save(characters)
    loaded = repository.load()
    # Assert
    assert loaded == characters


def test_load_missing_file_returns_empty_list(tmp_path: Path) -> None:
    # Arrange
    repository = JsonRepository(str(tmp_path / "none.json"))
    # Act
    loaded = repository.load()
    # Assert
    assert loaded == []
