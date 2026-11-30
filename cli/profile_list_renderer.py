from cli.renderer import Renderer
from core.character_profile import CharacterProfile


class ProfileListRenderer(Renderer):
    """Short numbered list of downloaded characters."""

    def render(self, item: list[CharacterProfile]) -> str:
        if not item:
            return "No characters downloaded yet."
        lines = []
        for number, profile in enumerate(item, start=1):
            lines.append(
                f"{number}. {profile.name} - {profile.element}, "
                f"{profile.weapon}, {profile.rarity} stars"
            )
        return "\n".join(lines)
