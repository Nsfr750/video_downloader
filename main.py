"""Main application entry point for Video Downloader.

This module handles URL input and video download functionality using yt-dlp.
Supports both CLI and GUI modes.
"""

import os
import sys
import argparse
import getpass
from typing import List, Optional
import yt_dlp
from download_core import (
    FORMAT_OPTIONS,
    QUALITY_OPTIONS,
    build_ydl_options,
    conversion_needs_missing_ffmpeg,
    download_url,
    password_required,
)
from history import HistoryEntry
from logger import get_logger
from lang import get_language_manager, _
from settings import get_settings
from version import __version__

COPYRIGHT = "© Copyright 2024-2026 Tuxxle - All rights reserved."


def is_yes(answer: str) -> bool:
    """Tell whether a typed answer means "yes" in English or the current language.

    Args:
        answer: Text typed by the user

    Returns:
        True if the answer starts with "y" or with the first letter of the
        translated "yes", False otherwise (including an empty answer)
    """
    answer = answer.strip().casefold()
    return bool(answer) and answer[0] in {'y', _('yes').casefold()[0]}


class VideoDownloader:
    """Main video downloader class."""

    # Quality options mapping
    QUALITY_OPTIONS = QUALITY_OPTIONS

    # Format options mapping
    FORMAT_OPTIONS = FORMAT_OPTIONS

    def __init__(
        self,
        download_dir: str = "downloads",
        quality: str = "best",
        format: str = "auto",
        playlist: bool = False,
    ):
        """Initialize the video downloader.

        Args:
            download_dir: Directory to save downloaded videos
            quality: Video quality (best, worst, 1080p, 720p, 480p, 360p, audio)
            format: Output format (auto, mp4, webm, mkv, avi, mp3, m4a, wav)
            playlist: Download every video of a playlist URL instead of one video
        """
        self.download_dir = download_dir
        self.quality = quality
        self.format = format
        self.playlist = playlist
        self.last_entries: List[HistoryEntry] = []
        self.logger = get_logger()
        self.lang_manager = get_language_manager()

        # Create download directory if it doesn't exist
        if not os.path.exists(self.download_dir):
            os.makedirs(self.download_dir)
            self.logger.info(f"Created download directory: {self.download_dir}")

    def get_urls_from_user(self) -> List[str]:
        """Get video URLs from user input.

        Returns:
            List of URLs to download
        """
        urls = []
        print(f"\n{_('enter_urls')}")

        while True:
            url = input("> ").strip()
            if not url:
                break
            urls.append(url)

        return urls

    def select_quality(self) -> str:
        """Select video quality from user input.

        Returns:
            Selected quality option
        """
        print(f"\n{'='*50}")
        print(_('quality_title'))
        print(f"{'='*50}")
        print(_('quality_select'))
        print("1. " + _('quality_best'))
        print("2. " + _('quality_worst'))
        print("3. " + _('quality_1080p'))
        print("4. " + _('quality_720p'))
        print("5. " + _('quality_480p'))
        print("6. " + _('quality_360p'))
        print("7. " + _('quality_audio'))
        print(f"{'='*50}")

        quality_map = {
            '1': 'best',
            '2': 'worst',
            '3': '1080p',
            '4': '720p',
            '5': '480p',
            '6': '360p',
            '7': 'audio',
        }

        while True:
            choice = input(_('quality_default')).strip()
            if not choice:
                return 'best'
            if choice in quality_map:
                return quality_map[choice]
            print(_('quality_invalid'))

    def select_format(self) -> str:
        """Select output format from user input.

        Returns:
            Selected format option
        """
        print(f"\n{'='*50}")
        print(_('format_title'))
        print(f"{'='*50}")
        print(_('format_select'))
        print("1. " + _('format_auto'))
        print("2. MP4")
        print("3. WebM")
        print("4. MKV")
        print("5. AVI")
        print("6. MP3 (audio)")
        print("7. M4A (audio)")
        print("8. WAV (audio)")
        print(f"{'='*50}")

        format_map = {
            '1': 'auto',
            '2': 'mp4',
            '3': 'webm',
            '4': 'mkv',
            '5': 'avi',
            '6': 'mp3',
            '7': 'm4a',
            '8': 'wav',
        }

        while True:
            choice = input(_('format_default')).strip()
            if not choice:
                return 'auto'
            if choice in format_map:
                return format_map[choice]
            print(_('format_invalid'))

    def select_playlist(self) -> bool:
        """Ask whether playlist URLs must be downloaded entirely.

        Returns:
            True to download every video of a playlist, False for a single video
        """
        return is_yes(input(_('playlist_question') + _('yes_no_hint')))

    def validate_url(self, url: str) -> bool:
        """Validate a URL.

        Args:
            url: URL to validate

        Returns:
            True if URL is valid, False otherwise
        """
        # Basic URL validation
        if not url.startswith(('http://', 'https://')):
            return False

        # Check for common video platforms
        supported_domains = [
            'youtube.com', 'youtu.be', 'vimeo.com', 'dailymotion.com',
            'twitch.tv', 'facebook.com', 'instagram.com', 'twitter.com',
            'tiktok.com', 'reddit.com', 'soundcloud.com'
        ]

        return any(domain in url.lower() for domain in supported_domains)

    def download_video(self, url: str) -> bool:
        """Download a video (or a playlist) from the given URL.

        The result of every video is recorded in the download history and
        kept in ``last_entries``.

        Args:
            url: URL of the video or playlist to download

        Returns:
            True if at least one video was downloaded, False otherwise
        """
        self.logger.info(_('downloading').format(url=url))

        # Configure yt-dlp options
        ydl_opts = build_ydl_options(
            self.download_dir,
            self.quality,
            self.format,
            self.playlist,
            self._progress_hook,
        )
        self.last_entries = download_url(
            yt_dlp.YoutubeDL, url, ydl_opts, self.quality, self.format
        )

        for entry in self.last_entries:
            if not entry.completed:
                self.logger.error(
                    _('download_failed').format(url=entry.url, error=entry.error)
                )

        if any(entry.completed for entry in self.last_entries):
            self.logger.info(_('download_complete').format(url=url))
            return True
        return False

    def _progress_hook(self, d: dict) -> None:
        """Progress hook for download progress.

        Args:
            d: Dictionary containing download progress information
        """
        if d['status'] == 'downloading':
            try:
                percent = d.get('_percent_str', '0%').replace('%', '')
                print(f"\r{_('download_progress').format(percent=float(percent))}", end='', flush=True)
            except (ValueError, AttributeError):
                pass
        elif d['status'] == 'finished':
            print()  # New line after progress

    def download_videos(self, urls: List[str]) -> None:
        """Download multiple videos.

        Args:
            urls: List of URLs to download
        """
        if not urls:
            print(_('no_urls'))
            return

        if password_required():
            settings = get_settings()
            settings.password = getpass.getpass(
                _('auth_password_prompt').format(username=settings.username)
            )

        if conversion_needs_missing_ffmpeg(self.format):
            print(_('ffmpeg_missing_conversion').format(format=self.format.upper()))

        print(f"\nDownloading {len(urls)} videos...\n")

        successful = 0
        failed = 0

        for i, url in enumerate(urls, 1):
            print(f"\n[{i}/{len(urls)}] ", end='')

            if not self.validate_url(url):
                print(_('invalid_url').format(url=url))
                self.logger.warning(_('invalid_url').format(url=url))
                failed += 1
                continue

            self.download_video(url)
            completed = sum(entry.completed for entry in self.last_entries)
            successful += completed
            failed += len(self.last_entries) - completed

        print(f"\n\n{'='*50}")
        print(f"Download Summary:")
        print(f"  Successful: {successful}")
        print(f"  Failed: {failed}")
        print(f"  Total: {successful + failed}")
        print(f"{'='*50}\n")


