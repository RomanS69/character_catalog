from PyQt6.QtWidgets import QScrollArea, QVBoxLayout, QWidget


class CardList(QScrollArea):
    """Scrollable vertical list of character cards."""

    def __init__(self) -> None:
        super().__init__()
        self.setWidgetResizable(True)
        container = QWidget()
        self._layout = QVBoxLayout(container)
        self._layout.addStretch()
        self.setWidget(container)

    def add_card(self, card: QWidget) -> None:
        """Put a card at the end of the list (before the stretch)."""
        self._layout.insertWidget(self._layout.count() - 1, card)
