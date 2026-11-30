import PyInstaller.__main__


def build() -> None:
    """Build the GUI and the console executables into the dist folder."""
    PyInstaller.__main__.run(
        ["--onefile", "--windowed", "--name", "CharacterCatalog", "app_gui.py"]
    )
    PyInstaller.__main__.run(
        [
            "--onefile",
            "--name",
            "CharacterCatalogCLI",
            "--exclude-module",
            "PyQt6",
            "main.py",
        ]
    )


if __name__ == "__main__":
    build()
