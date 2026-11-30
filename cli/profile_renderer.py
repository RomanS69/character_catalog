from cli.renderer import Renderer
from core.character_profile import CharacterProfile


class ProfileRenderer(Renderer):
    """Full information about one downloaded character."""

    def render(self, item: CharacterProfile) -> str:
        return (
            f"Name:    {item.name} ({item.title})\n"
            f"Element: {item.element}\n"
            f"Weapon:  {item.weapon}\n"
            f"Rarity:  {item.rarity} stars\n"
            f"Region:  {item.region}\n"
            f"Image:   {item.image_url}\n"
            f"Saved:   {item.local_image or 'not saved'}\n"
            f"{item.description}"
        )
