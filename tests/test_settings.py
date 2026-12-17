"""Tests for the settings: storage, ffmpeg location, H.264 and authentication."""

import json
import os
import sys
from unittest.mock import patch

import pytest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import download_core
from download_core import (
    auth_options,
    build_ydl_options,
    conversion_options,
    ffmpeg_available,
    password_required,
)
from settings import (
    AUTH_BROWSER,
    AUTH_COOKIES_FILE,
    AUTH_METHODS,
    AUTH_NONE,
    AUTH_PASSWORD,
    DEFAULT_BROWSER,
    Settings,
    SettingsManager,
    get_settings,
    save_settings,
)


@pytest.fixture
def real_ffmpeg_check(monkeypatch):
    """Restore the real ffmpeg_available, mocked by the conftest."""
    monkeypatch.setattr(download_core, "ffmpeg_available", ffmpeg_available)


class TestSettingsStorage:
    """Test cases for loading and saving the settings."""

    def test_defaults_without_file(self, tmp_path):
        """Test that a missing file gives the default settings."""
        manager = SettingsManager(str(tmp_path / "settings.json"))

        assert manager.settings == Settings()
        assert manager.settings.auth_method == AUTH_NONE

    def test_save_and_reload(self, tmp_path):
        """Test that saved settings are read back."""
        path = str(tmp_path / "data" / "settings.json")
        manager = SettingsManager(path)
        manager.settings.ffmpeg_location = "C:/ffmpeg/bin"
        manager.settings.prefer_h264 = True
        manager.settings.auth_method = AUTH_COOKIES_FILE
        manager.settings.cookies_file = "cookies.txt"
        manager.save()

        reloaded = SettingsManager(path).settings
        assert reloaded.ffmpeg_location == "C:/ffmpeg/bin"
        assert reloaded.prefer_h264 is True
        assert reloaded.auth_method == AUTH_COOKIES_FILE
        assert reloaded.cookies_file == "cookies.txt"

    def test_password_is_never_saved(self, tmp_path):
        """Test that the password stays in memory only."""
        path = tmp_path / "settings.json"
        manager = SettingsManager(str(path))
        manager.settings.username = "user"
        manager.settings.password = "secret"
        manager.save()

        content = path.read_text(encoding="utf-8")
        assert "secret" not in content
        assert "password" not in json.loads(content)
        assert SettingsManager(str(path)).settings.password == ""

    def test_password_in_file_is_ignored(self, tmp_path):
        """Test that a password written in the file by hand is not loaded."""
        path = tmp_path / "settings.json"
        path.write_text(json.dumps({"password": "secret"}), encoding="utf-8")

        assert SettingsManager(str(path)).settings.password == ""

    def test_password_not_in_repr(self):
        """Test that the password does not leak into logs through repr."""
        assert "secret" not in repr(Settings(password="secret"))

    @pytest.mark.parametrize(
        "data",
        [
            {"auth_method": "magic"},
            {"cookies_browser": "netscape"},
            {"prefer_h264": "yes"},
            {"ffmpeg_location": 42},
            {"unknown": 1},
        ],
    )
    def test_invalid_values_use_defaults(self, tmp_path, data):
        """Test that invalid or unknown values fall back to the defaults."""
        path = tmp_path / "settings.json"
        path.write_text(json.dumps(data), encoding="utf-8")

        assert SettingsManager(str(path)).settings == Settings()

    @pytest.mark.parametrize("content", ["not json", "[1, 2]"])
    def test_unreadable_file_uses_defaults(self, tmp_path, content):
        """Test that an unreadable file gives the default settings."""
        path = tmp_path / "settings.json"
        path.write_text(content, encoding="utf-8")

        assert SettingsManager(str(path)).settings == Settings()

    def test_save_settings_writes_global_settings(self, isolated_settings):
        """Test that save_settings stores the global settings."""
        get_settings().prefer_h264 = True
        save_settings()

        assert SettingsManager(isolated_settings.path).settings.prefer_h264 is True


