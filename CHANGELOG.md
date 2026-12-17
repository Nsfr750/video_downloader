# Changelog

All notable changes to Video Downloader will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Persistent settings in `data/settings.json` (`settings.py`), editable from the Settings tab (GUI) and the new Settings menu (CLI)
- Authentication for premium sites: cookies from the browser, cookies file (Netscape `cookies.txt`) or username and password; the password is asked once per session and never saved
- ffmpeg location setting, for an ffmpeg that is not in the `PATH`, with "found / not found" status
- "Prefer H.264" setting for auto, MP4 and MKV: most compatible video instead of AV1/VP9 (max 1080p on YouTube)
- Node.js, ffmpeg, settings and authentication in the translated help, usage guide and troubleshooting texts
- Tests for settings, ffmpeg location, H.264 preference, authentication, CLI settings menu and GUI settings panel
- `docs/TROUBLESHOOTING.md`: troubleshooting guide (download, quality/conversion, authentication and application problems)
- `tests/README.md`: how to run and write the tests
- `.github/CODEOWNERS` and `.github/FUNDING.yml` (sponsor button with PayPal)

### Changed

- CLI main menu: "Settings" is option 8, "Exit" is now option 9
- The GUI Settings tab scrolls, so it stays usable in small windows
- Troubleshooting: Node.js (or Deno) is suggested for "Requested format is not available"

### Fixed

- PyInstaller build: `yt_dlp_ejs` (YouTube challenge solver and its `.js` files) is explicitly collected

## [1.2.0] - 2026-12-17

### Added

- ffmpeg detection: the quality and conversion options adapt to whether ffmpeg is installed
- Tests for format conversion, JavaScript runtimes and the no-ffmpeg fallback

### Fixed

- YouTube downloads failing with "Requested format is not available": Node.js is now enabled as JavaScript runtime for the YouTube challenges (yt-dlp enables only deno by default)
- "best" quality now merges the best video and audio streams when ffmpeg is installed; without ffmpeg only pre-merged formats are requested
- GUI dark theme unreadable on Windows 10 (white text on white background): Fusion style and full dark stylesheet
- Format conversion did not work: MP3/M4A/WAV now extract the audio track (only the audio stream is downloaded), MP4/WEBM merge into their container preferring compatible streams, MKV is remuxed and AVI is merged into MKV then re-encoded (Xvid + MP3)
- Warning in CLI and GUI (all languages) when a conversion is requested but ffmpeg is not installed; audio formats then fall back to the native M4A stream

### Changed

- Requires `yt-dlp[default]>=2026.12.6` (includes the `yt-dlp-ejs` challenge solver)
- Node.js (or deno) is required to download from YouTube; ffmpeg is recommended for high qualities and required for conversions
- An audio output format (MP3/M4A/WAV) downloads only the audio stream, whatever the selected quality

## [1.1.0] - 2026-11-18

### Added

- QR code for Monero donations in sponsor dialog
- Python 3.13 support with pyproject.toml configuration
- .python-version file for pyenv
- Quality selection options for video downloads (best, worst, 1080p, 720p, 480p, 360p, audio)
- Format conversion options (auto, mp4, webm, mkv, avi, mp3, m4a, wav)
- Quality selection dropdown in GUI
- Format selection dropdown in GUI
- Quality selection menu in CLI
- Format selection menu in CLI
- Playlist support: optional download of entire playlists, saved in a folder named after the playlist with numbered files
- Download history: every downloaded or failed video is recorded in `data/download_history.json`
- "Download History" menu in CLI and "Download History" tab in GUI, with clear function
- Shared download core (`download_core.py`) used by both CLI and GUI
- Usage guide and troubleshooting translated in all languages and available from the Help menu (CLI) and Help dialog (GUI)
- Tests for quality/format selection, update check, sponsor QR code, playlists and download history

### Changed

- Improved update check logic to properly handle version comparison
- Updated sponsor dialog to display QR code instead of text address
- Better error handling for GitHub API 404 errors
- Updated copyright from Nsfr750 to Tuxxle
- Fixed GUI translations for all hardcoded text
- A playlist URL downloads a single video unless the playlist option is enabled
- Download summary counts videos instead of URLs
- CLI main menu: "Download History" is option 7, "Exit" is now option 8

### Fixed

- Update system now correctly shows "latest version" message when no update is available
- Fixed syntax error in main_window.py
- All GUI text now properly translates when language is changed

## [1.0.0] - 2026-09-12

### Added

- Initial release
- Video download functionality using yt-dlp
- Multi-URL support
- Language system with support for English, Italian, Spanish, French, and German
- Logging system
- Menu interface
- Help system
- About and sponsor pages
- Update system
- Graphical User Interface (GUI) with PySide6
- Command Line Interface (CLI) mode with --cli flag
- Download progress indicators
- Log viewer in GUI
- Language switching in GUI
- GPLv3 LICENSE file
- SECURITY.md for security reporting
- Clean pycache script
