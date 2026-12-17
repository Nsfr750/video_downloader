"""Download core for Video Downloader application.

This module contains the yt-dlp logic shared by the CLI and the GUI:
quality/format options, authentication, playlist handling and download
history recording.
"""

import os
import shutil
from typing import Any, Callable, Dict, List, Optional

from history import STATUS_FAILED, HistoryEntry, get_history
from logger import get_logger
from settings import (
    AUTH_BROWSER,
    AUTH_COOKIES_FILE,
    AUTH_PASSWORD,
    Settings,
    get_settings,
)

# Quality options mapping, used when ffmpeg can merge separate video and audio
# streams (YouTube serves its higher qualities only as separate streams)
QUALITY_OPTIONS = {
    "best": "bestvideo*+bestaudio/best",
    "worst": "worst",
    "1080p": "bestvideo[height<=1080]+bestaudio/best[height<=1080]",
    "720p": "bestvideo[height<=720]+bestaudio/best[height<=720]",
    "480p": "bestvideo[height<=480]+bestaudio/best[height<=480]",
    "360p": "bestvideo[height<=360]+bestaudio/best[height<=360]",
    "audio": "bestaudio/best",
}

# Quality options without ffmpeg: only formats that already contain both video
# and audio can be used, falling back to the best one when no format matches
QUALITY_OPTIONS_NO_FFMPEG = {
    "best": "best",
    "worst": "worst",
    "1080p": "best[height<=1080]/best",
    "720p": "best[height<=720]/best",
    "480p": "best[height<=480]/best",
    "360p": "best[height<=360]/best",
    "audio": "bestaudio/best",
}

# JavaScript runtimes yt-dlp may use to solve the YouTube challenges; without
# one YouTube hides most formats ("Requested format is not available").
# yt-dlp enables only deno by default, Node.js is far more common on Windows.
JS_RUNTIMES: Dict[str, Dict[str, Any]] = {"deno": {}, "node": {}}

# Format options mapping
FORMAT_OPTIONS = {
    "auto": None,  # Keep original format
    "mp4": "mp4",
    "webm": "webm",
    "mkv": "mkv",
    "avi": "avi",
    "mp3": "mp3",  # Audio only
    "m4a": "m4a",  # Audio only
    "wav": "wav",  # Audio only
}

# Output formats obtained by extracting the audio track
AUDIO_FORMATS = ("mp3", "m4a", "wav")

# Output formats keeping the video
VIDEO_FORMATS = ("mp4", "webm", "mkv", "avi")

# Audio selector preferring m4a, playable everywhere and needing no conversion
AUDIO_M4A_SELECTOR = "bestaudio[ext=m4a]/bestaudio/best"

# Container preferred when choosing the streams of a video format, so that they
# can be merged without re-encoding (resolution and fps still come first)
PREFERRED_EXT_SORT = {"mp4": "ext:mp4:m4a", "webm": "ext:webm:webm"}

# Sort field choosing H.264 (the most compatible codec) over AV1/VP9
H264_SORT = "vcodec:h264"

# Output formats the H.264 preference applies to (WebM cannot hold H.264, AVI
# is re-encoded anyway)
H264_FORMATS = ("auto", "mp4", "mkv")

# Output file name of a single video
VIDEO_TEMPLATE = "%(title)s.%(ext)s"

# Output file name with playlists enabled: videos of a playlist go into a
# folder named after it and are numbered; a single video is saved as usual
PLAYLIST_TEMPLATE = os.path.join(
    "%(playlist_title|)s", "%(playlist_index&{:03d} - |)s%(title)s.%(ext)s"
)


def ffmpeg_available(location: Optional[str] = None) -> bool:
    """Tell whether ffmpeg can be found.

    Args:
        location: ffmpeg executable or the folder containing it; the PATH is
            searched when empty. None uses the location of the settings.

    Returns:
        True if the ffmpeg executable is available, False otherwise
    """
    if location is None:
        location = get_settings().ffmpeg_location
    if not location:
        return shutil.which("ffmpeg") is not None
    if os.path.isdir(location):
        return shutil.which("ffmpeg", path=location) is not None
    return os.path.isfile(location)


def format_selector(
    quality: str, has_ffmpeg: Optional[bool] = None, output_format: str = "auto"
) -> str:
    """Get the yt-dlp format selector of a quality.

    An audio output format always selects an audio stream, whatever the
    quality, since the video would be thrown away by the conversion.

    Args:
        quality: Video quality (best, worst, 1080p, 720p, 480p, 360p, audio)
        has_ffmpeg: Whether ffmpeg is available; detected when None
        output_format: Output format (auto, mp4, webm, mkv, avi, mp3, m4a, wav)

    Returns:
        yt-dlp format selector string
    """
    if has_ffmpeg is None:
        has_ffmpeg = ffmpeg_available()
    if output_format in AUDIO_FORMATS:
        if output_format == "m4a" or not has_ffmpeg:
            return AUDIO_M4A_SELECTOR
        return QUALITY_OPTIONS["audio"]
    options = QUALITY_OPTIONS if has_ffmpeg else QUALITY_OPTIONS_NO_FFMPEG
    return options.get(quality, options["best"])


