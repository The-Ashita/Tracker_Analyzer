# Track Analyzer Engine (Python-based core)

# Features:

- Title extraction
- Artist cleanup
- Lowercase “x” joining
- Genre detection (CLUB, ELECTRO, PRO ELECTRO, MASHUP, PVT EDIT, BOOTLEG)
- One-genre priority logic
- KEY detection (VirtualDJ engine → KeyFinder fallback)
- BPM detection (VirtualDJ engine → Librosa fallback)
- Metadata writing
- Final filename formatting
- Logging system

# Windows EXE (Standalone Portable)
- Runs without installation
- Works on Windows 10
- Drag-and-drop support
- Real-time progress
- Output folder selection
- Auto logging

# Windows Context Menu Extension
An installer that adds:

👉 Right-click → Track Analyzer

This will process individual tracks without opening the main UI.


# Complete UI Design
Small, clean, DJ-friendly interface:
┌──────────────────────────────────────────────┐
│            Track Analyzer                    │
│----------------------------------------------│
│  Drag & Drop MP3 Files Here                  │
│  Auto-Rename • Auto-Key • Auto-BPM           │
│----------------------------------------------│
│  Output Log:                                  │
│  ...                                           │
└──────────────────────────────────────────────┘

# Installer Package
- EXE
- Context-menu installer
- Fonts + dependencies
- Instructions

# Complete Documentation
Including:
- Genre mapping
- Artist cleanup rules
- Title parsing rules
- BPM & Key detection accuracy explanation
- Troubleshooting
- Update instructions