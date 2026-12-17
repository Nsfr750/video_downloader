"""Persistent settings for Video Downloader application.

This module stores the download settings (ffmpeg location, H.264 preference
and authentication for premium sites) in ``data/settings.json``.

The password is never written to disk: it is kept in memory for the current
session only.
"""

import json
import os
import threading
from dataclasses import asdict, dataclass, field, fields
from typing import Any, Dict, Optional

from logger import get_logger

SETTINGS_DIR = "data"
SETTINGS_FILE = "settings.json"

# Authentication methods for premium sites
AUTH_NONE = "none"
AUTH_BROWSER = "browser"
AUTH_COOKIES_FILE = "cookies_file"
AUTH_PASSWORD = "password"
AUTH_METHODS = (AUTH_NONE, AUTH_BROWSER, AUTH_COOKIES_FILE, AUTH_PASSWORD)

# Translation keys of the authentication methods
AUTH_METHOD_KEYS = {
    AUTH_NONE: "auth_none",
    AUTH_BROWSER: "auth_browser",
    AUTH_COOKIES_FILE: "auth_cookies_file",
    AUTH_PASSWORD: "auth_password",
}

# Browsers yt-dlp can read the cookies from. Firefox comes first because the
# cookies of Chromium based browsers often cannot be decrypted on Windows.
COOKIE_BROWSERS = (
    "firefox",
    "chrome",
    "edge",
    "brave",
    "opera",
    "vivaldi",
    "chromium",
    "whale",
    "safari",
)
DEFAULT_BROWSER = COOKIE_BROWSERS[0]

# Fields never written to the settings file
NOT_SAVED = frozenset({"password"})


@dataclass
class Settings:
    """Download settings of the application."""

    ffmpeg_location: str = ""
    prefer_h264: bool = False
    auth_method: str = AUTH_NONE
    cookies_browser: str = DEFAULT_BROWSER
    cookies_file: str = ""
    username: str = ""
    password: str = field(default="", repr=False)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Settings":
        """Create settings from a dictionary, ignoring unknown or invalid values.

        Args:
            data: Dictionary read from the settings file

        Returns:
            Settings, with defaults for missing or invalid values
        """
        defaults = cls()
        values: Dict[str, Any] = {}
        for item in fields(cls):
            if item.name in NOT_SAVED or item.name not in data:
                continue
            value = data[item.name]
            if isinstance(value, type(getattr(defaults, item.name))):
                values[item.name] = value

        settings = cls(**values)
        if settings.auth_method not in AUTH_METHODS:
            settings.auth_method = AUTH_NONE
        if settings.cookies_browser not in COOKIE_BROWSERS:
            settings.cookies_browser = DEFAULT_BROWSER
        return settings

    def to_dict(self) -> Dict[str, Any]:
        """Convert the settings to a dictionary that can be saved.

        Returns:
            Dictionary without the fields that must never be saved
        """
        return {k: v for k, v in asdict(self).items() if k not in NOT_SAVED}


class SettingsManager:
    """Load and save the settings in a JSON file."""

    def __init__(self, path: Optional[str] = None):
        """Initialize the settings manager and load the settings.

        Args:
            path: Path of the settings file (default: data/settings.json)
        """
        self.path = path or os.path.join(SETTINGS_DIR, SETTINGS_FILE)
        self.logger = get_logger()
        self._lock = threading.Lock()
        self.settings = self._load()

    def _load(self) -> Settings:
        """Read the settings file.

        Returns:
            Stored settings, or the defaults if the file is missing or unreadable
        """
        if not os.path.exists(self.path):
            return Settings()
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                data = json.load(f)
            if not isinstance(data, dict):
                raise ValueError("settings file does not contain an object")
        except (OSError, ValueError) as e:
            self.logger.warning(f"Could not read settings: {e}")
            return Settings()
        return Settings.from_dict(data)

    def save(self) -> None:
        """Write the current settings to the settings file (password excluded)."""
        with self._lock:
            directory = os.path.dirname(self.path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            temp_path = self.path + ".tmp"
            with open(temp_path, "w", encoding="utf-8") as f:
                json.dump(self.settings.to_dict(), f, ensure_ascii=False, indent=2)
            os.replace(temp_path, self.path)


# Global settings manager instance
_settings_manager: Optional[SettingsManager] = None


def get_settings_manager() -> SettingsManager:
    """Get the global settings manager instance.

    Returns:
        Global settings manager instance
    """
    global _settings_manager
    if _settings_manager is None:
        _settings_manager = SettingsManager()
    return _settings_manager


def get_settings() -> Settings:
    """Get the current settings.

    Returns:
        Settings of the global settings manager
    """
    return get_settings_manager().settings


def save_settings() -> None:
    """Save the current settings, logging instead of failing on write errors."""
    manager = get_settings_manager()
    try:
        manager.save()
    except OSError as e:
        manager.logger.error(f"Could not save settings: {e}")