def conversion_options(
    output_format: str, has_ffmpeg: bool, prefer_h264: bool = False
) -> Dict[str, Any]:
    """Build the yt-dlp options converting a download to an output format.

    Audio formats extract the audio track; video formats merge the streams
    into the wanted container and convert files downloaded in another one.
    AVI cannot hold the YouTube codecs, so the streams are merged into MKV
    and then re-encoded to AVI.

    With ``prefer_h264`` H.264 video is chosen before resolution, for
    compatibility with older players (on YouTube H.264 stops at 1080p).

    Args:
        output_format: Output format (auto, mp4, webm, mkv, avi, mp3, m4a, wav)
        has_ffmpeg: Whether ffmpeg is available (every conversion needs it)
        prefer_h264: Prefer H.264 video for auto, mp4 and mkv

    Returns:
        Options to add to the yt-dlp options, empty when nothing to convert
    """
    h264_sort = [H264_SORT] if prefer_h264 and output_format in H264_FORMATS else []

    if output_format in AUDIO_FORMATS:
        if not has_ffmpeg:
            return {}
        return {
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": output_format,
                    "preferredquality": "0",
                }
            ]
        }

    if output_format not in VIDEO_FORMATS:
        return {"format_sort": [*h264_sort, "res", "fps"]} if h264_sort else {}

    options: Dict[str, Any] = {
        "merge_output_format": "mkv" if output_format == "avi" else output_format
    }
    ext_sort = [PREFERRED_EXT_SORT[output_format]] if output_format in PREFERRED_EXT_SORT else []
    if h264_sort or ext_sort:
        options["format_sort"] = [*h264_sort, "res", "fps", *ext_sort]
    if has_ffmpeg:
        # MKV holds any codec: a remux (stream copy) is enough
        key = "FFmpegVideoRemuxer" if output_format == "mkv" else "FFmpegVideoConvertor"
        options["postprocessors"] = [{"key": key, "preferedformat": output_format}]
    return options


def conversion_needs_missing_ffmpeg(output_format: str) -> bool:
    """Tell whether an output format cannot be produced because ffmpeg is missing.

    Args:
        output_format: Output format (auto, mp4, webm, mkv, avi, mp3, m4a, wav)

    Returns:
        True if a conversion is requested and ffmpeg is not installed
    """
    return output_format in FORMAT_OPTIONS and output_format != "auto" and not (
        ffmpeg_available()
    )


def auth_options(settings: Settings) -> Dict[str, Any]:
    """Build the yt-dlp options logging in to premium sites.

    Args:
        settings: Settings with the authentication method and credentials

    Returns:
        Options to add to the yt-dlp options, empty when no authentication
        is configured (or its data is incomplete)
    """
    if settings.auth_method == AUTH_BROWSER:
        # (browser, profile, keyring, container)
        return {"cookiesfrombrowser": (settings.cookies_browser, None, None, None)}
    if settings.auth_method == AUTH_COOKIES_FILE and settings.cookies_file:
        return {"cookiefile": settings.cookies_file}
    if settings.auth_method == AUTH_PASSWORD and settings.username:
        return {"username": settings.username, "password": settings.password}
    return {}


def password_required(settings: Optional[Settings] = None) -> bool:
    """Tell whether the password must be asked before downloading.

    Args:
        settings: Settings to check (default: current settings)

    Returns:
        True if the password login is configured but no password is known
    """
    settings = settings or get_settings()
    return (
        settings.auth_method == AUTH_PASSWORD
        and bool(settings.username)
        and not settings.password
    )


