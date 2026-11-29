from cli.renderer import Renderer
from core.character import Character


class CharacterRenderer(Renderer):
    """Full information about one character, including the image link."""

    def render(self, item: Character) -> str:
        return (
            f"Name:  {item.name}\n"
            f"HP:    {item.hp}\n"
            f"Power: {item.power}\n"
            f"Image: {item.image_url}\n"
        )