class TestFfmpegLocation:
    """Test cases for finding ffmpeg in a configured location."""

    def test_executable_file(self, tmp_path):
        """Test that an existing executable file is accepted."""
        exe = tmp_path / "ffmpeg.exe"
        exe.write_bytes(b"")

        assert ffmpeg_available(str(exe)) is True

    def test_missing_file(self, tmp_path):
        """Test that a missing file is rejected."""
        assert ffmpeg_available(str(tmp_path / "missing.exe")) is False

    def test_folder_without_ffmpeg(self, tmp_path):
        """Test that a folder without ffmpeg is rejected."""
        assert ffmpeg_available(str(tmp_path)) is False

    def test_empty_location_searches_path(self):
        """Test that an empty location searches the PATH."""
        with patch("download_core.shutil.which", return_value="ffmpeg") as which:
            assert ffmpeg_available("") is True
        which.assert_called_once_with("ffmpeg")

    def test_default_uses_settings(self, tmp_path):
        """Test that the location of the settings is used by default."""
        exe = tmp_path / "ffmpeg.exe"
        exe.write_bytes(b"")
        get_settings().ffmpeg_location = str(exe)

        assert ffmpeg_available() is True

    def test_location_passed_to_ytdlp(self, tmp_path, real_ffmpeg_check):
        """Test that the configured location reaches yt-dlp and enables merging."""
        exe = tmp_path / "ffmpeg.exe"
        exe.write_bytes(b"")
        get_settings().ffmpeg_location = str(exe)

        options = build_ydl_options("downloads")

        assert options["ffmpeg_location"] == str(exe)
        assert "+" in options["format"]

    def test_no_location_option_by_default(self):
        """Test that yt-dlp searches ffmpeg itself when no location is set."""
        assert "ffmpeg_location" not in build_ydl_options("downloads")


class TestPreferH264:
    """Test cases for the H.264 preference."""

    @pytest.mark.parametrize("output_format", ["auto", "mp4", "mkv"])
    def test_h264_sorted_first(self, output_format):
        """Test that H.264 comes before resolution for compatible formats."""
        options = conversion_options(output_format, True, prefer_h264=True)

        assert options["format_sort"][:3] == ["vcodec:h264", "res", "fps"]

    def test_mp4_keeps_container_preference(self):
        """Test that mp4 still prefers mp4/m4a streams."""
        options = conversion_options("mp4", True, prefer_h264=True)

        assert options["format_sort"][-1] == "ext:mp4:m4a"

    @pytest.mark.parametrize("output_format", ["webm", "avi", "mp3", "m4a", "wav"])
    def test_not_applied_to_other_formats(self, output_format):
        """Test that webm, avi and audio formats ignore the preference."""
        with_h264 = conversion_options(output_format, True, prefer_h264=True)

        assert with_h264 == conversion_options(output_format, True)

    def test_disabled_by_default(self):
        """Test that auto adds no sorting without the preference."""
        assert conversion_options("auto", True) == {}

    def test_setting_reaches_ytdlp(self):
        """Test that the setting is used by build_ydl_options."""
        get_settings().prefer_h264 = True

        assert build_ydl_options("downloads")["format_sort"][0] == "vcodec:h264"


class TestAuthentication:
    """Test cases for the authentication options."""

    def test_none(self):
        """Test that no authentication adds no option."""
        assert auth_options(Settings()) == {}

    def test_browser(self):
        """Test the cookies read from a browser."""
        settings = Settings(auth_method=AUTH_BROWSER, cookies_browser="edge")

        assert auth_options(settings) == {
            "cookiesfrombrowser": ("edge", None, None, None)
        }

    def test_cookies_file(self):
        """Test the cookies read from a file."""
        settings = Settings(auth_method=AUTH_COOKIES_FILE, cookies_file="c.txt")

        assert auth_options(settings) == {"cookiefile": "c.txt"}

    def test_cookies_file_missing_path(self):
        """Test that the cookies file method without a path adds nothing."""
        assert auth_options(Settings(auth_method=AUTH_COOKIES_FILE)) == {}

    def test_password(self):
        """Test the username and password login."""
        settings = Settings(auth_method=AUTH_PASSWORD, username="u", password="p")

        assert auth_options(settings) == {"username": "u", "password": "p"}

    def test_password_without_username(self):
        """Test that the password method without a username adds nothing."""
        assert auth_options(Settings(auth_method=AUTH_PASSWORD, password="p")) == {}

    def test_password_required(self):
        """Test when the password must be asked."""
        assert password_required(Settings()) is False
        assert password_required(Settings(auth_method=AUTH_PASSWORD)) is False
        assert (
            password_required(Settings(auth_method=AUTH_PASSWORD, username="u")) is True
        )
        assert (
            password_required(
                Settings(auth_method=AUTH_PASSWORD, username="u", password="p")
            )
            is False
        )

    def test_auth_reaches_ytdlp(self):
        """Test that the authentication of the settings is used."""
        settings = get_settings()
        settings.auth_method = AUTH_BROWSER

        options = build_ydl_options("downloads")

        assert options["cookiesfrombrowser"][0] == DEFAULT_BROWSER

    @pytest.mark.parametrize("method", AUTH_METHODS)
    def test_options_accepted_by_ytdlp(self, tmp_path, method):
        """Test that yt-dlp accepts the options of every method."""
        import yt_dlp

        cookies = tmp_path / "cookies.txt"
        cookies.write_text("# Netscape HTTP Cookie File\n", encoding="utf-8")
        settings = Settings(
            auth_method=method,
            cookies_file=str(cookies),
            username="u",
            password="p",
        )
        options = build_ydl_options(str(tmp_path), quiet=True, settings=settings)
        options.pop("cookiesfrombrowser", None)  # would read the real browser
        with yt_dlp.YoutubeDL(options):
            pass


