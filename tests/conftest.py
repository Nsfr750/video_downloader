"""Shared fixtures for the Video Downloader tests."""

import os
import sys

import pytest

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import download_core
import history
import settings


@pytest.fixture(autouse=True)
def ffmpeg_installed(monkeypatch):
    """Pretend ffmpeg is installed so the options never depend on the machine."""
    monkeypatch.setattr(download_core, "ffmpeg_available", lambda *args: True)


@pytest.fixture(autouse=True)
def isolated_settings(tmp_path, monkeypatch):
    """Use temporary default settings so tests never touch the real ones."""
    manager = settings.SettingsManager(str(tmp_path / "settings" / "settings.json"))
    monkeypatch.setattr(settings, "_settings_manager", manager)
    return manager


@pytest.fixture(autouse=True)
def isolated_history(tmp_path, monkeypatch):
    """Use a temporary download history so tests never touch the real one."""
    instance = history.DownloadHistory(str(tmp_path / "history" / "history.json"))
    monkeypatch.setattr(history, "_history_instance", instance)
    return instance


@pytest.fixture
def english():
    """Force the English language for the duration of a test."""
    from lang import get_language_manager

    manager = get_language_manager()
    previous = manager.get_language()
    manager.set_language("en")
    yield manager
    manager.set_language(previous)
