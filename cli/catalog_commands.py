from cli.args import Args
from cli.character_list_renderer import CharacterListRenderer
from cli.character_renderer import CharacterRenderer
from cli.cli import CLI
from cli.command_strategy import CommandStrategy
from core.catalog import Catalog
from core.character import Character
from data.json_repository import JsonRepository


class CatalogCommands(CommandStrategy):
    """Commands for the character catalog: list, refresh, show, create."""

    SORT_KEYS = ("name", "hp", "power")

    def __init__(self, cli: CLI, catalog: Catalog, repository: JsonRepository) -> None:
        super().__init__()
        self._cli = cli
        self._catalog = catalog
        self._repository = repository
        self.register(
            "list", self._list, "list [--sort name|hp|power] - show all characters"
        )
        self.register(
            "refresh", self._refresh, "refresh - reload saved characters from the file"
        )
        self.register("show", self._show, "show <name> - full info and image link")
        self.register(
            "create", self._create, "create - add a new character and save it"
        )

    def _list(self, args: Args) -> None:
        characters = self._catalog.get_all()
        sort_key = args.options.get("--sort")
        if sort_key is not None:
            if sort_key not in self.SORT_KEYS:
                self._cli.show_message("Sort by: name, hp or power.")
                return
            characters = sorted(characters, key=lambda c: getattr(c, sort_key))
        self._cli.display(characters, CharacterListRenderer())

    def _refresh(self, args: Args) -> None:
        self._catalog.set_user_characters(self._repository.load())
        count = len(self._catalog.get_all())
        self._cli.show_message(f"Catalog refreshed: {count} characters.")

    def _show(self, args: Args) -> None:
        if not args.arguments:
            self._cli.show_message("Usage: show <name>")
            return
        character = self._catalog.find(" ".join(args.arguments))
        if character is None:
            self._cli.show_message("Character not found.")
            return
        self._cli.display(character, CharacterRenderer())

    def _create(self, args: Args) -> None:
        name = input("Name: ").strip()
        if not name or self._catalog.find(name) is not None:
            self._cli.show_message("Name is empty or already exists.")
            return
        hp = self._ask_number("HP: ")
        power = self._ask_number("Power: ")
        image_url = input("Image URL: ").strip()
        self._catalog.add(Character(name, hp, power, image_url))
        self._repository.save(self._catalog.get_user_characters())
        self._cli.show_message("Character created and saved.")

    def _ask_number(self, prompt: str) -> int:
        while True:
            value = input(prompt).strip()
            if value.isdigit():
                return int(value)
            print("Please enter a whole number.")
