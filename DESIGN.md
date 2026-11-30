# Character Catalog - Design Document

**Author:** Chertkov Roman  **Version:** 1.1 (Practical 14: Business logic)

## 1. Introduction
A small application for browsing and creating game characters.
This version implements the console user interface (CLI) and the business
logic layer (Core): downloading character data from a web API and parsing
it into models. Saving downloaded data is planned for the Data layer.

## 2. Requirements
- List all characters (with sorting) and refresh the list from storage.
- Show full information about a character, including a link to its image.
- Create a new character through a dialog.
- Save user-created characters between runs.

## 3. Assumptions and constraints
- Python 3.10+, standard library only.
- Persistence is a JSON file (characters.json).
- Default characters are hardcoded stubs.

## 4. Architecture
Layered (n-tier) architecture; dependencies point inwards:

CLI (presentation) -> Core (business logic) -> Data (persistence)

| Layer | Package | Responsibility |
|-------|---------|----------------|
| Presentation | cli | Input parsing, commands, console output |
| Core | core | Character model, Catalog |
| Data | data | JsonRepository (save/load) |

## 5. CLI design
### 5.1 Components
- **CLI** (Facade): `use_strategy`, `exec_command`, `display`, `run`.
- **ArgParser / Args**: parses `selector arg1 --option value` (uses shlex to support quotes) into an Args object.
- **CommandStrategy** (Strategy): base class holding a table selector -> handler. **CatalogCommands** is the concrete strategy.
- **Renderer** (abstraction): `render(item) -> str`. Implementations: CharacterRenderer (full info) and CharacterListRenderer (short list).

### 5.2 Flow
1. `CLI.run` reads a line
2. `ArgParser` converts it to Args.
3. CLI asks each registered strategy whether it has the selector.
4. The strategy handler runs, using Catalog / JsonRepository and printing through `CLI.display` with a Renderer.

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
Downloaded profiles are kept in memory only; saving them is planned for the Data layer.

## 7. Test plan
Manual run of all commands; later: pytest unit tests for ArgParser, 
Catalog and JsonRepository.

## 8. Business logic layer (Core)

### 8.1 Components
- **CharacterProfile**: model of a character received from the API (name, title, element, weapon, rarity, region, description, image_url). It is a plain data container, ready to be turned into a ViewModel by a GUI.
- **ProfileParser**: converts raw JSON (dict/list) to models. Reads only the needed fields, missing optional fields get default values, wrong data raises ValueError.
- **CharacterSource** (interface): provides raw JSON (`get_names`, `get_character`) and raises `CharacterSourceError` if the source is unreachable. Defined in Core, implemented in the Data layer (**GenshinApiSource**, genshin-db-api), so Core does not depend on HTTP (Dependency Inversion, Strategy).
- **ProfileService** (Facade): the single entry point of Core for the UI: `get_available_names`, `load(name)`, `get_loaded`.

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
Game mechanics (damage formulas, turns) are not part of this version: the project implements the character catalog theme.