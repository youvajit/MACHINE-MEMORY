"""Original, animated full-body clock mascot for Miss Minutes."""
import math

from PySide6.QtCore import Qt, QTimer, Signal, QRectF, QPointF
from PySide6.QtGui import QBrush, QColor, QPainter, QPen, QPainterPath
from PySide6.QtWidgets import QWidget


class ClockCharacter(QWidget):
    """A fully vector-drawn mascot; face, arms and legs animate independently."""

    clicked = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(250, 285)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.phase = 0.0
        self.blink = 0.0
        self.talking = False
        self.mood = "idle"
        self._blink_countdown = 0
        self._press_global = None
        self._window_offset = None
        self._dragged = False
        self._tick = QTimer(self)
        self._tick.timeout.connect(self._advance)
        self._tick.start(40)

    def set_mood(self, mood: str):
        if mood in {"idle", "listening", "thinking", "speaking", "happy"}:
            self.mood = mood
            self.talking = mood == "speaking"
            self.update()

    def _advance(self):
        self.phase += 0.075
        self._blink_countdown += 1
        if self._blink_countdown >= 92:
            self.blink = 1.0
            self._blink_countdown = 0
        elif self.blink > 0:
            self.blink = max(0.0, self.blink - 0.18)
        self.update()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._press_global = event.globalPosition().toPoint()
            self._window_offset = self._press_global - self.window().frameGeometry().topLeft()
            self._dragged = False
            event.accept()
        else:
            super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if self._press_global is not None and event.buttons() & Qt.MouseButton.LeftButton:
            current = event.globalPosition().toPoint()
            if (current - self._press_global).manhattanLength() >= 6:
                self._dragged = True
                self.window().move(current - self._window_offset)
            event.accept()
        else:
            super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            if not self._dragged:
                self.clicked.emit()
            self._press_global = None
            self._window_offset = None
            event.accept()
        else:
            super().mouseReleaseEvent(event)

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        sx = self.width() / 280.0
        sy = self.height() / 310.0
        p.translate((self.width() - 280 * min(sx, sy)) / 2,
                    (self.height() - 310 * min(sx, sy)) / 2)
        scale = min(sx, sy)
        p.scale(scale, scale)

        bob = math.sin(self.phase) * 2.8
        swing = math.sin(self.phase * 0.8) * 5
        body_y = 92 + bob
        outline = QColor("#542d1c")
        orange = QColor("#e5a027")
        dark = QColor("#251b3d")
        glove = QColor("#eee9f5")

        # Soft grounding shadow
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor(30, 20, 35, 35))
        p.drawEllipse(QRectF(82, 286, 116, 12))

        # Legs behind the clock body
        pen = QPen(dark, 6, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap)
        p.setPen(pen)
        p.drawLine(QPointF(119, body_y + 115), QPointF(126, 267 + bob))
        p.drawLine(QPointF(163, body_y + 115), QPointF(160, 267 + bob))

        # Shoes
        p.setPen(QPen(outline, 2.2))
        p.setBrush(QBrush(QColor("#d98d19")))
        p.drawRoundedRect(QRectF(99, 261 + bob, 47, 24, ), 9, 9)
        p.drawRoundedRect(QRectF(145, 261 + bob, 43, 24), 9, 9)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor("#f2b83f"))
        p.drawRoundedRect(QRectF(95, 273 + bob, 53, 12), 6, 6)
        p.drawRoundedRect(QRectF(143, 273 + bob, 49, 12), 6, 6)

        # Arms and striped cuffs
        p.setPen(QPen(outline, 7, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        if self.mood == "happy":
            p.drawLine(QPointF(76, body_y + 46), QPointF(42, body_y + 17 + swing))
            p.drawLine(QPointF(204, body_y + 49), QPointF(239, body_y + 24 - swing))
        elif self.mood == "listening":
            p.drawLine(QPointF(76, body_y + 50), QPointF(42, body_y + 63))
            p.drawLine(QPointF(204, body_y + 50), QPointF(237, body_y + 64))
        else:
            p.drawLine(QPointF(76, body_y + 50), QPointF(43, body_y + 68 + swing))
            p.drawLine(QPointF(204, body_y + 50), QPointF(237, body_y + 70 - swing))

        p.setPen(QPen(outline, 1.8))
        p.setBrush(QColor("#c77c16"))
        p.drawRoundedRect(QRectF(30, body_y + 57 + swing, 19, 29), 5, 5)
        p.drawRoundedRect(QRectF(230, body_y + 58 - swing, 19, 29), 5, 5)
        p.setPen(QPen(QColor("#f4c04f"), 3))
        for y in (body_y + 64 + swing, body_y + 75 + swing):
            p.drawLine(QPointF(31, y), QPointF(48, y))
        for y in (body_y + 65 - swing, body_y + 76 - swing):
            p.drawLine(QPointF(231, y), QPointF(248, y))

        # Gloves
        p.setPen(QPen(outline, 2))
        p.setBrush(glove)
        p.drawEllipse(QRectF(23, body_y + 77 + swing, 29, 27))
        p.drawEllipse(QRectF(224, body_y + 77 - swing, 30, 27))
        p.drawRoundedRect(QRectF(26, body_y + 62 + swing, 12, 25), 6, 6)
        p.drawRoundedRect(QRectF(239, body_y + 64 - swing, 12, 24), 6, 6)

        # Clock body
        p.setPen(QPen(outline, 3.2))
        p.setBrush(orange)
        p.drawEllipse(QRectF(48, body_y, 184, 184))
        p.setPen(QPen(QColor("#f7c45c"), 2))
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.drawArc(QRectF(56, body_y + 8, 168, 168), 25 * 16, 130 * 16)

        # Clock ticks
        p.setPen(QPen(outline, 3.5, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        for angle in range(0, 360, 30):
            a = math.radians(angle - 90)
            r1, r2 = (69, 79) if angle % 90 == 0 else (74, 79)
            x1, y1 = 140 + math.cos(a) * r1, body_y + 92 + math.sin(a) * r1
            x2, y2 = 140 + math.cos(a) * r2, body_y + 92 + math.sin(a) * r2
            p.drawLine(QPointF(x1, y1), QPointF(x2, y2))

        # Eyes with blink animation
        eye_h = max(3.0, 43 * (1.0 - self.blink * 0.94))
        p.setPen(QPen(outline, 1.8))
        p.setBrush(QColor("#f4eff8"))
        p.drawEllipse(QRectF(82, body_y + 40 + (43-eye_h)/2, 31, eye_h))
        p.drawEllipse(QRectF(167, body_y + 40 + (43-eye_h)/2, 31, eye_h))
        if self.blink < 0.75:
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(dark)
            p.drawEllipse(QRectF(97, body_y + 53, 12, 27))
            p.drawEllipse(QRectF(181, body_y + 53, 12, 27))
            p.setBrush(QColor("#ffffff"))
            p.drawEllipse(QRectF(100, body_y + 56, 4, 7))
            p.drawEllipse(QRectF(184, body_y + 56, 4, 7))
        # Eyelashes
        p.setPen(QPen(outline, 1.7, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        for x in (88, 96, 104, 172, 180, 188):
            p.drawLine(QPointF(x, body_y + 39), QPointF(x - 2, body_y + 33))

        # Nose and animated mouth
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(outline)
        p.drawEllipse(QRectF(136, body_y + 83, 8, 8))
        p.setPen(QPen(outline, 2))
        p.setBrush(QColor("#fff4e8"))
        mouth_h = 15 if self.talking and int(self.phase * 3) % 2 == 0 else 8
        if self.mood == "happy":
            mouth_h = 14
        p.drawRoundedRect(QRectF(117, body_y + 116, 46, mouth_h), 7, 7)
        if mouth_h > 10:
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(QColor("#c97d82"))
            p.drawEllipse(QRectF(130, body_y + 124, 20, 5))

        # Tiny highlight gives the face a friendly glossy finish
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QColor(255, 235, 180, 100))
        p.drawEllipse(QRectF(68, body_y + 26, 17, 8))
        p.end()
