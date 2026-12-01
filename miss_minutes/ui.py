"""Minimal transparent floating clock-only Miss Minutes companion."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget

from .character import ClockCharacter


class MissMinutesWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Miss Minutes")
        self.setWindowFlags(
            Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating, True)
        self.setFixedSize(300, 330)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.character = ClockCharacter(self)
        self.character.setMinimumSize(300, 330)
        layout.addWidget(self.character)

        # Keep the first version intentionally clock-only: no panel, chat,
        # title bar, status text, or visible controls.
