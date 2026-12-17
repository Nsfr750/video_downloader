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
- Authentication for premium sites (browser cookies, cookies file, username and password)
- Settings: ffmpeg location, H.264 preference, authentication (saved in `data/settings.json`)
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
If ffmpeg is not in the `PATH`, set its location in the settings.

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

With the **Prefer H.264** setting, auto, mp4 and mkv choose H.264 video, playable
by every player, instead of AV1/VP9 (on YouTube H.264 stops at 1080p).

## Settings

The settings are saved in `data/settings.json` and can be changed from the
**Settings** tab (GUI) or the **Settings** menu, option 8 (CLI):

| Setting | Description |
| ------- | ----------- |
| ffmpeg location | ffmpeg executable or folder; empty to search the `PATH` |
| Prefer H.264 | Most compatible video codec for auto, mp4 and mkv |
| Authentication | None, cookies from browser, cookies file or username and password |

### Authentication for premium sites

| Method | How to use it |
| ------ | ------------- |
| Cookies from browser | Log in to the site with the browser, then close it before downloading. On Windows the cookies of Chrome/Edge often cannot be read: Firefox is recommended |
| Cookies file | Export a `cookies.txt` file (Netscape format) with a browser extension |
| Username and password | Only for sites supporting it; the password is asked once per session and **never saved** |

Cookies give access to your accounts: keep cookie files private and never share them.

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

See [tests/README.md](tests/README.md) for options, fixtures and how to write new tests.

## Troubleshooting

See [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) for the solutions to the most common problems.

## Configuration

- Language system in `lang/` folder
- Logging system in `logger.py`
- Menu system in `menu.py`
- GUI system in `ui/` folder
- Download options (quality, conversion, authentication, ffmpeg and JavaScript runtime detection) in `download_core.py`
- Persistent settings in `settings.py` (`data/settings.json`)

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
