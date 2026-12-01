"""Transparent clock-only Miss Minutes with a basic Windows voice-input test."""
import subprocess

from PySide6.QtCore import QThread, Signal, Qt
from PySide6.QtWidgets import QVBoxLayout, QWidget

from .character import ClockCharacter


class VoiceListener(QThread):
    recognized = Signal(str)
    failed = Signal(str)

    def run(self):
        # Uses Windows' built-in System.Speech recognizer; no extra pip package.
        script = r"""
Add-Type -AssemblyName System.Speech
try {
    $engine = New-Object System.Speech.Recognition.SpeechRecognitionEngine
    $engine.LoadGrammar((New-Object System.Speech.Recognition.DictationGrammar))
    $engine.SetInputToDefaultAudioDevice()
    Write-Output '__READY__'
    $result = $engine.Recognize([TimeSpan]::FromSeconds(8))
    if ($null -ne $result -and $result.Text.Trim().Length -gt 0) {
        Write-Output $result.Text
    } else {
        Write-Output '__NO_SPEECH__'
    }
    $engine.Dispose()
} catch {
    Write-Error $_
    exit 2
}
"""
        try:
            proc = subprocess.run(
                ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script],
                capture_output=True,
                text=True,
                timeout=18,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            )
            if proc.returncode != 0:
                detail = (proc.stderr or proc.stdout).strip()
                self.failed.emit(detail or "Windows speech recognition could not start.")
                return
            lines = [line.strip() for line in proc.stdout.splitlines()
                     if line.strip() and line.strip() != "__READY__"]
            if lines and lines[-1] != "__NO_SPEECH__":
                self.recognized.emit(lines[-1])
            else:
                self.failed.emit("I couldn't hear a clear phrase. Please try again.")
        except subprocess.TimeoutExpired:
            self.failed.emit("Listening timed out. Click the clock and try again.")
        except Exception as exc:
            self.failed.emit(str(exc))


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
        self.setFixedSize(300, 330)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.character = ClockCharacter(self)
        self.character.setMinimumSize(300, 330)
        layout.addWidget(self.character)
        self.character.clicked.connect(self.start_listening)
        self.listener = None

    def start_listening(self):
        if self.listener is not None and self.listener.isRunning():
            return
        self.character.set_mood("listening")
        self.listener = VoiceListener(self)
        self.listener.recognized.connect(self.on_recognized)
        self.listener.failed.connect(self.on_listening_failed)
        self.listener.start()

    def on_recognized(self, text):
        self.character.set_mood("happy")
        print(f"Miss Minutes heard: {text}", flush=True)

    def on_listening_failed(self, message):
        self.character.set_mood("idle")
        print(f"Miss Minutes voice input: {message}", flush=True)
