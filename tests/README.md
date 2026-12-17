# Tests

Automated tests of Video Downloader, written with [pytest](https://pytest.org).

## Requirements

Install the project dependencies (pytest included):

```bash
py -3.13 -m pip install -r requirements.txt
```

The tests need neither ffmpeg, Node.js nor an internet connection: yt-dlp,
the network and ffmpeg are mocked.

## Running the tests

From the project root:

```bash
py -3.13 -m pytest tests
```

Useful options:

| Command | Purpose |
| ------- | ------- |
| `py -3.13 -m pytest tests -q` | Short output |
| `py -3.13 -m pytest tests/test_settings.py` | A single file |
| `py -3.13 -m pytest tests -k auth` | Only the tests whose name contains `auth` |
| `py -3.13 -m pytest tests -x` | Stop at the first failure |

### GUI tests without a display

The GUI tests create PySide6 widgets. On machines without a display (CI,
SSH) use the Qt offscreen platform:

```bash
QT_QPA_PLATFORM=offscreen py -3.13 -m pytest tests
```

On Windows PowerShell:

```powershell
$env:QT_QPA_PLATFORM = "offscreen"; py -3.13 -m pytest tests
```

## Test files

| File | What it tests |
| ---- | ------------- |
| `conftest.py` | Shared fixtures (see below) |
| `test_download_core.py` | yt-dlp options, format conversion, playlists, history recording |
| `test_help.py` | Help, usage guide and troubleshooting in the CLI and the GUI |
| `test_history.py` | Download history storage and history menu |
| `test_language.py` | Language manager and translations |
| `test_logger.py` | Logging system |
| `test_main.py` | `VideoDownloader` class and entry point |
| `test_main_window.py` | GUI: quality/format widgets, download thread, history tab, sponsor dialog, password prompt |
| `test_menu.py` | CLI main menu |
| `test_quality_format.py` | Quality and format selection, translations of the related texts |
| `test_settings.py` | Settings storage, ffmpeg location, H.264 preference, authentication, CLI settings menu, GUI settings panel |
| `test_sponsor.py` | Sponsor information and Monero QR code |
| `test_update.py` | Update check and version comparison |

## Shared fixtures (`conftest.py`)

These fixtures are applied to **every** test automatically, so that the tests
never depend on the machine nor change the real data:

| Fixture | Effect |
| ------- | ------ |
| `ffmpeg_installed` | `download_core.ffmpeg_available` always returns `True` |
| `isolated_history` | Temporary download history instead of `data/download_history.json` |
| `isolated_settings` | Temporary default settings instead of `data/settings.json` |

Fixture to request explicitly:

| Fixture | Effect |
| ------- | ------ |
| `english` | Forces the English language during the test and restores the previous one |

To test the behavior without ffmpeg, patch the function in the test:

```python
def test_without_ffmpeg(monkeypatch):
    monkeypatch.setattr(download_core, "ffmpeg_available", lambda *args: False)
```

## Writing new tests

- Put the tests in `tests/test_<module>.py`
- Add a docstring to every test class and function
- Never use the network, the real browser cookies or the real `data/` folder:
  mock yt-dlp (`MagicMock`) and use `tmp_path` for files
- Every new translation key must exist in all the languages
  (`test_all_languages_have_the_same_keys`)
- Format the code with black

© Copyright 2024-2026 Tuxxle - All rights reserved.
