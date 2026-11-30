from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout

from core.character_profile import CharacterProfile


class CardView(QFrame):
    """Card of one character: portrait, name and short information."""

    IMAGE_SIZE = 100

    def __init__(self, profile: CharacterProfile) -> None:
        super().__init__()
        self.setFrameShape(QFrame.Shape.StyledPanel)
        layout = QHBoxLayout(self)
        layout.addWidget(self._create_portrait(profile.local_image))
        layout.addLayout(self._create_texts(profile), stretch=1)

    def _create_portrait(self, path: str) -> QLabel:
        """Make a label with the scaled portrait or a grey placeholder."""
        label = QLabel()
        label.setFixedSize(self.IMAGE_SIZE, self.IMAGE_SIZE)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pixmap = QPixmap(path)
        if pixmap.isNull():
            label.setText("No image")
            label.setStyleSheet("background-color: #dddddd;")
        else:
            label.setPixmap(
                pixmap.scaled(
                    self.IMAGE_SIZE,
                    self.IMAGE_SIZE,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )
        return label

    def _create_texts(self, profile: CharacterProfile) -> QVBoxLayout:
        """Make a column with the name, title and short info."""
        name = QLabel(profile.name)
        name.setStyleSheet("font-size: 16px; font-weight: bold;")
        title = QLabel(profile.title)
        title.setStyleSheet("color: gray;")
        info = QLabel(
            f"{profile.element} | {profile.weapon} | "
            f"{profile.rarity} stars | {profile.region}"
        )
        info.setWordWrap(True)
        layout = QVBoxLayout()
        layout.addWidget(name)
        layout.addWidget(title)
        layout.addWidget(info)
        layout.addStretch()
        return layout