def build_ydl_options(
    download_dir: str,
    quality: str = "best",
    output_format: str = "auto",
    playlist: bool = False,
    progress_hook: Optional[Callable[[dict], None]] = None,
    quiet: bool = False,
    settings: Optional[Settings] = None,
) -> Dict[str, Any]:
    """Build the yt-dlp options for a download.

    Args:
        download_dir: Directory to save downloaded videos
        quality: Video quality (best, worst, 1080p, 720p, 480p, 360p, audio)
        output_format: Output format (auto, mp4, webm, mkv, avi, mp3, m4a, wav)
        playlist: Download every video of a playlist URL instead of one video
        progress_hook: Function called by yt-dlp with the download progress
        quiet: Hide yt-dlp console output and warnings
        settings: ffmpeg location, H.264 preference and authentication
            (default: current settings)

    Returns:
        Options dictionary for yt_dlp.YoutubeDL
    """
    settings = settings or get_settings()
    template = PLAYLIST_TEMPLATE if playlist else VIDEO_TEMPLATE
    has_ffmpeg = ffmpeg_available(settings.ffmpeg_location)
    if not has_ffmpeg:
        get_logger().warning(
            "ffmpeg not found: only pre-merged formats can be downloaded "
            "(lower quality on YouTube)"
        )
    options: Dict[str, Any] = {
        "format": format_selector(quality, has_ffmpeg, output_format),
        "outtmpl": os.path.join(download_dir, template),
        "js_runtimes": {name: dict(config) for name, config in JS_RUNTIMES.items()},
        "quiet": quiet,
        "no_warnings": quiet,
        "noplaylist": not playlist,
        "progress_hooks": [progress_hook] if progress_hook else [],
    }

    # One unavailable video must not stop the rest of the playlist
    if playlist:
        options["ignoreerrors"] = True

    if settings.ffmpeg_location:
        options["ffmpeg_location"] = settings.ffmpeg_location

    # Add format conversion if specified
    if output_format != "auto" and not has_ffmpeg:
        get_logger().warning(
            f"ffmpeg not found: the download cannot be converted to {output_format}"
        )
    options.update(conversion_options(output_format, has_ffmpeg, settings.prefer_h264))
    options.update(auth_options(settings))

    return options


def _file_path(info: Dict[str, Any]) -> str:
    """Get the path of the file written by yt-dlp for a video.

    Args:
        info: yt-dlp information dictionary of a video

    Returns:
        File path, or an empty string if unknown
    """
    downloads = info.get("requested_downloads") or []
    if downloads and isinstance(downloads[0], dict):
        return downloads[0].get("filepath") or ""
    return info.get("filepath") or ""


def entries_from_info(
    info: Any, url: str, quality: str = "best", output_format: str = "auto"
) -> List[HistoryEntry]:
    """Convert the result of a yt-dlp download into history entries.

    A playlist gives one entry per video; videos that could not be downloaded
    are returned as failed entries.

    Args:
        info: Value returned by YoutubeDL.extract_info
        url: URL that was requested
        quality: Quality used for the download
        output_format: Output format used for the download

    Returns:
        List of history entries, never empty
    """

    def failed(error: str, playlist: str = "") -> HistoryEntry:
        return HistoryEntry(
            url=url,
            status=STATUS_FAILED,
            quality=quality,
            format=output_format,
            playlist=playlist,
            error=error,
        )

    if not isinstance(info, dict):
        return [failed("No video downloaded")]

    if info.get("_type") != "playlist" and "entries" not in info:
        return [
            HistoryEntry(
                url=info.get("webpage_url") or info.get("original_url") or url,
                title=info.get("title") or "",
                quality=quality,
                format=output_format,
                file_path=_file_path(info),
                playlist=info.get("playlist_title") or "",
            )
        ]

    playlist_title = info.get("title") or ""
    entries: List[HistoryEntry] = []
    for index, item in enumerate(info.get("entries") or [], 1):
        if isinstance(item, dict):
            item.setdefault("playlist_title", playlist_title)
            entries.extend(entries_from_info(item, url, quality, output_format))
        else:
            entries.append(
                failed(f"Playlist item {index} not downloaded", playlist_title)
            )

    return entries or [failed("Empty playlist", playlist_title)]


def download_url(
    youtube_dl: Callable[[Dict[str, Any]], Any],
    url: str,
    options: Dict[str, Any],
    quality: str = "best",
    output_format: str = "auto",
) -> List[HistoryEntry]:
    """Download a URL with yt-dlp and record the result in the history.

    Args:
        youtube_dl: The yt_dlp.YoutubeDL class
        url: URL of the video or playlist to download
        options: Options built by build_ydl_options
        quality: Quality used for the download (stored in the history)
        output_format: Output format used for the download (stored in the history)

    Returns:
        One history entry per video, completed or failed; never empty
    """
    try:
        with youtube_dl(options) as ydl:
            info = ydl.extract_info(url, download=True)
        entries = entries_from_info(info, url, quality, output_format)
    except Exception as e:
        entries = [
            HistoryEntry(
                url=url,
                status=STATUS_FAILED,
                quality=quality,
                format=output_format,
                error=str(e),
            )
        ]

    try:
        get_history().add_many(entries)
    except OSError as e:
        get_logger().warning(f"Could not save download history: {e}")

    return entries
