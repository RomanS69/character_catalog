# Character Catalog - Design Document

**Author:** Chertkov Roman  **Version:** 1.0 (Practical 13: CLI)

## 1. Introduction
A small application for browsing and creating game characters.
This version implements only the console user interface (CLI).
Core and data layers are simple stubs and will be extended later.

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

### 5.4 Extensibility
new commands (e.g. for the game) are added as a new CommandStrategy and
plugged with `cli.use_strategy`, without changing CLI (Open-Closed).
New output formats are added as new Renderer classes.

## 6. Data
Character: name (str), hp (int), power (int), image_url (str).
File format: JSON list of such objects.

## 7. Test plan
Manual run of all commands; later: pytest unit tests for ArgParser, 
Catalog and JsonRepository.