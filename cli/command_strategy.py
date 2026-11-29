from collections.abc import Callable

from cli.args import Args


class CommandStrategy:
    """Base class for a set of commands that can be plugged into the CLI."""

    def __init__(self) -> None:
        self._handlers: dict[str, Callable[[Args], None]] = {}
        self._descriptions: dict[str, str] = {}

    def register(
        self, selector: str, handler: Callable[[Args], None], description: str
    ) -> None:
        """Add a command with its handler function and help text."""
        self._handlers[selector] = handler
        self._descriptions[selector] = description

    def has(self, selector: str) -> bool:
        """Check whether this strategy knows the command."""
        return selector in self._handlers

    def get_descriptions(self) -> dict[str, str]:
        """Return help texts of all commands."""
        return self._descriptions

    def execute(self, args: Args) -> None:
        """Run the handler of the command from args."""
        self._handlers[args.selector](args)
