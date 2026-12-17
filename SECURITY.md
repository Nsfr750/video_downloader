# Security Policy

## Supported Versions

Currently, only the latest version of Video Downloader is supported with security updates.

| Version | Supported          |
| ------- | ------------------ |
| 1.2.0   | :white_check_mark: |
| 1.1.0   | :x:                |
| 1.0.0   | :x:                |

## Reporting a Vulnerability

If you discover a security vulnerability in Video Downloader, please report it to us responsibly.

### How to Report

- **Email**: <info@tuxxle.org>
- **Subject**: Security Vulnerability Report - Video Downloader

Please include the following information in your report:

- A description of the vulnerability
- Steps to reproduce the vulnerability
- Affected versions
- Potential impact
- If applicable, a suggested fix or mitigation

### What to Expect

- We will acknowledge receipt of your report within 48 hours
- We will provide a detailed response within 7 days
- We will work with you to understand and validate the issue
- We will coordinate the release of a fix with you

### Disclosure Policy

We follow responsible disclosure practices:

1. **Do not disclose publicly** until a fix has been released
2. We will credit you in the release notes (if you wish)
3. We will keep you informed of our progress
4. We aim to release a fix within 30 days of disclosure

## Security Best Practices

When using Video Downloader:

- Only download from trusted sources
- Keep the application updated to the latest version
- Be cautious when downloading videos from unknown websites
- Review the URLs before downloading

## Credentials and Cookies

The authentication for premium sites handles sensitive data:

- **Password**: kept in memory for the current session only; it is never written to `data/settings.json`, to the logs or to the download history
- **Cookies from browser**: read by yt-dlp from the browser profile at every download; they are not copied by the application
- **Cookies file**: only its path is saved. A cookies file gives access to your accounts: keep it private, never share it and delete it when no longer needed
- **data/settings.json**: contains the username and the cookies file path; the `data/` folder is excluded from git

## Dependencies

Video Downloader uses the following main dependencies:

- **yt-dlp** (with the `default` extra): For video downloading
- **yt-dlp-ejs**: Solver of the YouTube JavaScript challenges (installed with `yt-dlp[default]`)
- **PySide6**: For the GUI
- **Wand**: For image processing
- **qrcode**: For the Monero donation QR code

External programs used at runtime:

- **Node.js** or **deno**: Executes the YouTube challenge solver script. Install it only from the official sources ([nodejs.org](https://nodejs.org), [deno.com](https://deno.com))
- **ffmpeg**: Merges and converts the downloaded files. Install it from a trusted source (e.g. `winget install Gyan.FFmpeg`)

The application finds these programs through the `PATH`: make sure no untrusted folder in the `PATH` contains an executable named `node`, `deno` or `ffmpeg`.

We regularly update these dependencies to include security patches. New dependency versions are adopted only after they have been published for at least 7 days, to reduce the risk of supply chain attacks. yt-dlp must be kept up to date, since YouTube changes often break older versions.

## License

This project is licensed under the GNU General Public License v3.0. See the [LICENSE](LICENSE) file for details.

## Contact

- **Security Email**: <info@tuxxle.org>
- **Author**: Nsfr750
- **Website**: <https://www.tuxxle.org>
- **GitHub**: <https://github.com/Nsfr750>

© Copyright 2024-2026 Tuxxle - All rights reserved.
