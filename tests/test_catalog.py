from core.catalog import Catalog
from core.character import Character


def test_get_all_contains_defaults_and_added() -> None:
    # Arrange
    catalog = Catalog()
    default_count = len(catalog.get_all())
    # Act
    catalog.add(Character("Nova", 10, 5, ""))
    # Assert
    assert len(catalog.get_all()) == default_count + 1
    assert len(catalog.get_user_characters()) == 1


def test_find_ignores_letter_case() -> None:
    # Arrange
    catalog = Catalog()
    # Act
    character = catalog.find("TWILIGHT")
    # Assert
    assert character is not None
    assert character.name == "Twilight"


def test_find_unknown_returns_none() -> None:
    # Arrange
    catalog = Catalog()
    # Act
    character = catalog.find("Nobody")
    # Assert
    assert character is None
