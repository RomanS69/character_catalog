# Character Catalog

Application for browsing and creating game characters (OOP course, Practical 16).

## Install
The console interface uses only the standard library. The graphical interface needs PyQt6:

    pip install -r requirements.txt

## Run
Console interface:

    python main.py

Graphical interface (cards of characters downloaded from the server):

    python main.py gui

In the console type `help` to see the commands. Created characters are saved to `characters.json`.

## Documentation
See [DESIGN.md](DESIGN.md)