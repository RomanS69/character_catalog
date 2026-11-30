from PyQt6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from core.character_profile import CharacterProfile
from core.character_source import CharacterSourceError
from core.profile_service import ProfileService
from gui.card_list import CardList
from gui.card_view import CardView


class MainWindow(QMainWindow):
    """Main window: toolbar on top and a scrollable list of character cards."""

    SAMPLE_COUNT = 5

    def __init__(self, service: ProfileService) -> None:
        super().__init__()
        self.setWindowTitle("Character Catalog")
        self.resize(560, 600)
        self._service = service
        self._shown: set[str] = set()
        self._name_input = QLineEdit()
        self._name_input.setPlaceholderText("Character name")
        self._cards = CardList()
        self._build_layout()
        self._set_status("Enter a name and press Fetch.")

    def _build_layout(self) -> None:
        fetch_button = QPushButton("Fetch")
        sample_button = QPushButton("Load 5")
        self._name_input.returnPressed.connect(self._fetch)
        fetch_button.clicked.connect(self._fetch)
        sample_button.clicked.connect(self._load_sample)

        toolbar = QHBoxLayout()
        toolbar.addWidget(self._name_input, stretch=1)
        toolbar.addWidget(fetch_button)
        toolbar.addWidget(sample_button)

        layout = QVBoxLayout()
        layout.addLayout(toolbar)
        layout.addWidget(self._cards)
        central = QWidget()
        central.setLayout(layout)
        self.setCentralWidget(central)

    def _set_status(self, text: str) -> None:
        """Show a message in the status bar and redraw the window."""
        self.statusBar().showMessage(text)
        QApplication.processEvents()

    def _fetch(self) -> None:
        """Download the character typed in the entry and add its card."""
        name = self._name_input.text().strip()
        if not name:
            self._set_status("Enter a name first.")
            return
        self._load_names([name])

    def _load_sample(self) -> None:
        """Download the first few characters from the server list."""
        self._set_status("Loading names...")
        try:
            names = self._service.get_available_names()[: self.SAMPLE_COUNT]
        except (CharacterSourceError, ValueError) as error:
            self._set_status(str(error))
            return
        self._load_names(names)

    def _load_names(self, names: list[str]) -> None:
        for name in names:
            self._set_status(f"Loading {name}...")
            try:
                profile = self._service.load(name)
            except (CharacterSourceError, ValueError) as error:
                self._set_status(str(error))
                return
            self._add_card(profile)
        self._set_status(f"Cards: {len(self._shown)}")

    def _add_card(self, profile: CharacterProfile) -> None:
        key = profile.name.lower()
        if key in self._shown:
            return
        self._shown.add(key)
        self._cards.add_card(CardView(profile))
