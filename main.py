from cli.catalog_commands import CatalogCommands
from cli.cli import CLI
from cli.profile_commands import ProfileCommands
from core.catalog import Catalog
from core.profile_parser import ProfileParser
from core.profile_service import ProfileService
from data.file_image_store import FileImageStore
from data.genshin_api_source import GenshinApiSource
from data.json_repository import JsonRepository


def main() -> None:
    """Assemble the aplication and start the console interface."""
    catalog = Catalog()
    repository = JsonRepository()
    catalog.set_user_characters(repository.load())
    service = ProfileService(GenshinApiSource(), ProfileParser(), FileImageStore())

    cli = CLI()
    cli.use_strategy(CatalogCommands(cli, catalog, repository))
    cli.use_strategy(ProfileCommands(cli, service))
    cli.run()


if __name__ == "__main__":
    main()
