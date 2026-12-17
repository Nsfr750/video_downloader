# Video Downloader Project Structure

## Overview

Video Downloader is a Python application for downloading videos from the internet using yt-dlp.

**Version**: 1.2.0

## Directory Structure

```text
video_downloader/
├── main.py                 # Main application entry point (CLI/GUI selection)
├── version.py              # Version information (Semantic Versioning 2.0.0)
├── __init__.py             # Package metadata (version, author, copyright)
├── download_core.py        # yt-dlp options, conversions, playlists, history recording
├── history.py              # Download history (data/download_history.json)
├── logger.py               # Logging system
├── view_log.py             # Log viewing functionality
├── menu.py                 # CLI menu
├── help.py                 # Help system
├── about.py                # About information
├── sponsor.py              # Sponsor information and Monero QR code (qrcode + Wand)
├── update.py               # Update system
├── clean_pycache.py        # Removes __pycache__ folders
├── build_exe.sh            # PyInstaller build script
├── build.conf              # Build configuration for build_exe.sh
├── ui/                     # PySide6 GUI
│   └── main_window.py      # Main window and dark theme
├── lang/                   # Language system
│   ├── language_manager.py # Language management
│   └── translations.py     # Translation strings
├── docs/                   # Documentation
│   └── STRUCT.md           # This file
├── tests/                  # Test files (pytest)
├── assets/                 # Icons and Windows version info (version_info.txt)
├── README.md               # Project documentation
├── TO_DO.md                # To-do list
├── CHANGELOG.md            # Changelog
├── SECURITY.md             # Security policy
├── pyproject.toml          # Project metadata and dependencies
└── requirements.txt        # Python dependencies
```

## Module Descriptions

### Core Modules

- **main.py**: Main application entry point that handles URL input and video download
- **download_core.py**: yt-dlp logic shared by CLI and GUI:
  - quality selectors, with and without ffmpeg (`QUALITY_OPTIONS`, `QUALITY_OPTIONS_NO_FFMPEG`)
  - output format conversion (`conversion_options`): audio extraction for mp3/m4a/wav, merge/remux/convert for mp4/webm/mkv/avi
  - ffmpeg detection (`ffmpeg_available`, `conversion_needs_missing_ffmpeg`)
  - JavaScript runtimes for the YouTube challenges (`JS_RUNTIMES`: deno, node)
  - playlist handling and download history recording
- **history.py**: Persistent download history
- **logger.py**: Logging system for application events and errors
- **view_log.py**: Interface for viewing application logs

### UI Modules

- **ui/main_window.py**: PySide6 main window (download, logs, history and settings tabs), Fusion dark theme (`DARK_STYLESHEET`)
- **menu.py**: CLI menu system
- **help.py**: Help system and documentation
- **about.py**: About information and credits
- **sponsor.py**: Sponsor and donation information

### System Modules

- **update.py**: Update checking and installation system
- **lang/language_manager.py**: Language management system
- **lang/translations.py**: Translation strings for supported languages (en, it, es, fr, de)

### Data

- **version.py**: Application version following Semantic Versioning 2.0.0
- **docs/**: Documentation files
- **tests/**: Test files using pytest
- **assets/**: Images, icons, and other assets

## Download Flow

1. The URL, quality and output format are chosen in the CLI menu or in the GUI
2. `build_ydl_options` builds the yt-dlp options:
   - format selector depending on the quality, the output format and ffmpeg
   - conversion postprocessors (only when ffmpeg is installed)
   - JavaScript runtimes used to solve the YouTube challenges
3. `download_url` runs yt-dlp and records every video in the download history

## External Programs

- **Node.js** or **deno**: required by yt-dlp-ejs to download from YouTube
- **ffmpeg**: required to merge separate video/audio streams and for every conversion

## Build System

- Python
- Black for code formatting
- Pytest for testing
- PyInstaller via `build_exe.sh` / `build.conf`

## License

GPLv3