class TestCliSettingsMenu:
    """Test cases for the CLI settings menu."""

    def _run(self, answers):
        """Run the settings menu with the given answers."""
        from menu import Menu

        with patch("builtins.input", side_effect=answers):
            Menu().settings_menu()

    def test_toggle_h264(self, english, isolated_settings):
        """Test that option 2 toggles and saves the H.264 preference."""
        self._run(["2", "4"])

        assert get_settings().prefer_h264 is True
        assert SettingsManager(isolated_settings.path).settings.prefer_h264 is True

    def test_set_ffmpeg_location(self, english, tmp_path, real_ffmpeg_check):
        """Test that an existing ffmpeg location is stored."""
        exe = tmp_path / "ffmpeg.exe"
        exe.write_bytes(b"")

        self._run(["1", f'"{exe}"', "4"])

        assert get_settings().ffmpeg_location == str(exe)

    def test_reject_missing_ffmpeg(self, english, tmp_path, capsys, real_ffmpeg_check):
        """Test that a missing ffmpeg location is rejected."""
        missing = str(tmp_path / "missing.exe")

        self._run(["1", missing, "4"])

        assert get_settings().ffmpeg_location == ""
        assert "not found" in capsys.readouterr().out

    def test_clear_ffmpeg_location(self, english):
        """Test that an empty answer goes back to the PATH."""
        get_settings().ffmpeg_location = "C:/old"

        self._run(["1", "", "4"])

        assert get_settings().ffmpeg_location == ""

    def test_auth_browser(self, english):
        """Test choosing the cookies of a browser."""
        self._run(["3", "2", "3", "4"])

        settings = get_settings()
        assert settings.auth_method == AUTH_BROWSER
        assert settings.cookies_browser == "edge"

    def test_auth_cookies_file(self, english, tmp_path):
        """Test choosing a cookies file."""
        cookies = tmp_path / "cookies.txt"
        cookies.write_text("", encoding="utf-8")

        self._run(["3", "3", str(cookies), "4"])

        assert get_settings().auth_method == AUTH_COOKIES_FILE
        assert get_settings().cookies_file == str(cookies)

    def test_auth_cookies_file_missing(self, english, tmp_path):
        """Test that a missing cookies file keeps the previous method."""
        self._run(["3", "3", str(tmp_path / "missing.txt"), "4"])

        assert get_settings().auth_method == AUTH_NONE

    def test_auth_password_saves_username_only(self, english, isolated_settings):
        """Test that the password method stores only the username."""
        self._run(["3", "4", "user", "4"])

        stored = SettingsManager(isolated_settings.path).settings
        assert stored.auth_method == AUTH_PASSWORD
        assert stored.username == "user"
        assert stored.password == ""

    def test_main_menu_opens_settings(self, english, capsys):
        """Test that option 8 of the main menu opens the settings."""
        from menu import Menu

        with patch("builtins.input", side_effect=["8", "4", "9"]):
            Menu().show_main_menu()

        assert "ffmpeg location" in capsys.readouterr().out


