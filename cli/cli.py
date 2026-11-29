from cli.arg_parser import ArgParser
from cli.command_strategy import CommandStrategy
from cli.renderer import Renderer


class CLI:
    """Facade of the console interface: reads input, runs commands, prints."""

    def __init__(self) -> None:
        self._parser = ArgParser()
        self._strategies: list[CommandStrategy] = []

    def use_strategy(self, strategy: CommandStrategy) -> None:
        """Plug in a set of commands."""
        self._strategies.append(strategy)

    def display(self, item, renderer: Renderer) -> None:
        """Print an item using the given renderer."""
        print(renderer.render(item))

    def show_message(self, text: str) -> None:
        """Print a plain message."""
        print(text)

    def exec_command(self, raw: str) -> None:
        """Parse the input and run the matching command."""
        try:
            args = self._parser.parse(raw)
        except ValueError:
            print("Invalid input: check your quotes.")
            return
        if not args.selector:
            return
        if args.selector == "help":
            self._print_help()
            return
        for strategy in self._strategies:
            if strategy.has(args.selector):
                strategy.execute(args)
                return
        print(f"Unknown command: {args.selector}. Type 'help'.")

    def run(self) -> None:
        """Main input loop. Type 'exit' to quit."""
        print("Character catalog. Type 'help' for commands.")
        while True:
            raw = input("> ")
            if raw.strip() == "exit":
                break
            self.exec_command(raw)

    def _print_help(self) -> None:
        for strategy in self._strategies:
            for selector, text in strategy.get_descriptions().items():
                print(f"  {selector:<8} {text}")
        print("  help     show this help")
        print("  exit     quit the program")
