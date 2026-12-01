# Character Catalog - Design Document

**Author:** Chertkov Roman  **Version:** 1.5 (Final release)

## 1. Introduction
Character Catalog is a small application for browsing and creating game characters. It implements the "character catalog" project theme: character data is downloaded from the genshin-db API and parsed in the Core layer, shown as cards with portraits in a graphical window (PyQt6) or as text in a console, portraits are cached as local files and user-created characters are saved to a JSON file. The application is built as a layered (n-tier) project covered by unit tests and is delivered as Windows executables in a GitHub release. The text game theme is not part of this project.

## 2. Requirements
- List all characters (with sorting) and refresh the list from storage.
- Show full information about a character, including a link to its image.
- Create a new character through a dialog.
- Save user-created characters between runs.
- Show downloaded characters as cards (portrait, name, short info) in a scrollable window.
- Download a character by name or load several characters from the server list.

## 3. Assumptions and constraints
- Python 3.10+. The standard library is enough for Core, Data and CLI; the GUI uses PyQt6 (the only external dependency, listed in requirements.txt).
- Building the executables additionally needs PyInstaller (development-only dependency, listed in requirements-dev.txt). End users need nothing installed.
- Persistence is a JSON file (characters.json).
- Default characters are hardcoded stubs.

## 4. Architecture
Layered (n-tier) architecture; dependencies point inwards:

CLI / GUI (presentation) -> Core (business logic) -> Data (persistence)

| Layer | Package | Responsibility |
|-------|---------|----------------|
| Presentation | cli, gui | Console input and output; graphical window with character cards |
| Core | core | Models (Character, CharacterProfile), Catalog, ProfileParser, ProfileService, interfaces CharacterSource and ImageStore |
| Data | data | JsonRepository (save/load), GenshinApiSource (API), FileImageStore (image cache) |
| Tests | tests | pytest unit tests |

## 5. CLI design
### 5.1 Components
- **CLI** (Facade): `use_strategy`, `exec_command`, `display`, `run`.
- **ArgParser / Args**: parses `selector arg1 --option value` (uses shlex to support quotes) into an Args object.
- **CommandStrategy** (Strategy): base class holding a table selector -> handler. Concrete strategies: **CatalogCommands** (list, refresh, show, create) and **ProfileCommands** (names, fetch, profiles).
- **Renderer** (abstraction): `render(item) -> str`. Implementations: CharacterRenderer (full info) and CharacterListRenderer (short list) for catalog characters, ProfileRenderer (full info) and ProfileListRenderer (short list) for downloaded characters.

### 5.2 Flow
1. `CLI.run` reads a line
2. `ArgParser` converts it to Args.
3. CLI asks each registered strategy whether it has the selector.
4. The strategy handler runs, using Catalog / JsonRepository / ProfileService and printing through `CLI.display` with a Renderer.

### 5.3 Commands
| Command | Description |
|---------|-------------|
| list [--sort name\|hp\|power] | Show all characters |
| refresh | Reload saved characters from the file |
| show <name> | Full info with image link |
| create | Dialog: name, HP, power, image URL; saves automatically |
| help / exit | Help / quit |
| names | Show character names available on the server |
| fetch <name> | Download a character from the server and show it |
| profiles | Show downloaded characters |

### 5.4 Extensibility
New commands (e.g. for the game) are added as a new CommandStrategy and
plugged with `cli.use_strategy`, without changing CLI (Open-Closed).
New output formats are added as new Renderer classes.

## 6. Data
Character: name (str), hp (int), power (int), image_url (str).
File format: JSON list of such objects.
Downloaded profiles are kept in memory only and are requested again after a restart; their portraits are stored as image files (see section 9).

## 7. Test plan
Unit tests are written with pytest in the `tests` folder and follow the Arrange-Act-Assert structure. Run them with `python -m pytest`.

| Test file | What is checked |
|-----------|-----------------|
| test_arg_parser.py | selector, arguments, options, quotes, empty and bad input |
| test_profile_parser.py | JSON to model mapping, default values, bad data, image link choice |
| test_catalog.py | default and user characters, case-insensitive search |
| test_json_repository.py | save and load round trip, missing file (temporary folder) |
| test_profile_service.py | loading a profile and its image, image failure, bad data (fake source and image store) |

Because Core depends on the interfaces `CharacterSource` and `ImageStore`, the service is tested with simple fake classes, without network and disk. The CLI, the GUI and the real API are checked manually: run every console command, load characters in the GUI, check the portrait cache and run the built executables.

## 8. Business logic layer (Core)

### 8.1 Components
- **CharacterProfile**: model of a character received from the API (name, title, element, weapon, rarity, region, description, image_url). It is a plain data container, ready to be turned into a ViewModel by a GUI.
- **ProfileParser**: converts raw JSON (dict/list) to models. Reads only the needed fields, missing optional fields get default values, wrong data raises ValueError.
- **CharacterSource** (interface): provides raw JSON (`get_names`, `get_character`) and raises `CharacterSourceError` if the source is unreachable. Defined in Core, implemented in the Data layer (**GenshinApiSource**, genshin-db-api), so Core does not depend on HTTP (Dependency Inversion, Strategy).
- **ProfileService** (Facade): the single entry point of Core for the UI: `get_available_names`, `load(name)`, `get_loaded`.
- **ImageStore** (interface): returns a local file path for a character image (`get_local_path`) and raises `ImageStoreError` on failure. Implemented in the Data layer by **FileImageStore**.

### 8.2 Data flow
UI -> ProfileService.load(name) -> CharacterSource (API) -> raw JSON -> ProfileParser -> CharacterProfile -> stored in the service -> UI.

