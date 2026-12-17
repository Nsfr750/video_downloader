"""Translation strings for Video Downloader application.

This module contains all translation strings for supported languages.
"""

TRANSLATIONS = {
    'en': {
        'app_name': 'Video Downloader',
        'app_title': 'Video Downloader - Download videos from the internet',
        'menu_title': 'Main Menu',
        'menu_download': 'Download Videos',
        'menu_settings': 'Settings',
        'menu_help': 'Help',
        'menu_about': 'About',
        'menu_exit': 'Exit',
        'menu_view_logs': 'View Logs',
        'menu_language': 'Language',
        'menu_update': 'Check for Updates',
        'enter_urls': 'Enter video URLs (one per line, empty line to finish):',
        'downloading': 'Downloading: {url}',
        'download_complete': 'Download complete: {url}',
        'download_failed': 'Download failed: {url} - {error}',
        'download_progress': 'Download progress: {percent:.1f}%',
        'no_urls': 'No URLs provided.',
        'invalid_url': 'Invalid URL: {url}',
        'quality_title': 'Quality Selection',
        'quality_select': 'Select video quality:',
        'quality_best': 'Best (best available)',
        'quality_worst': 'Worst (lowest quality)',
        'quality_1080p': '1080p',
        'quality_720p': '720p',
        'quality_480p': '480p',
        'quality_360p': '360p',
        'quality_audio': 'Audio only',
        'quality_default': 'Enter your choice (1-7, default: 1):',
        'quality_invalid': 'Invalid choice. Please enter a number between 1 and 7.',
        'quality_1080p_label': '1080p',
        'quality_720p_label': '720p',
        'quality_480p_label': '480p',
        'quality_360p_label': '360p',
        'format_title': 'Format Selection',
        'format_select': 'Select output format:',
        'format_auto': 'Auto (keep original)',
        'format_default': 'Enter your choice (1-8, default: 1):',
        'format_invalid': 'Invalid choice. Please enter a number between 1 and 8.',
        'format_mp4': 'MP4',
        'format_webm': 'WebM',
        'format_mkv': 'MKV',
        'format_avi': 'AVI',
        'format_mp3': 'MP3 (audio)',
        'format_m4a': 'M4A (audio)',
        'format_wav': 'WAV (audio)',
        'ffmpeg_missing_conversion': 'ffmpeg not found: the conversion to {format} is not possible, the file is saved in its original format. Install ffmpeg to enable conversions.',
        'paypal_label': 'PayPal:',
        'monero_label': 'Monero (XMR):',
        'qr_error_load': 'Could not load QR code',
        'qr_error_generate': 'Error generating QR code: {error}',
        'qr_unavailable': '(QR code not available: qrcode or ImageMagick missing)',
        'settings_title': 'Settings',
        'settings_language': 'Current language: {lang}',
        'settings_download_dir': 'Download directory: {dir}',
        'settings_format': 'Preferred format: {format}',
        'help_title': 'Help',
        'help_content': '''
Video Downloader Help

1. Download Videos:
   - Add one or more video URLs (CLI: one per line, empty line to start)
   - Choose the download directory (default: downloads)
   - Supported platforms: YouTube, Vimeo, and many more

2. Quality and Format:
   - Quality: best, worst, 1080p, 720p, 480p, 360p or audio only
   - Format: auto keeps the original format, or choose
     mp4, webm, mkv, avi, mp3, m4a, wav

3. Playlists:
   - Enable the playlist option to download every video of a playlist
   - Videos are saved in a folder named after the playlist and numbered
   - With the option disabled, a playlist URL downloads a single video

4. Download History:
   - Lists completed and failed downloads with date, quality and format
   - The history can be cleared

5. Logs:
   - View application logs
   - Clear logs

6. Language:
   - Switch between English, Italian, Spanish, French and German

7. Update:
   - Check for application updates

8. Sponsor:
   - Support the project with PayPal or Monero (QR code)

9. Settings:
   - ffmpeg location, if ffmpeg is not in the PATH
   - Prefer H.264 video for maximum compatibility
   - Authentication for premium sites: cookies from the browser,
     cookies file or username and password (the password is never saved)
        ''',
        'usage_title': 'Usage Guide',
        'usage_content': '''
1. Installation (Python 3.13 or higher):
   py -3.13 -m pip install -r requirements.txt

2. Running the application:
   py -3.13 main.py          (GUI mode, default)
   py -3.13 main.py --cli    (CLI mode)

3. Downloading videos:
   - Select 'Download Videos' from the main menu
   - Choose the quality: best, worst, 1080p, 720p, 480p, 360p or audio only
   - Choose the output format: auto (keep original), mp4, webm, mkv, avi,
     mp3, m4a or wav
   - Choose whether playlists must be downloaded entirely
   - Enter one or more video URLs (one per line)
   - Press Enter on an empty line to start downloading
   - Videos will be saved to the 'downloads' folder

4. Playlists:
   - With the playlist option enabled, every video of a playlist URL is
     downloaded into a folder named after the playlist, with numbered files
   - A video that cannot be downloaded does not stop the rest of the playlist
   - With the option disabled, a playlist URL downloads a single video

5. Download history:
   - Every downloaded or failed video is recorded in
     'data/download_history.json'
   - View the history from the main menu (CLI) or the history tab (GUI)
   - The history can be cleared from the same place

6. Supported platforms:
   - YouTube
   - Vimeo
   - Dailymotion
   - Twitch
   - Facebook
   - Instagram
   - Twitter/X
   - TikTok
   - Reddit
   - SoundCloud
   - And many more...

7. Language support:
   - English
   - Italian
   - Spanish
   - French
   - German

8. Logging:
   - All activities are logged to the 'logs' folder
   - View logs from the main menu
   - Logs are organized by date

9. Updates:
   - Check for updates from the main menu
   - Updates are checked against the latest release on GitHub

10. Sponsor:
   - Support the project with PayPal or Monero
   - The GUI shows a QR code for the Monero address

11. External programs:
   - Node.js (or Deno): required to download from YouTube
   - ffmpeg: required for qualities above 360p on YouTube and for every
     format conversion (winget install Gyan.FFmpeg)
   - If ffmpeg is not in the PATH, set its location in the settings

12. Premium sites and private videos:
   - Choose the authentication method in the settings
   - Cookies from the browser: log in to the site with the browser first,
     then close the browser before downloading (Firefox is recommended)
   - Cookies file: export a cookies.txt file (Netscape format)
   - Username and password: the password is asked for every session and
     never saved
        ''',
        'troubleshooting_title': 'Troubleshooting',
        'troubleshooting_content': '''
Common Issues and Solutions:

1. Download fails:
   - Check your internet connection
   - Verify the URL is correct
   - Some videos may be region-locked or private
   - Try updating yt-dlp: py -3.13 -m pip install --upgrade yt-dlp
   - The reason of each failure is shown in the download history

2. YouTube: "Requested format is not available":
   - yt-dlp needs a JavaScript runtime to read all YouTube formats
   - Install Node.js (https://nodejs.org) or Deno and restart the application
   - Update yt-dlp: py -3.13 -m pip install --upgrade "yt-dlp[default]"

3. Only one video of a playlist is downloaded:
   - Enable the playlist option before starting the download

4. Slow download speed:
   - Download speed depends on your internet connection
   - Some platforms limit download speeds
   - Try downloading during off-peak hours

5. Logs not appearing:
   - Check that the 'logs' folder exists
   - Ensure you have write permissions
   - Check the log level in logger.py

6. Download history is empty after an error:
   - An unreadable history file is renamed to 'download_history.json.bak'
     and a new history is started

7. Monero QR code not shown:
   - The QR code needs the qrcode package and ImageMagick (used by Wand)
   - Without them the Monero address is shown as text

8. Permission errors:
   - Ensure you have write permissions for the download directory
   - Try running as administrator (Windows) or with sudo (Linux/Mac)

9. Low quality or the file is not converted:
   - ffmpeg is not installed or not found
   - Install it (winget install Gyan.FFmpeg) or set its location in the
     settings, then restart the application

10. Premium, private or age-restricted videos:
   - Configure the authentication in the settings
   - "Could not copy Chrome cookie database": close the browser, or use
     Firefox or a cookies file

For more help:
- Email: nsfr750@yandex.com
- Website: https://www.tuxxle.org
- GitHub: https://github.com/Nsfr750
        ''',
        'about_title': 'About',
        'about_content': '''
Video Downloader v{}

A Python application for downloading videos from the internet using yt-dlp.

© Copyright 2024-2026 Tuxxle - All rights reserved.

Author: Nsfr750
Website: https://www.tuxxle.org
Email: nsfr750@yandex.com
GitHub: https://github.com/Nsfr750

Organization: Tuxxle
License: GPLv3
        ''',
        'sponsor_title': 'Sponsor',
        'sponsor_content': '''
Support the development of Video Downloader

PayPal: https://paypal.me/3dmega

Monero: See QR code in the sponsor dialog

Thank you for your support!
        ''',
        'language_title': 'Language Selection',
        'language_select': 'Select language:',
        'language_changed': 'Language changed to {}',
        'update_title': 'Update',
        'update_checking': 'Checking for updates...',
        'update_available': 'Update available: {}',
        'update_latest': 'You are using the latest version: {}',
        'update_error': 'Error checking for updates: {}',
        'log_title': 'Log Viewer',
        'log_no_files': 'No log files found.',
        'back': 'Back',
        'close': 'Close',
        'yes': 'Yes',
        'no': 'No',
        'confirm': 'Confirm',
        'cancel': 'Cancel',
        'error': 'Error',
        'success': 'Success',
        'warning': 'Warning',
        'info': 'Information',
        'enter_your_choice': 'Enter your choice:',
        'invalid_choice': 'Invalid choice. Please try again.',
        'press_enter_continue': 'Press Enter to continue...',
        'ui_url_placeholder': 'Enter video URL here...',
        'ui_add_url': 'Add URL',
        'ui_clear_urls': 'Clear URLs',
        'ui_download': 'Download',
        'ui_downloading': 'Downloading...',
        'ui_progress': 'Progress: {percent:.1f}%',
        'ui_complete': 'Complete',
        'ui_failed': 'Failed',
        'ui_status': 'Status',
        'ui_url_list': 'URL List',
        'ui_download_dir': 'Download Directory:',
        'ui_browse': 'Browse',
        'ui_select_dir': 'Select Download Directory',
        'ui_log_viewer': 'Log Viewer',
        'ui_refresh_logs': 'Refresh',
        'ui_clear_logs': 'Clear Logs',
        'ui_language': 'Language:',
        'ui_sponsor': 'Sponsor',
        'ui_check_updates': 'Check for Updates',
        'ui_no_urls_added': 'No URLs added yet.',
        'ui_download_started': 'Download started for {count} URL(s)',
        'ui_download_finished': 'Download finished',
        'ui_download_summary': 'Download Summary',
        'ui_successful': 'Successful: {count}',
        'ui_failed_count': 'Failed: {count}',
        'url_list': 'URL List',
        'menu_history': 'Download History',
        'playlist_question': 'Download entire playlists?',
        'yes_no_hint': ' (y/N): ',
        'ui_playlist': 'Download entire playlist (when the URL is a playlist)',
        'history_empty': 'No downloads in history.',
        'history_clear': 'Clear History',
        'history_clear_confirm': 'Delete the whole download history?',
        'history_cleared': 'History cleared.',
        'history_col_date': 'Date',
        'history_col_title': 'Title',
        'history_col_status': 'Status',
        'history_col_quality': 'Quality',
        'history_col_format': 'Format',
        'history_col_url': 'URL',
        'history_status_completed': 'Completed',
        'history_status_failed': 'Failed',
        'settings_download_options': 'Download options',
        'settings_ffmpeg_location': 'ffmpeg location (empty = search the PATH):',
        'settings_ffmpeg_found': 'ffmpeg: found',
        'settings_ffmpeg_not_found': 'ffmpeg: not found (conversions and high qualities not available)',
        'settings_select_ffmpeg': 'Select the ffmpeg executable',
        'settings_clear': 'Clear',
        'settings_prefer_h264': 'Prefer H.264 video (most compatible, max 1080p on YouTube)',
        'settings_saved': 'Settings saved.',
        'settings_path_default': '(PATH)',
        'settings_path_not_found': 'File or folder not found: {path}',
        'settings_menu_ffmpeg': 'ffmpeg location: {location}',
        'settings_menu_h264': 'Prefer H.264: {value}',
        'settings_menu_auth': 'Authentication: {method}',
        'settings_enter_ffmpeg': 'ffmpeg executable or folder (empty = search the PATH): ',
        'auth_title': 'Authentication (premium sites)',
        'auth_method': 'Method:',
        'auth_none': 'None',
        'auth_browser': 'Cookies from browser',
        'auth_cookies_file': 'Cookies file (cookies.txt)',
        'auth_password': 'Username and password',
        'auth_browser_label': 'Browser:',
        'auth_browser_hint': 'Log in to the site with the browser, then close it before downloading. On Windows the cookies of Chrome/Edge often cannot be read: Firefox is recommended.',
        'auth_cookies_file_label': 'Cookies file:',
        'auth_select_cookies': 'Select the cookies file',
        'auth_enter_cookies_file': 'Path of the cookies file (Netscape format): ',
        'auth_username': 'Username:',
        'auth_password_label': 'Password (not saved):',
        'auth_password_prompt': 'Password for {username} (not saved): ',
    },
    'it': {
        'app_name': 'Video Downloader',
        'app_title': 'Video Downloader - Scarica video da internet',
        'menu_title': 'Menu Principale',
        'menu_download': 'Scarica Video',
        'menu_settings': 'Impostazioni',
        'menu_help': 'Aiuto',
        'menu_about': 'Informazioni',
        'menu_exit': 'Esci',
        'menu_view_logs': 'Visualizza Log',
        'menu_language': 'Lingua',
        'menu_update': 'Controlla Aggiornamenti',
        'enter_urls': 'Inserisci URL video (uno per riga, riga vuota per finire):',
        'downloading': 'Scaricamento: {url}',
        'download_complete': 'Scaricamento completato: {url}',
        'download_failed': 'Scaricamento fallito: {url} - {error}',
        'download_progress': 'Progresso scaricamento: {percent:.1f}%',
        'no_urls': 'Nessun URL fornito.',
        'invalid_url': 'URL non valido: {url}',
        'quality_title': 'Selezione Qualità',
        'quality_select': 'Seleziona qualità video:',
        'quality_best': 'Migliore (disponibile)',
        'quality_worst': 'Peggiore (bassa qualità)',
        'quality_1080p': '1080p',
        'quality_720p': '720p',
        'quality_480p': '480p',
        'quality_360p': '360p',
        'quality_audio': 'Solo audio',
        'quality_default': 'Inserisci la tua scelta (1-7, default: 1):',
        'quality_invalid': 'Scelta non valida. Inserisci un numero tra 1 e 7.',
        'quality_1080p_label': '1080p',
        'quality_720p_label': '720p',
        'quality_480p_label': '480p',
        'quality_360p_label': '360p',
        'format_title': 'Selezione Formato',
        'format_select': 'Seleziona formato di output:',
        'format_auto': 'Auto (mantieni originale)',
        'format_default': 'Inserisci la tua scelta (1-8, default: 1):',
        'format_invalid': 'Scelta non valida. Inserisci un numero tra 1 e 8.',
        'format_mp4': 'MP4',
        'format_webm': 'WebM',
        'format_mkv': 'MKV',
        'format_avi': 'AVI',
        'format_mp3': 'MP3 (audio)',
        'format_m4a': 'M4A (audio)',
        'format_wav': 'WAV (audio)',
        'ffmpeg_missing_conversion': 'ffmpeg non trovato: la conversione in {format} non è possibile, il file viene salvato nel formato originale. Installa ffmpeg per abilitare le conversioni.',
        'paypal_label': 'PayPal:',
        'monero_label': 'Monero (XMR):',
        'qr_error_load': 'Impossibile caricare il codice QR',
        'qr_error_generate': 'Errore nella generazione del codice QR: {error}',
        'qr_unavailable': '(Codice QR non disponibile: qrcode o ImageMagick mancante)',
        'settings_title': 'Impostazioni',
        'settings_language': 'Lingua attuale: {lang}',
        'settings_download_dir': 'Directory di download: {dir}',
        'settings_format': 'Formato preferito: {format}',
        'help_title': 'Aiuto',
        'help_content': '''
Aiuto Video Downloader

1. Scarica Video:
   - Aggiungi uno o più URL video (CLI: uno per riga, riga vuota per iniziare)
   - Scegli la directory di download (predefinita: downloads)
   - Piattaforme supportate: YouTube, Vimeo e molte altre

2. Qualità e Formato:
   - Qualità: migliore, peggiore, 1080p, 720p, 480p, 360p o solo audio
   - Formato: auto mantiene il formato originale, oppure scegli
     mp4, webm, mkv, avi, mp3, m4a, wav

3. Playlist:
   - Attiva l'opzione playlist per scaricare tutti i video di una playlist
   - I video vengono salvati in una cartella con il nome della playlist e numerati
   - Con l'opzione disattivata, un URL di playlist scarica un solo video

4. Cronologia Download:
   - Elenca i download completati e falliti con data, qualità e formato
   - La cronologia può essere cancellata

5. Log:
   - Visualizza log dell'applicazione
   - Cancella log

6. Lingua:
   - Cambia tra inglese, italiano, spagnolo, francese e tedesco

7. Aggiornamenti:
   - Controlla aggiornamenti dell'applicazione

8. Sponsor:
   - Supporta il progetto con PayPal o Monero (codice QR)

9. Impostazioni:
   - Percorso di ffmpeg, se ffmpeg non è nel PATH
   - Preferenza per il video H.264, per la massima compatibilità
   - Autenticazione per i siti premium: cookie dal browser, file dei
     cookie oppure nome utente e password (la password non viene mai salvata)
        ''',
        'usage_title': "Guida all'Uso",
        'usage_content': '''
1. Installazione (Python 3.13 o superiore):
   py -3.13 -m pip install -r requirements.txt

2. Avvio dell'applicazione:
   py -3.13 main.py          (modalità GUI, predefinita)
   py -3.13 main.py --cli    (modalità CLI)

3. Scaricare video:
   - Seleziona 'Scarica Video' dal menu principale
   - Scegli la qualità: migliore, peggiore, 1080p, 720p, 480p, 360p o solo audio
   - Scegli il formato di output: auto (mantieni originale), mp4, webm, mkv, avi,
     mp3, m4a o wav
   - Scegli se scaricare le playlist intere
   - Inserisci uno o più URL video (uno per riga)
   - Premi Invio su una riga vuota per iniziare il download
   - I video vengono salvati nella cartella 'downloads'

4. Playlist:
   - Con l'opzione playlist attiva, tutti i video di un URL di playlist vengono
     scaricati in una cartella con il nome della playlist, con file numerati
   - Un video che non può essere scaricato non blocca il resto della playlist
   - Con l'opzione disattivata, un URL di playlist scarica un solo video

5. Cronologia download:
   - Ogni video scaricato o fallito viene registrato in
     'data/download_history.json'
   - Visualizza la cronologia dal menu principale (CLI) o dalla scheda
     cronologia (GUI)
   - La cronologia può essere cancellata dallo stesso punto

6. Piattaforme supportate:
   - YouTube
   - Vimeo
   - Dailymotion
   - Twitch
   - Facebook
   - Instagram
   - Twitter/X
   - TikTok
   - Reddit
   - SoundCloud
   - E molte altre...

7. Lingue supportate:
   - Inglese
   - Italiano
   - Spagnolo
   - Francese
   - Tedesco

8. Log:
   - Tutte le attività vengono registrate nella cartella 'logs'
   - Visualizza i log dal menu principale
   - I log sono organizzati per data

9. Aggiornamenti:
   - Controlla gli aggiornamenti dal menu principale
   - Il controllo viene fatto sull'ultima release su GitHub

10. Sponsor:
   - Supporta il progetto con PayPal o Monero
   - La GUI mostra un codice QR per l'indirizzo Monero

11. Programmi esterni:
   - Node.js (o Deno): necessario per scaricare da YouTube
   - ffmpeg: necessario per le qualità oltre 360p su YouTube e per ogni
     conversione di formato (winget install Gyan.FFmpeg)
   - Se ffmpeg non è nel PATH, imposta il suo percorso nelle impostazioni

12. Siti premium e video privati:
   - Scegli il metodo di autenticazione nelle impostazioni
   - Cookie dal browser: accedi prima al sito con il browser, poi chiudi
     il browser prima di scaricare (si consiglia Firefox)
   - File dei cookie: esporta un file cookies.txt (formato Netscape)
   - Nome utente e password: la password viene chiesta a ogni sessione e
     non viene mai salvata
        ''',
        'troubleshooting_title': 'Risoluzione dei Problemi',
        'troubleshooting_content': '''
Problemi comuni e soluzioni:

1. Il download fallisce:
   - Controlla la connessione a internet
   - Verifica che l'URL sia corretto
   - Alcuni video possono essere privati o bloccati in alcune regioni
   - Prova ad aggiornare yt-dlp: py -3.13 -m pip install --upgrade yt-dlp
   - Il motivo di ogni errore è indicato nella cronologia download

2. YouTube: "Requested format is not available":
   - yt-dlp ha bisogno di un runtime JavaScript per leggere tutti i
     formati di YouTube
   - Installa Node.js (https://nodejs.org) o Deno e riavvia l'applicazione
   - Aggiorna yt-dlp: py -3.13 -m pip install --upgrade "yt-dlp[default]"

3. Viene scaricato un solo video di una playlist:
   - Attiva l'opzione playlist prima di avviare il download

4. Download lento:
   - La velocità dipende dalla connessione a internet
   - Alcune piattaforme limitano la velocità di download
   - Prova a scaricare in orari meno affollati

5. I log non compaiono:
   - Controlla che la cartella 'logs' esista
   - Assicurati di avere i permessi di scrittura
   - Controlla il livello di log in logger.py

6. La cronologia download è vuota dopo un errore:
   - Un file di cronologia illeggibile viene rinominato in
     'download_history.json.bak' e viene creata una nuova cronologia

7. Il codice QR Monero non viene mostrato:
   - Il codice QR richiede il pacchetto qrcode e ImageMagick (usato da Wand)
   - Senza di essi l'indirizzo Monero viene mostrato come testo

8. Errori di permessi:
   - Assicurati di avere i permessi di scrittura nella directory di download
   - Prova a eseguire come amministratore (Windows) o con sudo (Linux/Mac)

9. Qualità bassa o file non convertito:
   - ffmpeg non è installato o non viene trovato
   - Installalo (winget install Gyan.FFmpeg) o imposta il suo percorso
     nelle impostazioni, poi riavvia l'applicazione

10. Video premium, privati o con limiti di età:
   - Configura l'autenticazione nelle impostazioni
   - "Could not copy Chrome cookie database": chiudi il browser, oppure
     usa Firefox o un file dei cookie

Per ulteriore aiuto:
- Email: nsfr750@yandex.com
- Sito web: https://www.tuxxle.org
- GitHub: https://github.com/Nsfr750
        ''',
        'about_title': 'Informazioni',
        'about_content': '''
Video Downloader v{}

Un\'applicazione Python per scaricare video da internet usando yt-dlp.

© Copyright 2024-2026 Tuxxle - Tutti i diritti riservati.

Autore: Nsfr750
Sito web: https://www.tuxxle.org
Email: nsfr750@yandex.com
GitHub: https://github.com/Nsfr750py clean_pycache.py

Organizzazione: Tuxxle
Licenza: GPLv3
        ''',
        'sponsor_title': 'Sponsor',
        'sponsor_content': '''
Supporta lo sviluppo di Video Downloader

PayPal: https://paypal.me/3dmega

Monero: Vedi il codice QR nella finestra sponsor

Grazie per il tuo supporto!
        ''',
        'language_title': 'Selezione Lingua',
        'language_select': 'Seleziona lingua:',
        'language_changed': 'Lingua cambiata in {}',
        'update_title': 'Aggiornamento',
        'update_checking': 'Controllo aggiornamenti...',
        'update_available': 'Aggiornamento disponibile: {}',
        'update_latest': 'Stai usando l\'ultima versione: {}',
        'update_error': 'Errore nel controllo aggiornamenti: {}',
        'log_title': 'Visualizzatore Log',
        'log_no_files': 'Nessun file log trovato.',
        'back': 'Indietro',
        'close': 'Chiudi',
        'yes': 'Sì',
        'no': 'No',
        'confirm': 'Conferma',
        'cancel': 'Annulla',
        'error': 'Errore',
        'success': 'Successo',
        'warning': 'Avviso',
        'info': 'Informazione',
        'enter_your_choice': 'Inserisci la tua scelta:',
        'invalid_choice': 'Scelta non valida. Riprova.',
        'press_enter_continue': 'Premi Invio per continuare...',
        'ui_url_placeholder': 'Inserisci URL video qui...',
        'ui_add_url': 'Aggiungi URL',
        'ui_clear_urls': 'Cancella URL',
        'ui_download': 'Scarica',
        'ui_downloading': 'Scaricamento...',
        'ui_progress': 'Progresso: {percent:.1f}%',
        'ui_complete': 'Completato',
        'ui_failed': 'Fallito',
        'ui_status': 'Stato',
        'ui_url_list': 'Lista URL',
        'ui_download_dir': 'Directory Download:',
        'ui_browse': 'Sfoglia',
        'ui_select_dir': 'Seleziona Directory Download',
        'ui_log_viewer': 'Visualizzatore Log',
        'ui_refresh_logs': 'Aggiorna',
        'ui_clear_logs': 'Cancella Log',
        'ui_language': 'Lingua:',
        'ui_sponsor': 'Sponsor',
        'ui_check_updates': 'Controlla Aggiornamenti',
        'ui_no_urls_added': 'Nessun URL aggiunto.',
        'ui_download_started': 'Download avviato per {count} URL',
        'ui_download_finished': 'Download completato',
        'ui_download_summary': 'Riepilogo Download',
        'ui_successful': 'Riusciti: {count}',
        'ui_failed_count': 'Falliti: {count}',
        'url_list': 'Lista URL',
        'menu_history': 'Cronologia Download',
        'playlist_question': 'Scaricare le playlist intere?',
        'yes_no_hint': ' (s/N): ',
        'ui_playlist': "Scarica l'intera playlist (se l'URL è una playlist)",
        'history_empty': 'Nessun download nella cronologia.',
        'history_clear': 'Cancella Cronologia',
        'history_clear_confirm': "Eliminare l'intera cronologia dei download?",
        'history_cleared': 'Cronologia cancellata.',
        'history_col_date': 'Data',
        'history_col_title': 'Titolo',
        'history_col_status': 'Stato',
        'history_col_quality': 'Qualità',
        'history_col_format': 'Formato',
        'history_col_url': 'URL',
        'history_status_completed': 'Completato',
        'history_status_failed': 'Fallito',
        'settings_download_options': 'Opzioni di download',
        'settings_ffmpeg_location': 'Percorso di ffmpeg (vuoto = cerca nel PATH):',
        'settings_ffmpeg_found': 'ffmpeg: trovato',
        'settings_ffmpeg_not_found': 'ffmpeg: non trovato (conversioni e qualità alte non disponibili)',
        'settings_select_ffmpeg': "Seleziona l'eseguibile di ffmpeg",
        'settings_clear': 'Cancella',
        'settings_prefer_h264': 'Preferisci video H.264 (più compatibile, max 1080p su YouTube)',
        'settings_saved': 'Impostazioni salvate.',
        'settings_path_default': '(PATH)',
        'settings_path_not_found': 'File o cartella non trovati: {path}',
        'settings_menu_ffmpeg': 'Percorso di ffmpeg: {location}',
        'settings_menu_h264': 'Preferisci H.264: {value}',
        'settings_menu_auth': 'Autenticazione: {method}',
        'settings_enter_ffmpeg': 'Eseguibile o cartella di ffmpeg (vuoto = cerca nel PATH): ',
        'auth_title': 'Autenticazione (siti premium)',
        'auth_method': 'Metodo:',
        'auth_none': 'Nessuna',
        'auth_browser': 'Cookie dal browser',
        'auth_cookies_file': 'File dei cookie (cookies.txt)',
        'auth_password': 'Nome utente e password',
        'auth_browser_label': 'Browser:',
        'auth_browser_hint': 'Accedi al sito con il browser, poi chiudilo prima di scaricare. Su Windows i cookie di Chrome/Edge spesso non sono leggibili: si consiglia Firefox.',
        'auth_cookies_file_label': 'File dei cookie:',
        'auth_select_cookies': 'Seleziona il file dei cookie',
        'auth_enter_cookies_file': 'Percorso del file dei cookie (formato Netscape): ',
        'auth_username': 'Nome utente:',
        'auth_password_label': 'Password (non salvata):',
        'auth_password_prompt': 'Password per {username} (non salvata): ',
    },
    'es': {
        'app_name': 'Video Downloader',
        'app_title': 'Video Downloader - Descarga videos de internet',
        'menu_title': 'Menú Principal',
        'menu_download': 'Descargar Videos',
        'menu_settings': 'Configuración',
        'menu_help': 'Ayuda',
        'menu_about': 'Acerca de',
        'menu_exit': 'Salir',
        'menu_view_logs': 'Ver Registros',
        'menu_language': 'Idioma',
        'menu_update': 'Buscar Actualizaciones',
        'enter_urls': 'Ingrese URLs de videos (uno por línea, línea vacía para terminar):',
        'downloading': 'Descargando: {url}',
        'download_complete': 'Descarga completada: {url}',
        'download_failed': 'Descarga fallida: {url} - {error}',
        'download_progress': 'Progreso de descarga: {percent:.1f}%',
        'no_urls': 'No se proporcionaron URLs.',
        'invalid_url': 'URL inválido: {url}',
        'quality_title': 'Selección de Calidad',
        'quality_select': 'Seleccionar calidad de video:',
        'quality_best': 'Mejor (disponible)',
        'quality_worst': 'Peor (baja calidad)',
        'quality_1080p': '1080p',
        'quality_720p': '720p',
        'quality_480p': '480p',
        'quality_360p': '360p',
        'quality_audio': 'Solo audio',
        'quality_default': 'Ingrese su elección (1-7, default: 1):',
        'quality_invalid': 'Elección inválida. Ingrese un número entre 1 y 7.',
        'quality_1080p_label': '1080p',
        'quality_720p_label': '720p',
        'quality_480p_label': '480p',
        'quality_360p_label': '360p',
        'format_title': 'Selección de Formato',
        'format_select': 'Seleccionar formato de salida:',
        'format_auto': 'Auto (mantener original)',
        'format_default': 'Ingrese su elección (1-8, default: 1):',
        'format_invalid': 'Elección inválida. Ingrese un número entre 1 y 8.',
        'format_mp4': 'MP4',
        'format_webm': 'WebM',
        'format_mkv': 'MKV',
        'format_avi': 'AVI',
        'format_mp3': 'MP3 (audio)',
        'format_m4a': 'M4A (audio)',
        'format_wav': 'WAV (audio)',
        'ffmpeg_missing_conversion': 'ffmpeg no encontrado: la conversión a {format} no es posible, el archivo se guarda en su formato original. Instale ffmpeg para habilitar las conversiones.',
        'paypal_label': 'PayPal:',
        'monero_label': 'Monero (XMR):',
        'qr_error_load': 'No se pudo cargar el código QR',
        'qr_error_generate': 'Error al generar el código QR: {error}',
        'qr_unavailable': '(Código QR no disponible: falta qrcode o ImageMagick)',
        'settings_title': 'Configuración',
        'settings_language': 'Idioma actual: {lang}',
        'settings_download_dir': 'Directorio de descarga: {dir}',
        'settings_format': 'Formato preferido: {format}',
        'help_title': 'Ayuda',
        'help_content': '''
Ayuda de Video Downloader

1. Descargar Videos:
   - Agregue uno o más URLs de videos (CLI: uno por línea, línea vacía para comenzar)
   - Elija el directorio de descarga (predeterminado: downloads)
   - Plataformas soportadas: YouTube, Vimeo y muchas más

2. Calidad y Formato:
   - Calidad: mejor, peor, 1080p, 720p, 480p, 360p o solo audio
   - Formato: auto mantiene el formato original, o elija
     mp4, webm, mkv, avi, mp3, m4a, wav

3. Listas de reproducción:
   - Active la opción de lista para descargar todos los videos de una lista
   - Los videos se guardan en una carpeta con el nombre de la lista y numerados
   - Con la opción desactivada, una URL de lista descarga un solo video

4. Historial de Descargas:
   - Muestra las descargas completadas y fallidas con fecha, calidad y formato
   - El historial se puede borrar

5. Registros:
   - Ver registros de la aplicación
   - Limpiar registros

6. Idioma:
   - Cambiar entre inglés, italiano, español, francés y alemán

7. Actualización:
   - Buscar actualizaciones de la aplicación

8. Patrocinador:
   - Apoye el proyecto con PayPal o Monero (código QR)

9. Configuración:
   - Ubicación de ffmpeg, si ffmpeg no está en el PATH
   - Preferir vídeo H.264 para la máxima compatibilidad
   - Autenticación para sitios premium: cookies del navegador, archivo de
     cookies o usuario y contraseña (la contraseña nunca se guarda)
        ''',
        'usage_title': 'Guía de Uso',
        'usage_content': '''
1. Instalación (Python 3.13 o superior):
   py -3.13 -m pip install -r requirements.txt

2. Ejecutar la aplicación:
   py -3.13 main.py          (modo GUI, predeterminado)
   py -3.13 main.py --cli    (modo CLI)

3. Descargar videos:
   - Seleccione 'Descargar Videos' en el menú principal
   - Elija la calidad: mejor, peor, 1080p, 720p, 480p, 360p o solo audio
   - Elija el formato de salida: auto (mantener original), mp4, webm, mkv, avi,
     mp3, m4a o wav
   - Elija si las listas de reproducción se descargan completas
   - Ingrese uno o más URLs de videos (uno por línea)
   - Presione Enter en una línea vacía para comenzar la descarga
   - Los videos se guardan en la carpeta 'downloads'

4. Listas de reproducción:
   - Con la opción de lista activada, todos los videos de una URL de lista se
     descargan en una carpeta con el nombre de la lista, con archivos numerados
   - Un video que no se puede descargar no detiene el resto de la lista
   - Con la opción desactivada, una URL de lista descarga un solo video

5. Historial de descargas:
   - Cada video descargado o fallido se registra en
     'data/download_history.json'
   - Vea el historial desde el menú principal (CLI) o la pestaña de
     historial (GUI)
   - El historial se puede borrar desde el mismo lugar

6. Plataformas soportadas:
   - YouTube
   - Vimeo
   - Dailymotion
   - Twitch
   - Facebook
   - Instagram
   - Twitter/X
   - TikTok
   - Reddit
   - SoundCloud
   - Y muchas más...

7. Idiomas soportados:
   - Inglés
   - Italiano
   - Español
   - Francés
   - Alemán

8. Registros:
   - Todas las actividades se registran en la carpeta 'logs'
   - Vea los registros desde el menú principal
   - Los registros se organizan por fecha

9. Actualizaciones:
   - Busque actualizaciones desde el menú principal
   - Se comprueba la última versión publicada en GitHub

10. Patrocinador:
   - Apoye el proyecto con PayPal o Monero
   - La GUI muestra un código QR con la dirección Monero

11. Programas externos:
   - Node.js (o Deno): necesario para descargar de YouTube
   - ffmpeg: necesario para calidades superiores a 360p en YouTube y para
     cualquier conversión de formato (winget install Gyan.FFmpeg)
   - Si ffmpeg no está en el PATH, indique su ubicación en la configuración

12. Sitios premium y vídeos privados:
   - Elija el método de autenticación en la configuración
   - Cookies del navegador: inicie sesión primero en el sitio con el
     navegador y ciérrelo antes de descargar (se recomienda Firefox)
   - Archivo de cookies: exporte un archivo cookies.txt (formato Netscape)
   - Usuario y contraseña: la contraseña se pide en cada sesión y nunca
     se guarda
        ''',
        'troubleshooting_title': 'Solución de Problemas',
        'troubleshooting_content': '''
Problemas comunes y soluciones:

1. La descarga falla:
   - Compruebe su conexión a internet
   - Verifique que la URL sea correcta
   - Algunos videos pueden ser privados o estar bloqueados por región
   - Pruebe a actualizar yt-dlp: py -3.13 -m pip install --upgrade yt-dlp
   - El motivo de cada fallo se muestra en el historial de descargas

2. YouTube: "Requested format is not available":
   - yt-dlp necesita un runtime de JavaScript para leer todos los
     formatos de YouTube
   - Instale Node.js (https://nodejs.org) o Deno y reinicie la aplicación
   - Actualice yt-dlp: py -3.13 -m pip install --upgrade "yt-dlp[default]"

3. Solo se descarga un video de una lista de reproducción:
   - Active la opción de lista antes de iniciar la descarga

4. Descarga lenta:
   - La velocidad depende de su conexión a internet
   - Algunas plataformas limitan la velocidad de descarga
   - Pruebe a descargar en horas de menor tráfico

5. Los registros no aparecen:
   - Compruebe que la carpeta 'logs' exista
   - Asegúrese de tener permisos de escritura
   - Compruebe el nivel de registro en logger.py

6. El historial de descargas está vacío después de un error:
   - Un archivo de historial ilegible se renombra a
     'download_history.json.bak' y se inicia un historial nuevo

7. No se muestra el código QR de Monero:
   - El código QR necesita el paquete qrcode e ImageMagick (usado por Wand)
   - Sin ellos la dirección Monero se muestra como texto

8. Errores de permisos:
   - Asegúrese de tener permisos de escritura en el directorio de descarga
   - Pruebe a ejecutar como administrador (Windows) o con sudo (Linux/Mac)

9. Calidad baja o el archivo no se convierte:
   - ffmpeg no está instalado o no se encuentra
   - Instálelo (winget install Gyan.FFmpeg) o indique su ubicación en la
     configuración y reinicie la aplicación

10. Vídeos premium, privados o con restricción de edad:
   - Configure la autenticación en la configuración
   - "Could not copy Chrome cookie database": cierre el navegador, o use
     Firefox o un archivo de cookies

Para más ayuda:
- Email: nsfr750@yandex.com
- Sitio web: https://www.tuxxle.org
- GitHub: https://github.com/Nsfr750
        ''',
        'about_title': 'Acerca de',
        'about_content': '''
Video Downloader v{}

Una aplicación Python para descargar videos de internet usando yt-dlp.

© Copyright 2024-2026 Tuxxle - Todos los derechos reservados.

Autor: Nsfr750
Sitio web: https://www.tuxxle.org
Email: nsfr750@yandex.com
GitHub: https://github.com/Nsfr750

Organización: Tuxxle
Licencia: GPLv3
        ''',
        'sponsor_title': 'Patrocinador',
        'sponsor_content': '''
Apoya el desarrollo de Video Downloader

PayPal: https://paypal.me/3dmega

Monero: Ver el código QR en el diálogo de patrocinador

¡Gracias por tu apoyo!
        ''',
        'language_title': 'Selección de Idioma',
        'language_select': 'Seleccionar idioma:',
        'language_changed': 'Idioma cambiado a {}',
        'update_title': 'Actualización',
        'update_checking': 'Buscando actualizaciones...',
        'update_available': 'Actualización disponible: {}',
        'update_latest': 'Estás usando la última versión: {}',
        'update_error': 'Error al buscar actualizaciones: {}',
        'log_title': 'Visor de Registros',
        'log_no_files': 'No se encontraron archivos de registro.',
        'back': 'Atrás',
        'close': 'Cerrar',
        'yes': 'Sí',
        'no': 'No',
        'confirm': 'Confirmar',
        'cancel': 'Cancelar',
        'error': 'Error',
        'success': 'Éxito',
        'warning': 'Advertencia',
        'info': 'Información',
        'enter_your_choice': 'Ingrese su elección:',
        'invalid_choice': 'Elección inválida. Intente de nuevo.',
        'press_enter_continue': 'Presione Enter para continuar...',
        'ui_url_placeholder': 'Ingrese URL de video aquí...',
        'ui_add_url': 'Agregar URL',
        'ui_clear_urls': 'Limpiar URLs',
        'ui_download': 'Descargar',
        'ui_downloading': 'Descargando...',
        'ui_progress': 'Progreso: {percent:.1f}%',
        'ui_complete': 'Completo',
        'ui_failed': 'Fallido',
        'ui_status': 'Estado',
        'ui_url_list': 'Lista de URLs',
        'ui_download_dir': 'Directorio de Descarga:',
        'ui_browse': 'Explorar',
        'ui_select_dir': 'Seleccionar Directorio de Descarga',
        'ui_log_viewer': 'Visor de Registros',
        'ui_refresh_logs': 'Actualizar',
        'ui_clear_logs': 'Limpiar Registros',
        'ui_language': 'Idioma:',
        'ui_sponsor': 'Patrocinador',
        'ui_check_updates': 'Buscar Actualizaciones',
        'ui_no_urls_added': 'No se han agregado URLs.',
        'ui_download_started': 'Descarga iniciada para {count} URL(s)',
        'ui_download_finished': 'Descarga finalizada',
        'ui_download_summary': 'Resumen de Descarga',
        'ui_successful': 'Exitosos: {count}',
        'ui_failed_count': 'Fallidos: {count}',
        'url_list': 'Lista de URLs',
        'menu_history': 'Historial de Descargas',
        'playlist_question': '¿Descargar las listas de reproducción completas?',
        'yes_no_hint': ' (s/N): ',
        'ui_playlist': 'Descargar la lista de reproducción completa (si la URL es una lista)',
        'history_empty': 'No hay descargas en el historial.',
        'history_clear': 'Borrar Historial',
        'history_clear_confirm': '¿Eliminar todo el historial de descargas?',
        'history_cleared': 'Historial borrado.',
        'history_col_date': 'Fecha',
        'history_col_title': 'Título',
        'history_col_status': 'Estado',
        'history_col_quality': 'Calidad',
        'history_col_format': 'Formato',
        'history_col_url': 'URL',
        'history_status_completed': 'Completado',
        'history_status_failed': 'Fallido',
        'settings_download_options': 'Opciones de descarga',
        'settings_ffmpeg_location': 'Ubicación de ffmpeg (vacío = buscar en el PATH):',
        'settings_ffmpeg_found': 'ffmpeg: encontrado',
        'settings_ffmpeg_not_found': 'ffmpeg: no encontrado (conversiones y calidades altas no disponibles)',
        'settings_select_ffmpeg': 'Seleccione el ejecutable de ffmpeg',
        'settings_clear': 'Borrar',
        'settings_prefer_h264': 'Preferir vídeo H.264 (más compatible, máx. 1080p en YouTube)',
        'settings_saved': 'Configuración guardada.',
        'settings_path_default': '(PATH)',
        'settings_path_not_found': 'Archivo o carpeta no encontrados: {path}',
        'settings_menu_ffmpeg': 'Ubicación de ffmpeg: {location}',
        'settings_menu_h264': 'Preferir H.264: {value}',
        'settings_menu_auth': 'Autenticación: {method}',
        'settings_enter_ffmpeg': 'Ejecutable o carpeta de ffmpeg (vacío = buscar en el PATH): ',
        'auth_title': 'Autenticación (sitios premium)',
        'auth_method': 'Método:',
        'auth_none': 'Ninguna',
        'auth_browser': 'Cookies del navegador',
        'auth_cookies_file': 'Archivo de cookies (cookies.txt)',
        'auth_password': 'Usuario y contraseña',
        'auth_browser_label': 'Navegador:',
        'auth_browser_hint': 'Inicie sesión en el sitio con el navegador y ciérrelo antes de descargar. En Windows las cookies de Chrome/Edge a menudo no se pueden leer: se recomienda Firefox.',
        'auth_cookies_file_label': 'Archivo de cookies:',
        'auth_select_cookies': 'Seleccione el archivo de cookies',
        'auth_enter_cookies_file': 'Ruta del archivo de cookies (formato Netscape): ',
        'auth_username': 'Usuario:',
        'auth_password_label': 'Contraseña (no se guarda):',
        'auth_password_prompt': 'Contraseña de {username} (no se guarda): ',
    },
    'fr': {
        'app_name': 'Video Downloader',
        'app_title': 'Video Downloader - Télécharger des vidéos d\'internet',
        'menu_title': 'Menu Principal',
        'menu_download': 'Télécharger Videos',
        'menu_settings': 'Paramètres',
        'menu_help': 'Aide',
        'menu_about': 'À propos',
        'menu_exit': 'Quitter',
        'menu_view_logs': 'Voir les Journaux',
        'menu_language': 'Langue',
        'menu_update': 'Vérifier les Mises à jour',
        'enter_urls': 'Entrez les URLs des vidéos (une par ligne, ligne vide pour terminer):',
        'downloading': 'Téléchargement: {url}',
        'download_complete': 'Téléchargement terminé: {url}',
        'download_failed': 'Téléchargement échoué: {url} - {error}',
        'download_progress': 'Progression du téléchargement: {percent:.1f}%',
        'no_urls': 'Aucune URL fournie.',
        'invalid_url': 'URL invalide: {url}',
        'quality_title': 'Sélection de Qualité',
        'quality_select': 'Sélectionner la qualité vidéo:',
        'quality_best': 'Meilleure (disponible)',
        'quality_worst': 'Pire (basse qualité)',
        'quality_1080p': '1080p',
        'quality_720p': '720p',
        'quality_480p': '480p',
        'quality_360p': '360p',
        'quality_audio': 'Audio uniquement',
        'quality_default': 'Entrez votre choix (1-7, défaut: 1):',
        'quality_invalid': 'Choix invalide. Entrez un nombre entre 1 et 7.',
        'quality_1080p_label': '1080p',
        'quality_720p_label': '720p',
        'quality_480p_label': '480p',
        'quality_360p_label': '360p',
        'format_title': 'Sélection de Format',
        'format_select': 'Sélectionner le format de sortie:',
        'format_auto': 'Auto (garder l\'original)',
        'format_default': 'Entrez votre choix (1-8, défaut: 1):',
        'format_invalid': 'Choix invalide. Entrez un nombre entre 1 et 8.',
        'format_mp4': 'MP4',
        'format_webm': 'WebM',
        'format_mkv': 'MKV',
        'format_avi': 'AVI',
        'format_mp3': 'MP3 (audio)',
        'format_m4a': 'M4A (audio)',
        'format_wav': 'WAV (audio)',
        'ffmpeg_missing_conversion': "ffmpeg introuvable : la conversion en {format} est impossible, le fichier est enregistré dans son format d'origine. Installez ffmpeg pour activer les conversions.",
        'paypal_label': 'PayPal:',
        'monero_label': 'Monero (XMR):',
        'qr_error_load': 'Impossible de charger le code QR',
        'qr_error_generate': 'Erreur lors de la génération du code QR: {error}',
        'qr_unavailable': '(Code QR non disponible : qrcode ou ImageMagick manquant)',
        'settings_title': 'Paramètres',
        'settings_language': 'Langue actuelle: {lang}',
        'settings_download_dir': 'Répertoire de téléchargement: {dir}',
        'settings_format': 'Format préféré: {format}',
        'help_title': 'Aide',
        'help_content': '''
Aide Video Downloader

1. Télécharger Videos:
   - Ajoutez une ou plusieurs URLs de vidéos (CLI: une par ligne, ligne vide pour commencer)
   - Choisissez le répertoire de téléchargement (par défaut: downloads)
   - Plateformes supportées: YouTube, Vimeo et bien d'autres

2. Qualité et Format:
   - Qualité: meilleure, pire, 1080p, 720p, 480p, 360p ou audio uniquement
   - Format: auto garde le format original, ou choisissez
     mp4, webm, mkv, avi, mp3, m4a, wav

3. Playlists:
   - Activez l'option playlist pour télécharger toutes les vidéos d'une playlist
   - Les vidéos sont enregistrées dans un dossier au nom de la playlist et numérotées
   - Avec l'option désactivée, une URL de playlist télécharge une seule vidéo

4. Historique des Téléchargements:
   - Liste les téléchargements terminés et échoués avec date, qualité et format
   - L'historique peut être effacé

5. Journaux:
   - Voir les journaux de l'application
   - Effacer les journaux

6. Langue:
   - Changer entre anglais, italien, espagnol, français et allemand

7. Mise à jour:
   - Vérifier les mises à jour de l'application

8. Sponsor:
   - Soutenez le projet avec PayPal ou Monero (code QR)

9. Paramètres:
   - Emplacement de ffmpeg, s'il n'est pas dans le PATH
   - Préférer la vidéo H.264 pour une compatibilité maximale
   - Authentification pour les sites premium : cookies du navigateur,
     fichier de cookies ou nom d'utilisateur et mot de passe (le mot de
     passe n'est jamais enregistré)
        ''',
        'usage_title': "Guide d'Utilisation",
        'usage_content': '''
1. Installation (Python 3.13 ou supérieur):
   py -3.13 -m pip install -r requirements.txt

2. Lancer l'application:
   py -3.13 main.py          (mode GUI, par défaut)
   py -3.13 main.py --cli    (mode CLI)

3. Télécharger des vidéos:
   - Sélectionnez 'Télécharger Videos' dans le menu principal
   - Choisissez la qualité: meilleure, pire, 1080p, 720p, 480p, 360p ou
     audio uniquement
   - Choisissez le format de sortie: auto (garder l'original), mp4, webm, mkv,
     avi, mp3, m4a ou wav
   - Choisissez si les playlists doivent être téléchargées en entier
   - Entrez une ou plusieurs URLs de vidéos (une par ligne)
   - Appuyez sur Entrée sur une ligne vide pour commencer le téléchargement
   - Les vidéos sont enregistrées dans le dossier 'downloads'

4. Playlists:
   - Avec l'option playlist activée, toutes les vidéos d'une URL de playlist
     sont téléchargées dans un dossier au nom de la playlist, avec des
     fichiers numérotés
   - Une vidéo qui ne peut pas être téléchargée n'arrête pas le reste de
     la playlist
   - Avec l'option désactivée, une URL de playlist télécharge une seule vidéo

5. Historique des téléchargements:
   - Chaque vidéo téléchargée ou échouée est enregistrée dans
     'data/download_history.json'
   - Consultez l'historique depuis le menu principal (CLI) ou l'onglet
     historique (GUI)
   - L'historique peut être effacé au même endroit

6. Plateformes supportées:
   - YouTube
   - Vimeo
   - Dailymotion
   - Twitch
   - Facebook
   - Instagram
   - Twitter/X
   - TikTok
   - Reddit
   - SoundCloud
   - Et bien d'autres...

7. Langues supportées:
   - Anglais
   - Italien
   - Espagnol
   - Français
   - Allemand

8. Journaux:
   - Toutes les activités sont enregistrées dans le dossier 'logs'
   - Consultez les journaux depuis le menu principal
   - Les journaux sont organisés par date

9. Mises à jour:
   - Vérifiez les mises à jour depuis le menu principal
   - La vérification porte sur la dernière version publiée sur GitHub

10. Sponsor:
   - Soutenez le projet avec PayPal ou Monero
   - La GUI affiche un code QR pour l'adresse Monero

11. Programmes externes:
   - Node.js (ou Deno) : nécessaire pour télécharger depuis YouTube
   - ffmpeg : nécessaire pour les qualités supérieures à 360p sur YouTube
     et pour toute conversion de format (winget install Gyan.FFmpeg)
   - Si ffmpeg n'est pas dans le PATH, indiquez son emplacement dans les
     paramètres

12. Sites premium et vidéos privées:
   - Choisissez la méthode d'authentification dans les paramètres
   - Cookies du navigateur : connectez-vous d'abord au site avec le
     navigateur, puis fermez-le avant de télécharger (Firefox recommandé)
   - Fichier de cookies : exportez un fichier cookies.txt (format Netscape)
   - Nom d'utilisateur et mot de passe : le mot de passe est demandé à
     chaque session et n'est jamais enregistré
        ''',
        'troubleshooting_title': 'Dépannage',
        'troubleshooting_content': '''
Problèmes courants et solutions:

1. Le téléchargement échoue:
   - Vérifiez votre connexion internet
   - Vérifiez que l'URL est correcte
   - Certaines vidéos peuvent être privées ou bloquées selon la région
   - Essayez de mettre à jour yt-dlp: py -3.13 -m pip install --upgrade yt-dlp
   - La raison de chaque échec est indiquée dans l'historique des
     téléchargements

2. YouTube: "Requested format is not available":
   - yt-dlp a besoin d'un runtime JavaScript pour lire tous les
     formats de YouTube
   - Installez Node.js (https://nodejs.org) ou Deno et redémarrez
     l'application
   - Mettez à jour yt-dlp : py -3.13 -m pip install --upgrade "yt-dlp[default]"

3. Une seule vidéo d'une playlist est téléchargée:
   - Activez l'option playlist avant de lancer le téléchargement

4. Téléchargement lent:
   - La vitesse dépend de votre connexion internet
   - Certaines plateformes limitent la vitesse de téléchargement
   - Essayez de télécharger aux heures creuses

5. Les journaux n'apparaissent pas:
   - Vérifiez que le dossier 'logs' existe
   - Assurez-vous d'avoir les droits d'écriture
   - Vérifiez le niveau de journalisation dans logger.py

6. L'historique des téléchargements est vide après une erreur:
   - Un fichier d'historique illisible est renommé en
     'download_history.json.bak' et un nouvel historique est créé

7. Le code QR Monero n'est pas affiché:
   - Le code QR nécessite le paquet qrcode et ImageMagick (utilisé par Wand)
   - Sans eux, l'adresse Monero est affichée en texte

8. Erreurs de permissions:
   - Assurez-vous d'avoir les droits d'écriture dans le répertoire de
     téléchargement
   - Essayez d'exécuter en tant qu'administrateur (Windows) ou avec sudo
     (Linux/Mac)

9. Qualité basse ou fichier non converti:
   - ffmpeg n'est pas installé ou introuvable
   - Installez-le (winget install Gyan.FFmpeg) ou indiquez son emplacement
     dans les paramètres, puis redémarrez l'application

10. Vidéos premium, privées ou soumises à une limite d'âge:
   - Configurez l'authentification dans les paramètres
   - "Could not copy Chrome cookie database" : fermez le navigateur, ou
     utilisez Firefox ou un fichier de cookies

Pour plus d'aide:
- Email: nsfr750@yandex.com
- Site web: https://www.tuxxle.org
- GitHub: https://github.com/Nsfr750
        ''',
        'about_title': 'À propos',
        'about_content': '''
Video Downloader v{}

Une application Python pour télécharger des vidéos d\'internet en utilisant yt-dlp.

© Copyright 2024-2026 Tuxxle - Tous droits réservés.

Auteur: Nsfr750
Site web: https://www.tuxxle.org
Email: nsfr750@yandex.com
GitHub: https://github.com/Nsfr750

Organisation: Tuxxle
Licence: GPLv3
        ''',
        'sponsor_title': 'Sponsor',
        'sponsor_content': '''
Soutenez le développement de Video Downloader

PayPal: https://paypal.me/3dmega

Monero: Voir le code QR dans la boîte de dialogue sponsor

Merci pour votre soutien!
        ''',
        'language_title': 'Sélection de Langue',
        'language_select': 'Sélectionner la langue:',
        'language_changed': 'Langue changée en {}',
        'update_title': 'Mise à jour',
        'update_checking': 'Vérification des mises à jour...',
        'update_available': 'Mise à jour disponible: {}',
        'update_latest': 'Vous utilisez la dernière version: {}',
        'update_error': 'Erreur lors de la vérification des mises à jour: {}',
        'log_title': 'Visionneuse de Journaux',
        'log_no_files': 'Aucun fichier journal trouvé.',
        'back': 'Retour',
        'close': 'Fermer',
        'yes': 'Oui',
        'no': 'Non',
        'confirm': 'Confirmer',
        'cancel': 'Annuler',
        'error': 'Erreur',
        'success': 'Succès',
        'warning': 'Avertissement',
        'info': 'Information',
        'enter_your_choice': 'Entrez votre choix:',
        'invalid_choice': 'Choix invalide. Veuillez réessayer.',
        'press_enter_continue': 'Appuyez sur Entrée pour continuer...',
        'ui_url_placeholder': 'Entrez l\'URL vidéo ici...',
        'ui_add_url': 'Ajouter URL',
        'ui_clear_urls': 'Effacer URLs',
        'ui_download': 'Télécharger',
        'ui_downloading': 'Téléchargement...',
        'ui_progress': 'Progression: {percent:.1f}%',
        'ui_complete': 'Terminé',
        'ui_failed': 'Échoué',
        'ui_status': 'Statut',
        'ui_url_list': 'Liste URLs',
        'ui_download_dir': 'Répertoire de Téléchargement:',
        'ui_browse': 'Parcourir',
        'ui_select_dir': 'Sélectionner Répertoire de Téléchargement',
        'ui_log_viewer': 'Visionneuse de Journaux',
        'ui_refresh_logs': 'Actualiser',
        'ui_clear_logs': 'Effacer Journaux',
        'ui_language': 'Langue:',
        'ui_sponsor': 'Sponsor',
        'ui_check_updates': 'Vérifier Mises à jour',
        'ui_no_urls_added': 'Aucune URL ajoutée.',
        'ui_download_started': 'Téléchargement démarré pour {count} URL(s)',
        'ui_download_finished': 'Téléchargement terminé',
        'ui_download_summary': 'Résumé du Téléchargement',
        'ui_successful': 'Réussis: {count}',
        'ui_failed_count': 'Échoués: {count}',
        'url_list': 'Liste URLs',
        'menu_history': 'Historique des Téléchargements',
        'playlist_question': 'Télécharger les playlists entières ?',
        'yes_no_hint': ' (o/N) : ',
        'ui_playlist': "Télécharger toute la playlist (si l'URL est une playlist)",
        'history_empty': "Aucun téléchargement dans l'historique.",
        'history_clear': "Effacer l'Historique",
        'history_clear_confirm': "Supprimer tout l'historique des téléchargements ?",
        'history_cleared': 'Historique effacé.',
        'history_col_date': 'Date',
        'history_col_title': 'Titre',
        'history_col_status': 'Statut',
        'history_col_quality': 'Qualité',
        'history_col_format': 'Format',
        'history_col_url': 'URL',
        'history_status_completed': 'Terminé',
        'history_status_failed': 'Échoué',
        'settings_download_options': 'Options de téléchargement',
        'settings_ffmpeg_location': 'Emplacement de ffmpeg (vide = chercher dans le PATH) :',
        'settings_ffmpeg_found': 'ffmpeg : trouvé',
        'settings_ffmpeg_not_found': 'ffmpeg : introuvable (conversions et hautes qualités indisponibles)',
        'settings_select_ffmpeg': "Sélectionnez l'exécutable ffmpeg",
        'settings_clear': 'Effacer',
        'settings_prefer_h264': 'Préférer la vidéo H.264 (plus compatible, max 1080p sur YouTube)',
        'settings_saved': 'Paramètres enregistrés.',
        'settings_path_default': '(PATH)',
        'settings_path_not_found': 'Fichier ou dossier introuvable : {path}',
        'settings_menu_ffmpeg': 'Emplacement de ffmpeg : {location}',
        'settings_menu_h264': 'Préférer H.264 : {value}',
        'settings_menu_auth': 'Authentification : {method}',
        'settings_enter_ffmpeg': 'Exécutable ou dossier de ffmpeg (vide = chercher dans le PATH) : ',
        'auth_title': 'Authentification (sites premium)',
        'auth_method': 'Méthode :',
        'auth_none': 'Aucune',
        'auth_browser': 'Cookies du navigateur',
        'auth_cookies_file': 'Fichier de cookies (cookies.txt)',
        'auth_password': "Nom d'utilisateur et mot de passe",
        'auth_browser_label': 'Navigateur :',
        'auth_browser_hint': 'Connectez-vous au site avec le navigateur, puis fermez-le avant de télécharger. Sous Windows, les cookies de Chrome/Edge sont souvent illisibles : Firefox est recommandé.',
        'auth_cookies_file_label': 'Fichier de cookies :',
        'auth_select_cookies': 'Sélectionnez le fichier de cookies',
        'auth_enter_cookies_file': 'Chemin du fichier de cookies (format Netscape) : ',
        'auth_username': "Nom d'utilisateur :",
        'auth_password_label': 'Mot de passe (non enregistré) :',
        'auth_password_prompt': 'Mot de passe pour {username} (non enregistré) : ',
    },
    'de': {
        'app_name': 'Video Downloader',
        'app_title': 'Video Downloader - Videos aus dem Internet herunterladen',
        'menu_title': 'Hauptmenü',
        'menu_download': 'Videos Herunterladen',
        'menu_settings': 'Einstellungen',
        'menu_help': 'Hilfe',
        'menu_about': 'Über',
        'menu_exit': 'Beenden',
        'menu_view_logs': 'Protokolle Anzeigen',
        'menu_language': 'Sprache',
        'menu_update': 'Nach Updates Suchen',
        'enter_urls': 'Video-URLs eingeben (eine pro Zeile, leere Zeile zum Beenden):',
        'downloading': 'Herunterladen: {url}',
        'download_complete': 'Download abgeschlossen: {url}',
        'download_failed': 'Download fehlgeschlagen: {url} - {error}',
        'download_progress': 'Download-Fortschritt: {percent:.1f}%',
        'no_urls': 'Keine URLs angegeben.',
        'invalid_url': 'Ungültige URL: {url}',
        'quality_title': 'Qualitätsauswahl',
        'quality_select': 'Videoqualität auswählen:',
        'quality_best': 'Beste (verfügbar)',
        'quality_worst': 'Schlechteste (niedrige Qualität)',
        'quality_1080p': '1080p',
        'quality_720p': '720p',
        'quality_480p': '480p',
        'quality_360p': '360p',
        'quality_audio': 'Nur Audio',
        'quality_default': 'Geben Sie Ihre Wahl ein (1-7, Standard: 1):',
        'quality_invalid': 'Ungültige Wahl. Geben Sie eine Zahl zwischen 1 und 7 ein.',
        'quality_1080p_label': '1080p',
        'quality_720p_label': '720p',
        'quality_480p_label': '480p',
        'quality_360p_label': '360p',
        'format_title': 'Formatauswahl',
        'format_select': 'Ausgabeformat auswählen:',
        'format_auto': 'Auto (original beibehalten)',
        'format_default': 'Geben Sie Ihre Wahl ein (1-8, Standard: 1):',
        'format_invalid': 'Ungültige Wahl. Geben Sie eine Zahl zwischen 1 und 8 ein.',
        'format_mp4': 'MP4',
        'format_webm': 'WebM',
        'format_mkv': 'MKV',
        'format_avi': 'AVI',
        'format_mp3': 'MP3 (Audio)',
        'format_m4a': 'M4A (Audio)',
        'format_wav': 'WAV (Audio)',
        'ffmpeg_missing_conversion': 'ffmpeg nicht gefunden: Die Konvertierung in {format} ist nicht möglich, die Datei wird im Originalformat gespeichert. Installieren Sie ffmpeg, um Konvertierungen zu aktivieren.',
        'paypal_label': 'PayPal:',
        'monero_label': 'Monero (XMR):',
        'qr_error_load': 'QR-Code konnte nicht geladen werden',
        'qr_error_generate': 'Fehler beim Generieren des QR-Codes: {error}',
        'qr_unavailable': '(QR-Code nicht verfügbar: qrcode oder ImageMagick fehlt)',
        'settings_title': 'Einstellungen',
        'settings_language': 'Aktuelle Sprache: {lang}',
        'settings_download_dir': 'Download-Verzeichnis: {dir}',
        'settings_format': 'Bevorzugtes Format: {format}',
        'help_title': 'Hilfe',
        'help_content': '''
Video Downloader Hilfe

1. Videos Herunterladen:
   - Fügen Sie eine oder mehrere Video-URLs hinzu (CLI: eine pro Zeile, leere Zeile zum Starten)
   - Wählen Sie das Download-Verzeichnis (Standard: downloads)
   - Unterstützte Plattformen: YouTube, Vimeo und viele mehr

2. Qualität und Format:
   - Qualität: beste, schlechteste, 1080p, 720p, 480p, 360p oder nur Audio
   - Format: Auto behält das Originalformat bei, oder wählen Sie
     mp4, webm, mkv, avi, mp3, m4a, wav

3. Playlists:
   - Aktivieren Sie die Playlist-Option, um alle Videos einer Playlist herunterzuladen
   - Die Videos werden nummeriert in einem Ordner mit dem Namen der Playlist gespeichert
   - Bei deaktivierter Option lädt eine Playlist-URL nur ein Video herunter

4. Download-Verlauf:
   - Zeigt abgeschlossene und fehlgeschlagene Downloads mit Datum, Qualität und Format
   - Der Verlauf kann gelöscht werden

5. Protokolle:
   - Anwendungsprotokolle anzeigen
   - Protokolle löschen

6. Sprache:
   - Zwischen Englisch, Italienisch, Spanisch, Französisch und Deutsch wechseln

7. Update:
   - Nach Anwendungs-Updates suchen

8. Sponsor:
   - Unterstützen Sie das Projekt mit PayPal oder Monero (QR-Code)

9. Einstellungen:
   - ffmpeg-Pfad, falls ffmpeg nicht im PATH ist
   - H.264-Video für maximale Kompatibilität bevorzugen
   - Authentifizierung für Premium-Seiten: Cookies aus dem Browser,
     Cookie-Datei oder Benutzername und Passwort (das Passwort wird nie
     gespeichert)
        ''',
        'usage_title': 'Bedienungsanleitung',
        'usage_content': '''
1. Installation (Python 3.13 oder höher):
   py -3.13 -m pip install -r requirements.txt

2. Anwendung starten:
   py -3.13 main.py          (GUI-Modus, Standard)
   py -3.13 main.py --cli    (CLI-Modus)

3. Videos herunterladen:
   - Wählen Sie 'Videos Herunterladen' im Hauptmenü
   - Wählen Sie die Qualität: beste, schlechteste, 1080p, 720p, 480p, 360p
     oder nur Audio
   - Wählen Sie das Ausgabeformat: Auto (Original beibehalten), mp4, webm,
     mkv, avi, mp3, m4a oder wav
   - Wählen Sie, ob Playlists vollständig heruntergeladen werden sollen
   - Geben Sie eine oder mehrere Video-URLs ein (eine pro Zeile)
   - Drücken Sie Enter auf einer leeren Zeile, um den Download zu starten
   - Die Videos werden im Ordner 'downloads' gespeichert

4. Playlists:
   - Bei aktivierter Playlist-Option werden alle Videos einer Playlist-URL
     nummeriert in einen Ordner mit dem Namen der Playlist heruntergeladen
   - Ein Video, das nicht heruntergeladen werden kann, stoppt den Rest der
     Playlist nicht
   - Bei deaktivierter Option lädt eine Playlist-URL nur ein Video herunter

5. Download-Verlauf:
   - Jedes heruntergeladene oder fehlgeschlagene Video wird in
     'data/download_history.json' gespeichert
   - Den Verlauf zeigen Sie im Hauptmenü (CLI) oder im Verlauf-Tab (GUI) an
   - Der Verlauf kann an derselben Stelle gelöscht werden

6. Unterstützte Plattformen:
   - YouTube
   - Vimeo
   - Dailymotion
   - Twitch
   - Facebook
   - Instagram
   - Twitter/X
   - TikTok
   - Reddit
   - SoundCloud
   - Und viele mehr...

7. Unterstützte Sprachen:
   - Englisch
   - Italienisch
   - Spanisch
   - Französisch
   - Deutsch

8. Protokolle:
   - Alle Aktivitäten werden im Ordner 'logs' protokolliert
   - Protokolle zeigen Sie im Hauptmenü an
   - Die Protokolle sind nach Datum geordnet

9. Updates:
   - Suchen Sie im Hauptmenü nach Updates
   - Geprüft wird die neueste Version auf GitHub

10. Sponsor:
   - Unterstützen Sie das Projekt mit PayPal oder Monero
   - Die GUI zeigt einen QR-Code für die Monero-Adresse

11. Externe Programme:
   - Node.js (oder Deno): erforderlich für Downloads von YouTube
   - ffmpeg: erforderlich für Qualitäten über 360p auf YouTube und für
     jede Formatkonvertierung (winget install Gyan.FFmpeg)
   - Wenn ffmpeg nicht im PATH ist, geben Sie den Pfad in den
     Einstellungen an

12. Premium-Seiten und private Videos:
   - Wählen Sie die Authentifizierungsmethode in den Einstellungen
   - Cookies aus dem Browser: Melden Sie sich zuerst im Browser bei der
     Seite an und schließen Sie ihn vor dem Download (Firefox empfohlen)
   - Cookie-Datei: Exportieren Sie eine cookies.txt (Netscape-Format)
   - Benutzername und Passwort: Das Passwort wird in jeder Sitzung
     abgefragt und nie gespeichert
        ''',
        'troubleshooting_title': 'Fehlerbehebung',
        'troubleshooting_content': '''
Häufige Probleme und Lösungen:

1. Der Download schlägt fehl:
   - Prüfen Sie Ihre Internetverbindung
   - Prüfen Sie, ob die URL korrekt ist
   - Manche Videos sind privat oder regional gesperrt
   - Aktualisieren Sie yt-dlp: py -3.13 -m pip install --upgrade yt-dlp
   - Der Grund jedes Fehlers steht im Download-Verlauf

2. YouTube: "Requested format is not available":
   - yt-dlp benötigt eine JavaScript-Laufzeit, um alle
     YouTube-Formate zu lesen
   - Installieren Sie Node.js (https://nodejs.org) oder Deno und starten
     Sie die Anwendung neu
   - Aktualisieren Sie yt-dlp: py -3.13 -m pip install --upgrade "yt-dlp[default]"

3. Nur ein Video einer Playlist wird heruntergeladen:
   - Aktivieren Sie die Playlist-Option, bevor Sie den Download starten

4. Langsamer Download:
   - Die Geschwindigkeit hängt von Ihrer Internetverbindung ab
   - Manche Plattformen begrenzen die Download-Geschwindigkeit
   - Versuchen Sie es außerhalb der Stoßzeiten

5. Protokolle erscheinen nicht:
   - Prüfen Sie, ob der Ordner 'logs' existiert
   - Stellen Sie sicher, dass Sie Schreibrechte haben
   - Prüfen Sie die Protokollstufe in logger.py

6. Der Download-Verlauf ist nach einem Fehler leer:
   - Eine unlesbare Verlaufsdatei wird in 'download_history.json.bak'
     umbenannt und ein neuer Verlauf wird begonnen

7. Der Monero-QR-Code wird nicht angezeigt:
   - Der QR-Code benötigt das Paket qrcode und ImageMagick (von Wand genutzt)
   - Ohne sie wird die Monero-Adresse als Text angezeigt

8. Berechtigungsfehler:
   - Stellen Sie sicher, dass Sie Schreibrechte im Download-Verzeichnis haben
   - Führen Sie die Anwendung als Administrator (Windows) oder mit sudo
     (Linux/Mac) aus

9. Niedrige Qualität oder Datei nicht konvertiert:
   - ffmpeg ist nicht installiert oder wird nicht gefunden
   - Installieren Sie es (winget install Gyan.FFmpeg) oder geben Sie den
     Pfad in den Einstellungen an und starten Sie die Anwendung neu

10. Premium-, private oder altersbeschränkte Videos:
   - Konfigurieren Sie die Authentifizierung in den Einstellungen
   - "Could not copy Chrome cookie database": Schließen Sie den Browser
     oder verwenden Sie Firefox oder eine Cookie-Datei

Weitere Hilfe:
- Email: nsfr750@yandex.com
- Website: https://www.tuxxle.org
- GitHub: https://github.com/Nsfr750
        ''',
        'about_title': 'Über',
        'about_content': '''
Video Downloader v{}

Eine Python-Anwendung zum Herunterladen von Videos aus dem Internet mit yt-dlp.

© Copyright 2024-2026 Tuxxle - Alle Rechte vorbehalten.

Autor: Nsfr750
Website: https://www.tuxxle.org
Email: nsfr750@yandex.com
GitHub: https://github.com/Nsfr750

Organisation: Tuxxle
Lizenz: GPLv3
        ''',
        'sponsor_title': 'Sponsor',
        'sponsor_content': '''
Unterstützen Sie die Entwicklung von Video Downloader

PayPal: https://paypal.me/3dmega

Monero: Siehe QR-Code im Sponsor-Dialog

Vielen Dank für Ihre Unterstützung!
        ''',
        'language_title': 'Sprachauswahl',
        'language_select': 'Sprache auswählen:',
        'language_changed': 'Sprache geändert zu {}',
        'update_title': 'Update',
        'update_checking': 'Suche nach Updates...',
        'update_available': 'Update verfügbar: {}',
        'update_latest': 'Sie verwenden die neueste Version: {}',
        'update_error': 'Fehler beim Suchen nach Updates: {}',
        'log_title': 'Protokoll-Anzeige',
        'log_no_files': 'Keine Protokolldateien gefunden.',
        'back': 'Zurück',
        'close': 'Schließen',
        'yes': 'Ja',
        'no': 'Nein',
        'confirm': 'Bestätigen',
        'cancel': 'Abbrechen',
        'error': 'Fehler',
        'success': 'Erfolg',
        'warning': 'Warnung',
        'info': 'Information',
        'enter_your_choice': 'Geben Sie Ihre Wahl ein:',
        'invalid_choice': 'Ungültige Wahl. Bitte versuchen Sie es erneut.',
        'press_enter_continue': 'Drücken Sie Enter zum Fortfahren...',
        'ui_url_placeholder': 'Video-URL hier eingeben...',
        'ui_add_url': 'URL Hinzufügen',
        'ui_clear_urls': 'URLs Löschen',
        'ui_download': 'Herunterladen',
        'ui_downloading': 'Herunterladen...',
        'ui_progress': 'Fortschritt: {percent:.1f}%',
        'ui_complete': 'Abgeschlossen',
        'ui_failed': 'Fehlgeschlagen',
        'ui_status': 'Status',
        'ui_url_list': 'URL-Liste',
        'ui_download_dir': 'Download-Verzeichnis:',
        'ui_browse': 'Durchsuchen',
        'ui_select_dir': 'Download-Verzeichnis Auswählen',
        'ui_log_viewer': 'Protokoll-Anzeige',
        'ui_refresh_logs': 'Aktualisieren',
        'ui_clear_logs': 'Protokolle Löschen',
        'ui_language': 'Sprache:',
        'ui_sponsor': 'Sponsor',
        'ui_check_updates': 'Nach Updates Suchen',
        'ui_no_urls_added': 'Keine URLs hinzugefügt.',
        'ui_download_started': 'Download gestartet für {count} URL(s)',
        'ui_download_finished': 'Download abgeschlossen',
        'ui_download_summary': 'Download-Zusammenfassung',
        'ui_successful': 'Erfolgreich: {count}',
        'ui_failed_count': 'Fehlgeschlagen: {count}',
        'url_list': 'URL-Liste',
        'menu_history': 'Download-Verlauf',
        'playlist_question': 'Ganze Playlists herunterladen?',
        'yes_no_hint': ' (j/N): ',
        'ui_playlist': 'Ganze Playlist herunterladen (wenn die URL eine Playlist ist)',
        'history_empty': 'Keine Downloads im Verlauf.',
        'history_clear': 'Verlauf Löschen',
        'history_clear_confirm': 'Den gesamten Download-Verlauf löschen?',
        'history_cleared': 'Verlauf gelöscht.',
        'history_col_date': 'Datum',
        'history_col_title': 'Titel',
        'history_col_status': 'Status',
        'history_col_quality': 'Qualität',
        'history_col_format': 'Format',
        'history_col_url': 'URL',
        'history_status_completed': 'Abgeschlossen',
        'history_status_failed': 'Fehlgeschlagen',
        'settings_download_options': 'Download-Optionen',
        'settings_ffmpeg_location': 'ffmpeg-Pfad (leer = im PATH suchen):',
        'settings_ffmpeg_found': 'ffmpeg: gefunden',
        'settings_ffmpeg_not_found': 'ffmpeg: nicht gefunden (Konvertierungen und hohe Qualitäten nicht verfügbar)',
        'settings_select_ffmpeg': 'ffmpeg-Programmdatei auswählen',
        'settings_clear': 'Leeren',
        'settings_prefer_h264': 'H.264-Video bevorzugen (am kompatibelsten, max. 1080p auf YouTube)',
        'settings_saved': 'Einstellungen gespeichert.',
        'settings_path_default': '(PATH)',
        'settings_path_not_found': 'Datei oder Ordner nicht gefunden: {path}',
        'settings_menu_ffmpeg': 'ffmpeg-Pfad: {location}',
        'settings_menu_h264': 'H.264 bevorzugen: {value}',
        'settings_menu_auth': 'Authentifizierung: {method}',
        'settings_enter_ffmpeg': 'ffmpeg-Programmdatei oder -Ordner (leer = im PATH suchen): ',
        'auth_title': 'Authentifizierung (Premium-Seiten)',
        'auth_method': 'Methode:',
        'auth_none': 'Keine',
        'auth_browser': 'Cookies aus dem Browser',
        'auth_cookies_file': 'Cookie-Datei (cookies.txt)',
        'auth_password': 'Benutzername und Passwort',
        'auth_browser_label': 'Browser:',
        'auth_browser_hint': 'Melden Sie sich im Browser bei der Seite an und schließen Sie ihn vor dem Download. Unter Windows sind die Cookies von Chrome/Edge oft nicht lesbar: Firefox wird empfohlen.',
        'auth_cookies_file_label': 'Cookie-Datei:',
        'auth_select_cookies': 'Cookie-Datei auswählen',
        'auth_enter_cookies_file': 'Pfad der Cookie-Datei (Netscape-Format): ',
        'auth_username': 'Benutzername:',
        'auth_password_label': 'Passwort (wird nicht gespeichert):',
        'auth_password_prompt': 'Passwort für {username} (wird nicht gespeichert): ',
    }
}
