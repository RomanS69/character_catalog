import shlex

from cli.args import Args


class ArgParser:
    """Turns a raw input string into an Args object."""

    def parse(self, raw: str) -> Args:
        """Parse 'selector arg1 --flag value'. Raises ValueError on bad quotes."""
        parts = shlex.split(raw)
        if not parts:
            return Args()
        args = Args(selector=parts[0])
        option = ""
        for part in parts[1:]:
            if part.startswith("-"):
                option = part
            elif option:
                args.options[option] = part
                option = ""
            else:
                args.arguments.append(part)
        return args
