from core.character_profile import CharacterProfile


class ProfileParser:
    """Converts raw JSON data from the API into core models."""

    def parse(self, data) -> CharacterProfile:
        """Build a profile from a JSON dict. Raises ValueError if data is bad."""
        if not isinstance(data, dict) or "name" not in data:
            raise ValueError("Character not found.")
        return CharacterProfile(
            name=data["name"],
            title=data.get("title", ""),
            element=data.get("elementText", ""),
            weapon=data.get("weaponText", ""),
            rarity=data.get("rarity", 0),
            region=data.get("region", ""),
            description=data.get("description", ""),
            image_url=self._find_image(data.get("images")),
        )

    def parse_names(self, data) -> list[str]:
        """Build a list of names from a JSON list. Raises ValueError if bad."""
        if not isinstance(data, list):
            raise ValueError("List of names not found.")
        return [str(name) for name in data]

    def _find_image(self, images) -> str:
        """Return the first link from the images block or an empty string."""
        if isinstance(images, dict):
            for value in images.values():
                if isinstance(value, str) and value.startswith("http"):
                    return value
        return ""