### 8.3 Field mapping (API -> model)
| API field | Model field |
|-----------|-------------|
| name | name |
| title | title |
| elementText | element |
| weaponText | weapon |
| rarity | rarity |
| region | region |
| description | description |
| images (first link) | image_url |

### 8.4 Error handling
Unreachable server -> CharacterSourceError; unknown character or bad JSON -> ValueError. The UI shows a message and continues working.

### 8.5 Notes
The project implements the character catalog theme, so game mechanics (damage formulas, turns, save games) are not part of it.

## 9. Data persistence

### 9.1 Approach
Serialization to files is used instead of a database. User characters are serialized to JSON (`characters.json`, working directory). Portraits are binary data, so they are stored as plain image files. A database is not needed for such a small amount of simple data.

### 9.2 Image cache
- Location: `<user home>/.character_catalog/images/` (a hidden folder in the user directory, so the application does not clutter other folders).
- File name: lower-cased character name with spaces replaced by `_`, plus the extension from the image URL (for example `hu_tao.png`).
- Flow: `ProfileService.load` -> `ImageStore.get_local_path(name, url)`. If the file exists, its path is returned without any network request. Otherwise the image is downloaded, written to the file and the path is returned. The path is stored in `CharacterProfile.local_image`.
- Policy: images never expire. To refresh an image, delete its file.

### 9.3 Dependencies and errors
Core depends only on the `ImageStore` interface. If saving an image fails (no link, no network, no disk access), `local_image` stays empty and the character is still loaded; the console shows "not saved" and the GUI shows a "No image" placeholder.

### 9.4 Limitations
Downloaded character profiles themselves are kept in memory only and are fetched again after restart; the image files are reused.

## 10. Graphical user interface (GUI)

### 10.1 Technology
The GUI is written with PyQt6 (Python bindings of the Qt framework). It is a second presentation layer next to the CLI. It depends only on Core (`ProfileService`, `CharacterProfile`) and does not know about the API or files, so both interfaces share the same Core. Start with `python main.py gui`. PyQt is imported only when the GUI starts, so the console mode works without it.

### 10.2 Components
- **MainWindow** (`QMainWindow`): the application window. Contains a toolbar (`QLineEdit`, buttons **Fetch** and **Load 5**), the card list and a status bar. It acts as a Facade over `ProfileService`.
- **CardList** (`QScrollArea`): a reusable scrollable vertical list; scrolling with the scrollbar and the mouse wheel is provided by Qt.
- **CardView** (`QFrame`): one character card. Contains a portrait (`QLabel` with `QPixmap`), the name, the title and a line with element, weapon, rarity and region.

### 10.3 Widget tree
MainWindow -> central widget -> toolbar (QLineEdit, QPushButton, QPushButton) and CardList -> container -> CardView* -> QLabel (portrait), QLabel (name), QLabel (title), QLabel (info). The tree is an application of the Composite pattern; widgets are arranged with Qt layouts (QHBoxLayout, QVBoxLayout).

### 10.4 Events and data flow
The GUI is event-driven: widget signals (`clicked`, `returnPressed`) are connected to handler methods (slots).
1. The user presses **Fetch** (or **Load 5**).
2. `MainWindow` calls `ProfileService.load(name)` (or `get_available_names` first).
3. The service downloads and parses the data and saves the portrait through `ImageStore` (see section 9).
4. `MainWindow` creates a `CardView` for the returned `CharacterProfile` and adds it to the list. A character that is already shown is not added twice.

### 10.5 Portraits
The card uses the local file from `CharacterProfile.local_image`. The image is loaded with `QPixmap` and scaled to 100x100 keeping the aspect ratio. If there is no file or it cannot be read, a grey "No image" placeholder is shown.

### 10.6 Errors
`CharacterSourceError` and `ValueError` from Core are shown in the status bar; the window keeps working.

### 10.7 Limitations
Network requests run in the UI thread, so the window can freeze for a moment while loading. Cards are not saved between runs; the cached portraits are reused.

## 11. Build and deployment

### 11.1 Delivery method
The application is delivered as ready-made executables (direct delivery of compiled files). The files are published in a GitHub release, the source code stays available in the repository. The executables are not stored in git.

### 11.2 Tool and configuration
Executables are built with PyInstaller. Because Python has no separate library files per layer, the packages `core`, `data`, `cli` and `gui`, the Python interpreter and PyQt6 are packed into a single file (`--onefile`). This is the Release configuration: only the code needed to run is included.

| Executable | Entry point | Options | Purpose |
|------------|-------------|---------|---------|
| CharacterCatalog.exe | app_gui.py | `--onefile --windowed` | Graphical interface, no console window |
| CharacterCatalogCLI.exe | main.py | `--onefile --exclude-module PyQt6` | Console interface, PyQt6 is not included to keep it small |

`app_gui.py` is a tiny entry point that calls `run_gui` from `main.py`, so the code is not duplicated.

### 11.3 Build dependencies and steps
- Windows, Python 3.10+.
- `pip install -r requirements-dev.txt` installs PyQt6, PyInstaller and pytest.
- `python build.py` builds both executables into the `dist` folder (`build/`, `dist/` and `*.spec` are ignored by git).

### 11.4 Runtime requirements
Python is not required. An internet connection is needed to download characters and portraits. The application writes to the user directory only: the image cache `~/.character_catalog/images` and, in console mode, `characters.json` in the working directory.

### 11.5 Limitations
- The executables are built for Windows only; for another OS the build must be run on that OS.
- The files are not code-signed, so Windows SmartScreen can show a warning.
- The first start of a one-file executable is slower because it unpacks itself to a temporary folder.