def main() -> None:
    """Main entry point for the application."""
    parser = argparse.ArgumentParser(description=_('app_title'))
    parser.add_argument(
        '--cli',
        action='store_true',
        help='Run in CLI mode (default is GUI mode)'
    )
    parser.add_argument(
        '--gui',
        action='store_true',
        help='Run in GUI mode (default)'
    )
    args = parser.parse_args()

    # Determine mode: --gui for GUI, --cli for CLI, default to GUI
    if args.gui:
        use_gui = True
    elif args.cli:
        use_gui = False
    else:
        use_gui = True  # Default to GUI mode

    if use_gui:
        try:
            from ui.main_window import run_gui
            run_gui()
        except ImportError:
            print("PySide6 not installed. Falling back to CLI mode.")
            print("Install PySide6 with: pip install PySide6")
            _run_cli()
    else:
        _run_cli()


def _run_cli() -> None:
    """Run the application in CLI mode."""
    print(f"\n{_('app_title')}")
    print(f"Version: {__version__}")
    print(f"{COPYRIGHT}\n")

    # Show main menu
    from menu import show_main_menu
    show_main_menu()


def _wait_for_enter() -> None:
    """Keep the console open until Enter is pressed, if a console is attached."""
    if sys.stdin is not None and sys.stdin.isatty():
        input(_('press_enter_continue'))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n{_('error')}: {e}")
        import traceback
        traceback.print_exc()
        get_logger().error(traceback.format_exc())
        _wait_for_enter()
        sys.exit(1)
