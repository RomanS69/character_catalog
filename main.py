import sys

from cli.catalog_commands import CatalogCommands
from cli.cli import CLI
from cli.profile_commands import ProfileCommands
from core.catalog import Catalog
from core.profile_parser import ProfileParser
from core.profile_service import ProfileService
from data.file_image_store import FileImageStore
from data.genshin_api_source import GenshinApiSource
from data.json_repository import JsonRepository


def build_service() -> ProfileService:
    """Create the core service with its data-layer dependencies."""
    return ProfileService(GenshinApiSource(), ProfileParser(), FileImageStore())


def run_cli() -> None:
    """Assemble the application and start the console interface."""
    catalog = Catalog()
    repository = JsonRepository()
    catalog.set_user_characters(repository.load())

    cli = CLI()
    cli.use_strategy(CatalogCommands(cli, catalog, repository))
    cli.use_strategy(ProfileCommands(cli, build_service()))
    cli.run()


def run_gui() -> None:
    """Start the graphical interface (PyQt is imported only here)."""
    from PyQt6.QtWidgets import QApplication

    from gui.main_window import MainWindow

    app = QApplication(sys.argv)
    window = MainWindow(build_service())
    window.show()
    sys.exit(app.exec())


def main() -> None:
    """Start the GUI with the 'gui' argument, otherwise the console interface."""
    if len(sys.argv) > 1 and sys.argv[1] == "gui":
        run_gui()
    else:
        run_cli()


if __name__ == "__main__":
    main()
