# Troubleshooting

Solutions to the most common problems of Video Downloader.
The same guide is available, translated, from the Help menu (CLI) and the
Help dialog (GUI).

Before anything else:

1. Update yt-dlp: sites change often and old versions stop working

   ```bash
   py -3.13 -m pip install --upgrade "yt-dlp[default]"
   ```

2. Check the reason of the failure in the **Download History** (CLI menu 7,
   GUI history tab: move the mouse over a row) and in the logs (`logs/`)

## Download problems

### YouTube: "Requested format is not available"

yt-dlp needs a JavaScript runtime to solve the YouTube challenges; without it
YouTube hides most formats.

- Install **Node.js** ([nodejs.org](https://nodejs.org) or
  `winget install OpenJS.NodeJS.LTS`) or **Deno**
- Restart the application, so that the new `PATH` is read
- Update yt-dlp (see above)

### The download fails

- Check the internet connection and the URL
- The video may be private, removed or blocked in your country
- Private, premium or age-restricted videos need the authentication (see
  [Authentication problems](#authentication-problems))

### Only one video of a playlist is downloaded

Enable the **playlist** option before starting the download. Without it a
playlist URL downloads a single video.

### Slow download

The speed depends on your connection and on the limits of the site. Try
again later.

## Quality and conversion problems

### Low quality (360p or less) on YouTube

YouTube serves the higher qualities as separate video and audio streams, which
only **ffmpeg** can merge.

- Install ffmpeg: `winget install Gyan.FFmpeg`
- Or set its location in the settings, if it is not in the `PATH`
- Restart the application

The settings show **ffmpeg: found / not found**.

### The file is not converted (still M4A, WebM...)

Every conversion (mp3, wav, mp4, webm, mkv, avi) needs ffmpeg. Without it the
file is saved in its original format and a warning is shown; audio formats
are saved as M4A. Install ffmpeg as above.

### The MP4 does not play in an old player or on the TV

YouTube often provides AV1 video. Enable **Prefer H.264** in the settings to
get the most compatible codec (max 1080p on YouTube). On Windows you can also
install the free AV1 extension from the Microsoft Store.

### AVI conversion is slow

AVI cannot contain the YouTube codecs, so the video is re-encoded (Xvid +
MP3). This takes time and loses some quality: prefer MKV or MP4.

## Authentication problems

### "Could not copy Chrome cookie database" / cookies not found

- Close the browser completely before downloading
- On Windows the cookies of Chrome, Edge and other Chromium browsers often
  cannot be decrypted: use **Firefox**, or a **cookies file**
- Log in to the site with the browser before downloading

### The cookies file is not accepted

- The file must be in **Netscape** format (`cookies.txt`), exported with a
  browser extension while logged in
- Cookies expire: export the file again

### Username and password do not work

- Only some sites support the username and password login; for the others
  use the cookies
- The password is asked once per session and never saved: restart the
  application to type it again

## Application problems

### The interface is unreadable (white text on white)

Fixed in version 1.2.0: update the application.

### Logs not appearing

- Check that the `logs` folder exists and can be written
- Check the log level in `logger.py`

### The download history is empty after an error

An unreadable history file is renamed to `data/download_history.json.bak` and
a new history is started.

### The settings are lost

An unreadable `data/settings.json` is ignored and the default settings are
used. Set the options again; the password is never saved by design.

### Monero QR code not shown

The QR code needs the `qrcode` package and ImageMagick (used by Wand).
Without them the Monero address is shown as text.

### Permission errors

- Choose a download folder you can write to
- Run the application as administrator (Windows) or with sudo (Linux/Mac)
  only if really needed

### The compiled executable cannot download from YouTube

- Node.js must be installed on the machine running the executable
- Rebuild the executable after updating yt-dlp (`build_exe.sh`)

## More help

- Email: <nsfr750@yandex.com>
- Website: <https://www.tuxxle.org>
- GitHub: <https://github.com/Nsfr750/video_downloader/issues>
- Security reports: <info@tuxxle.org> (see [SECURITY.md](../SECURITY.md))

© Copyright 2024-2026 Tuxxle - All rights reserved.
