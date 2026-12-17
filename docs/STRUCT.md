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
├── download_core.py        # yt-dlp options, conversions, authentication, playlists, history
├── settings.py             # Persistent settings (data/settings.json, password never saved)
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
│   ├── main_window.py      # Main window and dark theme
│   └── settings_panel.py   # Download settings and authentication widgets
├── lang/                   # Language system
│   ├── language_manager.py # Language management
│   └── translations.py     # Translation strings
├── docs/                   # Documentation
│   ├── STRUCT.md           # This file
│   └── TROUBLESHOOTING.md  # Solutions to common problems
├── tests/                  # Test files (pytest)
│   ├── README.md           # How to run and write the tests
│   └── conftest.py         # Shared fixtures (isolated history/settings, mocked ffmpeg)
├── .github/                # GitHub configuration
│   ├── CODEOWNERS          # Default reviewers of the pull requests
│   └── FUNDING.yml         # Sponsor button (PayPal)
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
  - ffmpeg detection, in the `PATH` or in the configured location (`ffmpeg_available`, `conversion_needs_missing_ffmpeg`)
  - H.264 preference (`H264_SORT`, `H264_FORMATS`)
  - authentication for premium sites (`auth_options`, `password_required`)
  - JavaScript runtimes for the YouTube challenges (`JS_RUNTIMES`: deno, node)
  - playlist handling and download history recording
- **settings.py**: Persistent settings (`Settings`, `SettingsManager`, `get_settings`, `save_settings`): ffmpeg location, H.264 preference, authentication method, browser, cookies file and username. The password is kept in memory only
- **history.py**: Persistent download history
- **logger.py**: Logging system for application events and errors
- **view_log.py**: Interface for viewing application logs

### UI Modules

- **ui/main_window.py**: PySide6 main window (download, logs, history and settings tabs), Fusion dark theme (`DARK_STYLESHEET`), password prompt before a download
- **ui/settings_panel.py**: `SettingsPanel` widget editing the download settings and the authentication, saved immediately
- **menu.py**: CLI menu system, including the settings and authentication menus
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
2. If the username and password login is configured, the password is asked once per session
3. `build_ydl_options` builds the yt-dlp options from the choices and the settings:
   - format selector depending on the quality, the output format and ffmpeg
   - format sorting (H.264 preference, container compatibility)
   - conversion postprocessors (only when ffmpeg is found)
   - ffmpeg location and authentication options
   - JavaScript runtimes used to solve the YouTube challenges
4. `download_url` runs yt-dlp and records every video in the download history

## Data Files

- **data/settings.json**: settings (no password)
- **data/download_history.json**: download history
- **logs/**: application logs

The `data/` folder is excluded from git.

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
