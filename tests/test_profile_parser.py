import pytest

from core.profile_parser import ProfileParser

FULL_DATA = {
    "name": "Hu Tao",
    "title": "Fragrance in Thaw",
    "elementText": "Pyro",
    "weaponText": "Polearm",
    "rarity": 5,
    "region": "Liyue",
    "description": "The 77th Director.",
    "images": {"mihoyo_icon": "https://example.com/a.png"},
}


def test_parse_full_data() -> None:
    # Arrange
    parser = ProfileParser()
    # Act
    profile = parser.parse(FULL_DATA)
    # Assert
    assert profile.name == "Hu Tao"
    assert profile.element == "Pyro"
    assert profile.weapon == "Polearm"
    assert profile.rarity == 5
    assert profile.image_url == "https://example.com/a.png"


def test_parse_uses_defaults_for_missing_fields() -> None:
    # Arrange
    parser = ProfileParser()
    # Act
    profile = parser.parse({"name": "Aether"})
    # Assert
    assert profile.title == ""
    assert profile.rarity == 0
    assert profile.image_url == ""


def test_parse_bad_data_raises() -> None:
    # Arrange
    parser = ProfileParser()
    # Act and assert
    with pytest.raises(ValueError):
        parser.parse(None)
    with pytest.raises(ValueError):
        parser.parse({"title": "no name"})


def test_parse_names() -> None:
    # Arrange
    parser = ProfileParser()
    # Act
    names = parser.parse_names(["Amber", "Kaeya"])
    # Assert
    assert names == ["Amber", "Kaeya"]


def test_parse_names_bad_data_raises() -> None:
    # Arrange
    parser = ProfileParser()
    # Act and assert
    with pytest.raises(ValueError):
        parser.parse_names({"name": "Amber"})


def test_parse_skips_images_that_are_not_links() -> None:
    # Arrange
    parser = ProfileParser()
    data = {
        "name": "Amber",
        "images": {
            "mihoyo_icon": "none",
            "hoyowiki_icon": "https://example.com/b.png",
        },
    }
    # Act
    profile = parser.parse(data)
    # Assert
    assert profile.image_url == "https://example.com/b.png"
