from dataclasses import dataclass, field


@dataclass
class Args:
    """Parsed user input: command selector, arguments and options."""

    selector: str = ""
    arguments: list[str] = field(default_factory=list)
    options: dict[str, str] = field(default_factory=dict)
