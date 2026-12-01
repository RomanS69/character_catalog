from cli.renderer import Renderer
from core.character import Character


class CharacterListRenderer(Renderer):
    """Short numbered list of characters."""

    def render(self, item: list[Character]) -> str:
        if not item:
            return "Catalog is empty."
        lines = []
        for number, character in enumerate(item, start=1):
            lines.append(
                f"{number}. {character.name} "
                f"(HP {character.hp}, power {character.power})"
            )
        return "\n".join(lines)
