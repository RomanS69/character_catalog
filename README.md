# Character Catalog

Application for browsing and creating game characters. Character data is downloaded from the genshin-db API, shown as cards in a window or as text in a console, and portraits are cached as local files. (OOP course project)

## Download (no Python needed)
Windows executables are published in the
[latest release](https://github.com/RomanS69/character_catalog/releases):

- `CharacterCatalog.exe` - graphical interface (cards of characters)
- `CharacterCatalogCLI.exe` - console interface

An internet connection is required to download characters from the server.
Windows SmartScreen may warn about an unsigned file: choose "More info" -> "Run anyway".

## Run from source
Requires Python 3.10+. The console interface uses only the standard library, the graphical interface needs PyQt6:

    pip install -r requirements.txt

Console interface:

    python main.py

Graphical interface:

    python main.py gui

In the console type `help` to see the commands. Created characters are saved to `characters.json`.

## Run tests
    pip install -r requirements-dev.txt
    python -m pytest

## Build the executables
Build on Windows to get `.exe` files:

    pip install -r requirements-dev.txt
    python build.py

The result is placed in the `dist` folder.

## Documentation
See [DESIGN.md](DESIGN.md)