from cli.catalog_commands import CatalogCommands
from cli.cli import CLI
from core.catalog import Catalog
from data.json_repository import JsonRepository


def main() -> None:
    """Assemble the aplication and start the console interface."""
    catalog = Catalog()
    repository = JsonRepository()
    catalog.set_user_characters(repository.load())

    cli = CLI()
    cli.use_strategy(CatalogCommands(cli, catalog, repository))
    cli.run()


if __name__ == "__main__":
    main()
