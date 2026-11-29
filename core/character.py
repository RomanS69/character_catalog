from dataclasses import dataclass


@dataclass
class Character:
    """A catalog character with basic stats and a link to its artwork."""

    name: str
    hp: int
    power: int
    image_url: str
