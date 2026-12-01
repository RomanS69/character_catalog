import pytest

from core.character_source import CharacterSource
from core.image_store import ImageStore, ImageStoreError
from core.profile_parser import ProfileParser
from core.profile_service import ProfileService


class SourceFake(CharacterSource):
    """Returns the given data for any character request."""

    def __init__(self, data) -> None:
        self._data = data

    def get_names(self):
        return ["Amber"]

    def get_character(self, name: str):
        return self._data


class ImageStoreFake(ImageStore):
    """Returns a fixed path, or fails if told to."""

    def __init__(self, fail: bool = False) -> None:
        self._fail = fail

    def get_local_path(self, name: str, url: str) -> str:
        if self._fail:
            raise ImageStoreError("Cannot save image.")
        return "images/amber.png"


def test_load_parses_and_saves_image() -> None:
    # Arrange
    service = ProfileService(
        SourceFake({"name": "Amber"}), ProfileParser(), ImageStoreFake()
    )
    # Act
    profile = service.load("amber")
    # Assert
    assert profile.name == "Amber"
    assert profile.local_image == "images/amber.png"
    assert service.get_loaded() == [profile]


def test_load_keeps_profile_when_image_fails() -> None:
    # Arrange
    service = ProfileService(
        SourceFake({"name": "Amber"}), ProfileParser(), ImageStoreFake(fail=True)
    )
    # Act
    profile = service.load("amber")
    # Assert
    assert profile.local_image == ""
    assert len(service.get_loaded()) == 1


def test_load_bad_data_raises_value_error() -> None:
    # Arrange
    service = ProfileService(SourceFake(None), ProfileParser(), ImageStoreFake())
    # Act and assert
    with pytest.raises(ValueError):
        service.load("nobody")
