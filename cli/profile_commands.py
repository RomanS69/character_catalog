from cli.args import Args
from cli.cli import CLI
from cli.command_strategy import CommandStrategy
from cli.profile_list_renderer import ProfileListRenderer
from cli.profile_renderer import ProfileRenderer
from core.character_source import CharacterSourceError
from core.profile_service import ProfileService


class ProfileCommands(CommandStrategy):
    """Commands for characters downloaded from the server."""

    def __init__(self, cli: CLI, service: ProfileService) -> None:
        super().__init__()
        self._cli = cli
        self._service = service
        self.register(
            "names", self._names, "names - show character names available on the server"
        )
        self.register(
            "fetch", self._fetch, "fetch <name> - download a character from the server"
        )
        self.register(
            "profiles", self._profiles, "profiles - show downloaded characters"
        )

    def _names(self, args: Args) -> None:
        try:
            names = self._service.get_available_names()
        except (CharacterSourceError, ValueError) as error:
            self._cli.show_message(str(error))
            return
        self._cli.show_message(", ".join(names))

    def _fetch(self, args: Args) -> None:
        if not args.arguments:
            self._cli.show_message("Usage: fetch <name>")
            return
        try:
            profile = self._service.load(" ".join(args.arguments))
        except (CharacterSourceError, ValueError) as error:
            self._cli.show_message(str(error))
            return
        self._cli.display(profile, ProfileRenderer())

    def _profiles(self, args: Args) -> None:
        self._cli.display(self._service.get_loaded(), ProfileListRenderer())
