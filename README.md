# Miss Minutes — Desktop Companion

A Windows-first, floating desktop assistant built with Python and PySide6.

## Current build
- Frameless floating desktop window that stays above other windows.
- Draggable character panel with a gently animated clock-style character.
- Local chat interface scaffold.
- Clean separation between UI and future AI/voice services.

## Planned build stages
1. Desktop character and chat UI (current).
2. AI conversation with a user-provided API key stored locally, never committed.
3. Speech input and spoken responses.
4. User-approved desktop actions with confirmation for consequential operations.
5. Windows executable packaging with PyInstaller.

## Requirements
- Windows 10/11
- Python 3.10 or newer

## Run on Windows
```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

## Build an executable
After testing the app locally:
```powershell
pyinstaller --noconfirm --onefile --windowed --name MissMinutes main.py
```
The executable will be created in the `dist` folder.

## Security
Do not commit API keys, passwords, or personal tokens. Desktop actions will be restricted to explicit, user-approved commands. The microphone will have a visible active state and user-controlled start/stop.

## License and character assets
This is an original clock-themed assistant concept. Use original artwork and branding rather than copyrighted show assets.
