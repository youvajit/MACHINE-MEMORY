"""Floating Miss Minutes desktop companion UI."""
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTextEdit, QFrame
)
from .character import ClockCharacter


class MissMinutesWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Miss Minutes")
        self.setWindowFlags(
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.resize(390, 690)
        self._drag_offset = None
        self._listening = False
        self._build_ui()

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(8, 8, 8, 8)
        panel = QFrame()
        panel.setObjectName("panel")
        panel.setStyleSheet("""
            QFrame#panel { background: #171b2b; border: 1px solid #d6a84f;
                           border-radius: 22px; }
            QLabel { color: #f4ead2; }
            QTextEdit { background: #101421; color: #f4ead2; border: 1px solid #343b50;
                        border-radius: 12px; padding: 9px; }
            QLineEdit { background: #101421; color: white; border: 1px solid #596078;
                        border-radius: 12px; padding: 10px; }
            QPushButton { background: #d6a84f; color: #171b2b; border: 0;
                          border-radius: 10px; padding: 9px 13px; font-weight: bold; }
            QPushButton:hover { background: #edc66f; }
        """)
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(16, 12, 16, 14)
        layout.setSpacing(8)

        top = QHBoxLayout()
        title = QLabel("MISS MINUTES")
        title.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        top.addWidget(title)
        top.addStretch()
        close_btn = QPushButton("×")
        close_btn.setFixedWidth(34)
        close_btn.clicked.connect(self.close)
        top.addWidget(close_btn)
        layout.addLayout(top)

        self.character = ClockCharacter()
        self.character.clicked.connect(self._on_character_clicked)
        layout.addWidget(self.character, 3)

        self.status = QLabel("READY • DESKTOP COMPANION")
        self.status.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status.setStyleSheet("color: #b8c0d8; letter-spacing: 2px;")
        layout.addWidget(self.status)

        self.chat = QTextEdit()
        self.chat.setReadOnly(True)
        self.chat.setFont(QFont("Segoe UI", 9))
        self.chat.setMaximumHeight(115)
        self.chat.append("Miss Minutes: Hi! I'm here on your desktop. Click my character to switch to listening mode.\n")
        layout.addWidget(self.chat)

        row = QHBoxLayout()
        self.entry = QLineEdit()
        self.entry.setPlaceholderText("Type a message…")
        self.entry.returnPressed.connect(self._send_message)
        row.addWidget(self.entry, 1)
        send_btn = QPushButton("Send")
        send_btn.clicked.connect(self._send_message)
        row.addWidget(send_btn)
        layout.addLayout(row)

        note = QLabel("Character animation is live • Voice and AI are next")
        note.setAlignment(Qt.AlignmentFlag.AlignCenter)
        note.setStyleSheet("color: #8d96b0; font-size: 10px;")
        layout.addWidget(note)
        root.addWidget(panel)

    def _on_character_clicked(self):
        self._listening = not self._listening
        if self._listening:
            self.character.set_mood("listening")
            self.status.setText("LISTENING MODE • VOICE NOT CONNECTED YET")
            self.chat.append("Miss Minutes: I'm in listening mode. Microphone support is coming next.")
        else:
            self.character.set_mood("idle")
            self.status.setText("READY • DESKTOP COMPANION")

    def _send_message(self):
        message = self.entry.text().strip()
        if not message:
            return
        self.chat.append(f"You: {message}")
        self.character.set_mood("thinking")
        self.status.setText("THINKING • AI NOT CONNECTED YET")
        self.chat.append("Miss Minutes: Message received! AI conversation will be connected in the next stage.\n")
        self.character.set_mood("speaking")
        self.status.setText("SPEAKING ANIMATION • AUDIO NOT CONNECTED")
        self.entry.clear()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_offset = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event):
        if self._drag_offset is not None and event.buttons() & Qt.MouseButton.LeftButton:
            self.move(event.globalPosition().toPoint() - self._drag_offset)
            event.accept()

    def mouseReleaseEvent(self, event):
        self._drag_offset = None
