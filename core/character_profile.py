from dataclasses import dataclass


@dataclass
class CharacterProfile:
    """Character data received from an external source, ready for any UI."""

    name: str
    title: str
    element: str
    weapon: str
    rarity: int
    region: str
    description: str
    image_url: str
    local_image: str = ""