class TestCliPasswordPrompt:
    """Test cases for the password asked before a CLI download."""

    def test_password_asked_once(self, tmp_path):
        """Test that the password is asked and kept for the session."""
        from main import VideoDownloader

        settings = get_settings()
        settings.auth_method = AUTH_PASSWORD
        settings.username = "user"
        downloader = VideoDownloader(download_dir=str(tmp_path))

        with (
            patch("main.getpass.getpass", return_value="secret") as ask,
            patch.object(downloader, "download_video"),
        ):
            downloader.download_videos(["https://youtube.com/watch?v=a"])
            downloader.download_videos(["https://youtube.com/watch?v=b"])

        ask.assert_called_once()
        assert settings.password == "secret"

    def test_no_password_asked_without_login(self, tmp_path):
        """Test that no password is asked without the password method."""
        from main import VideoDownloader

        downloader = VideoDownloader(download_dir=str(tmp_path))
        with (
            patch("main.getpass.getpass") as ask,
            patch.object(downloader, "download_video"),
        ):
            downloader.download_videos(["https://youtube.com/watch?v=a"])

        ask.assert_not_called()


class TestSettingsPanel:
    """Test cases for the GUI settings panel."""

    @pytest.fixture
    def panel(self, english):
        """Create a settings panel in English."""
        pytest.importorskip("PySide6")
        from PySide6.QtWidgets import QApplication

        from ui.settings_panel import SettingsPanel

        QApplication.instance() or QApplication([])
        panel = SettingsPanel()
        yield panel
        panel.deleteLater()

    def test_initial_values(self, english):
        """Test that the panel shows the stored settings."""
        from PySide6.QtWidgets import QApplication

        from ui.settings_panel import SettingsPanel

        QApplication.instance() or QApplication([])
        settings = get_settings()
        settings.prefer_h264 = True
        settings.auth_method = AUTH_COOKIES_FILE
        settings.cookies_file = "c.txt"

        panel = SettingsPanel()

        assert panel.h264_checkbox.isChecked()
        assert panel.auth_method_combo.currentData() == AUTH_COOKIES_FILE
        assert panel.cookies_edit.text() == "c.txt"

    def test_h264_toggle_saves(self, panel, isolated_settings):
        """Test that the H.264 checkbox is saved immediately."""
        panel.h264_checkbox.setChecked(True)

        assert SettingsManager(isolated_settings.path).settings.prefer_h264 is True

    def test_method_shows_its_rows(self, panel):
        """Test that only the rows of the selected method are visible."""
        form = panel._form
        panel.auth_method_combo.setCurrentIndex(
            panel.auth_method_combo.findData(AUTH_PASSWORD)
        )
        assert form.isRowVisible(panel.username_edit)
        assert form.isRowVisible(panel.password_edit)
        assert not form.isRowVisible(panel.browser_combo)
        assert not form.isRowVisible(panel.cookies_widget)

        panel.auth_method_combo.setCurrentIndex(
            panel.auth_method_combo.findData(AUTH_BROWSER)
        )
        assert form.isRowVisible(panel.browser_combo)
        assert not form.isRowVisible(panel.username_edit)
        assert get_settings().auth_method == AUTH_BROWSER

    def test_password_kept_in_memory_only(self, panel, isolated_settings):
        """Test that the typed password is not saved."""
        panel.username_edit.setText("user")
        panel.username_edit.editingFinished.emit()
        panel.password_edit.setText("secret")

        assert get_settings().password == "secret"
        assert "secret" not in open(isolated_settings.path, encoding="utf-8").read()

    def test_ffmpeg_location_and_status(self, panel, tmp_path):
        """Test that a valid ffmpeg location is saved and shown as found."""
        exe = tmp_path / "ffmpeg.exe"
        exe.write_bytes(b"")

        panel.ffmpeg_edit.setText(str(exe))
        panel.ffmpeg_edit.editingFinished.emit()

        assert get_settings().ffmpeg_location == str(exe)
        assert panel.ffmpeg_status.text() == "ffmpeg: found"

        panel.ffmpeg_clear_button.click()
        assert get_settings().ffmpeg_location == ""

    def test_retranslate(self, panel):
        """Test that the texts follow the language."""
        from lang import get_language_manager

        get_language_manager().set_language("it")
        panel.retranslate()

        assert panel.auth_group.title() == "Autenticazione (siti premium)"
        assert panel.auth_method_combo.itemText(0) == "Nessuna"
