# Video Downloader

A Python application for downloading videos from the internet using yt-dlp.

**Version**: 1.2.0 - see [CHANGELOG.md](CHANGELOG.md)

## Features

- Download videos from multiple URLs
- Support for various video platforms (YouTube, Vimeo, etc.)
- Multi-language support (English, Italian, Spanish, French, German)
- Quality selection (best, worst, 1080p, 720p, 480p, 360p, audio)
- Format conversion (auto, mp4, webm, mkv, avi, mp3, m4a, wav)
- Playlist support (optional download of entire playlists)
- Download history (CLI menu and GUI tab)
- Logging system
- Easy-to-use interface
- Graphical User Interface (GUI) with PySide6 and dark theme
- Command Line Interface (CLI) mode
- QR code for Monero donations

## Requirements

- Python 3.13 or higher
- yt-dlp with the `default` extra (includes the `yt-dlp-ejs` YouTube challenge solver)
- Wand
- qrcode
- PySide6
- pytest (for testing)

### External programs

| Program | Needed for | Install (Windows) |
| ------- | ---------- | ----------------- |
| **Node.js** (or deno) | Downloading from YouTube | [nodejs.org](https://nodejs.org) or `winget install OpenJS.NodeJS.LTS` |
| **ffmpeg** | Qualities above 360p on YouTube and every format conversion | `winget install Gyan.FFmpeg` |

Both programs must be in the `PATH`; restart the application after installing them.

Without **Node.js/deno**, YouTube hides most formats and downloads fail with
"Requested format is not available".

Without **ffmpeg**:

- only formats already containing both video and audio can be downloaded
  (on YouTube usually 360p or lower)
- no conversion is possible: the file is saved in its original format and a
  warning is shown; audio formats are saved as M4A

## Installation

```bash
py -3.13 -m pip install -r requirements.txt
```

Or if Python 3.13 is your default:

```bash
pip install -r requirements.txt
```

**Note**: Use `py -3.13` to ensure Python 3.13 is used for all commands.

## Output formats

| Format | How it is produced |
| ------ | ------------------ |
| auto | Original format, no conversion |
| mp3, wav | Only the audio stream is downloaded, then converted |
| m4a | Native M4A audio stream, no re-encoding |
| mp4, webm | Streams compatible with the container are preferred and merged |
| mkv | Streams merged or remuxed without re-encoding |
| avi | Streams merged into MKV, then re-encoded (Xvid + MP3) |

## Usage

### GUI Mode (Default)

```bash
py -3.13 main.py
```

Or explicitly:

```bash
py -3.13 main.py --gui
```

### CLI Mode

```bash
py -3.13 main.py --cli
```

## Testing

```bash
py -3.13 -m pytest tests
```

## Configuration

- Language system in `lang/` folder
- Logging system in `logger.py`
- Menu system in `menu.py`
- GUI system in `ui/` folder
- Download options (quality, conversion, ffmpeg and JavaScript runtime detection) in `download_core.py`

See [docs/STRUCT.md](docs/STRUCT.md) for the project structure.

## Security

For security reports, please contact: <info@tuxxle.org>

See [SECURITY.md](SECURITY.md) for more information.

## License

This project is licensed under the GNU General Public License v3.0. See the [LICENSE](LICENSE) file for details.

## Copyright

© Copyright 2024-2026 Tuxxle - All rights reserved.

## Author

- **Nsfr750** - [GitHub](https://github.com/Nsfr750)
- **Website**: <https://www.tuxxle.org>
- **Email**: <nsfr750@yandex.com>
- **Security Report**: <info@tuxxle.org>

## Sponsor

Support the project:

- **PayPal**: [https://paypal.me/3dmega](https://paypal.me/3dmega)
- **Monero**: 47Jc6MC47WJVFhiQFYwHyBNQP5BEsjUPG6tc8R37FwcTY8K5Y3LvFzveSXoGiaDQSxDrnCUBJ5WBj6Fgmsfix8VPD4w3gXF

## Organization

Tuxxle - <https://www.tuxxle.org>
