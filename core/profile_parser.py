from core.character_profile import CharacterProfile


class ProfileParser:
    """Converts raw JSON data from the API into core models."""

    IMAGE_KEYS = ("mihoyo_icon", "hoyowiki_icon", "card")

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
        """Return the first working link from the images block by priority."""
        if isinstance(images, dict):
            for key in self.IMAGE_KEYS:
                value = images.get(key)
                if isinstance(value, str) and value.startswith("http"):
                    return value
        return ""
