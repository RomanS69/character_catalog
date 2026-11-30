from core.character_profile import CharacterProfile
from core.character_source import CharacterSource
from core.image_store import ImageStore, ImageStoreError
from core.profile_parser import ProfileParser


class ProfileService:
    """Facade of the core: gets raw data, parses it and stores profiles."""

    def __init__(
        self, source: CharacterSource, parser: ProfileParser, image_store: ImageStore
    ) -> None:
        self._source = source
        self._parser = parser
        self._image_store = image_store
        self._profiles: dict[str, CharacterProfile] = {}

    def get_available_names(self) -> list[str]:
        """Return names of all characters the source can provide."""
        return self._parser.parse_names(self._source.get_names())

    def load(self, name: str) -> CharacterProfile:
        """Download, parse and remember one character with its image."""
        profile = self._parser.parse(self._source.get_character(name))
        try:
            profile.local_image = self._image_store.get_local_path(
                profile.name, profile.image_url
            )
        except ImageStoreError:
            profile.local_image = ""
        self._profiles[profile.name.lower()] = profile
        return profile

    def get_loaded(self) -> list[CharacterProfile]:
        """Return all characters loaded so far."""
        return list(self._profiles.values())
