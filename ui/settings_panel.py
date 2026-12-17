"""Download settings panel for the Video Downloader GUI.

This module provides the widgets editing the persistent download settings:
ffmpeg location, H.264 preference and authentication for premium sites.
Every change is saved immediately, except the password, which is kept in
memory for the current session only.
"""

from typing import Optional

from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QFileDialog,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from download_core import ffmpeg_available
from lang import _
from settings import (
    AUTH_BROWSER,
    AUTH_COOKIES_FILE,
    AUTH_METHOD_KEYS,
    AUTH_METHODS,
    AUTH_PASSWORD,
    COOKIE_BROWSERS,
    get_settings,
    save_settings,
)

# Colors of the ffmpeg status label
FOUND_COLOR = "#5cb85c"
NOT_FOUND_COLOR = "#f0ad4e"


class SettingsPanel(QWidget):
    """Widget editing the download and authentication settings."""

    def __init__(self, parent: Optional[QWidget] = None):
        """Initialize the panel with the current settings.

        Args:
            parent: Parent widget
        """
        super().__init__(parent)
        self.settings = get_settings()
        self._build_download_group()
        self._build_auth_group()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.download_group)
        layout.addWidget(self.auth_group)

        self.retranslate()

    def _build_download_group(self) -> None:
        """Create the ffmpeg location and H.264 preference widgets."""
        self.download_group = QGroupBox()
        layout = QVBoxLayout(self.download_group)

        self.ffmpeg_label = QLabel()
        self.ffmpeg_label.setWordWrap(True)
        layout.addWidget(self.ffmpeg_label)

        row = QHBoxLayout()
        self.ffmpeg_edit = QLineEdit(self.settings.ffmpeg_location)
        self.ffmpeg_edit.setPlaceholderText("ffmpeg")
        self.ffmpeg_edit.editingFinished.connect(self._on_ffmpeg_edited)
        row.addWidget(self.ffmpeg_edit)
        self.ffmpeg_browse_button = QPushButton()
        self.ffmpeg_browse_button.clicked.connect(self._browse_ffmpeg)
        row.addWidget(self.ffmpeg_browse_button)
        self.ffmpeg_clear_button = QPushButton()
        self.ffmpeg_clear_button.clicked.connect(self._clear_ffmpeg)
        row.addWidget(self.ffmpeg_clear_button)
        layout.addLayout(row)

        self.ffmpeg_status = QLabel()
        self.ffmpeg_status.setWordWrap(True)
        layout.addWidget(self.ffmpeg_status)

        self.h264_checkbox = QCheckBox()
        self.h264_checkbox.setChecked(self.settings.prefer_h264)
        self.h264_checkbox.toggled.connect(self._on_h264_toggled)
        layout.addWidget(self.h264_checkbox)

    def _build_auth_group(self) -> None:
        """Create the authentication widgets, shown according to the method."""
        self.auth_group = QGroupBox()
        form = QFormLayout(self.auth_group)

        self.auth_method_label = QLabel()
        self.auth_method_combo = QComboBox()
        for method in AUTH_METHODS:
            self.auth_method_combo.addItem(method, method)
        self.auth_method_combo.setCurrentIndex(
            self.auth_method_combo.findData(self.settings.auth_method)
        )
        self.auth_method_combo.currentIndexChanged.connect(self._on_method_changed)
        form.addRow(self.auth_method_label, self.auth_method_combo)

        self.browser_label = QLabel()
        self.browser_combo = QComboBox()
        for browser in COOKIE_BROWSERS:
            self.browser_combo.addItem(browser.capitalize(), browser)
        self.browser_combo.setCurrentIndex(
            self.browser_combo.findData(self.settings.cookies_browser)
        )
        self.browser_combo.currentIndexChanged.connect(self._on_browser_changed)
        form.addRow(self.browser_label, self.browser_combo)

        self.browser_hint = QLabel()
        self.browser_hint.setWordWrap(True)
        self.browser_hint.setStyleSheet("color: #aaaaaa;")
        form.addRow(self.browser_hint)

        self.cookies_label = QLabel()
        self.cookies_widget = QWidget()
        cookies_row = QHBoxLayout(self.cookies_widget)
        cookies_row.setContentsMargins(0, 0, 0, 0)
        self.cookies_edit = QLineEdit(self.settings.cookies_file)
        self.cookies_edit.setPlaceholderText("cookies.txt")
        self.cookies_edit.editingFinished.connect(self._on_cookies_edited)
        cookies_row.addWidget(self.cookies_edit)
        self.cookies_browse_button = QPushButton()
        self.cookies_browse_button.clicked.connect(self._browse_cookies)
        cookies_row.addWidget(self.cookies_browse_button)
        form.addRow(self.cookies_label, self.cookies_widget)

        self.username_label = QLabel()
        self.username_edit = QLineEdit(self.settings.username)
        self.username_edit.editingFinished.connect(self._on_username_edited)
        form.addRow(self.username_label, self.username_edit)

        self.password_label = QLabel()
        self.password_edit = QLineEdit(self.settings.password)
        self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_edit.textChanged.connect(self._on_password_changed)
        form.addRow(self.password_label, self.password_edit)

        self._form = form
        self._update_auth_visibility()

    def retranslate(self) -> None:
        """Update every text with the current language."""
        self.download_group.setTitle(_("settings_download_options"))
        self.ffmpeg_label.setText(_("settings_ffmpeg_location"))
        self.ffmpeg_browse_button.setText(_("ui_browse"))
        self.ffmpeg_clear_button.setText(_("settings_clear"))
        self.h264_checkbox.setText(_("settings_prefer_h264"))
        self._update_ffmpeg_status()

        self.auth_group.setTitle(_("auth_title"))
        self.auth_method_label.setText(_("auth_method"))
        for index in range(self.auth_method_combo.count()):
            method = self.auth_method_combo.itemData(index)
            self.auth_method_combo.setItemText(index, _(AUTH_METHOD_KEYS[method]))
        self.browser_label.setText(_("auth_browser_label"))
        self.browser_hint.setText(_("auth_browser_hint"))
        self.cookies_label.setText(_("auth_cookies_file_label"))
        self.cookies_browse_button.setText(_("ui_browse"))
        self.username_label.setText(_("auth_username"))
        self.password_label.setText(_("auth_password_label"))

    def set_password(self, password: str) -> None:
        """Set the session password (e.g. after asking it before a download).

        Args:
            password: Password to keep in memory
        """
        self.password_edit.setText(password)

    def _update_ffmpeg_status(self) -> None:
        """Show whether ffmpeg is found with the current location."""
        found = ffmpeg_available(self.settings.ffmpeg_location)
        key = "settings_ffmpeg_found" if found else "settings_ffmpeg_not_found"
        color = FOUND_COLOR if found else NOT_FOUND_COLOR
        self.ffmpeg_status.setText(_(key))
        self.ffmpeg_status.setStyleSheet(f"color: {color};")

    def _update_auth_visibility(self) -> None:
        """Show only the rows used by the selected authentication method."""
        method = self.settings.auth_method
        rows = {
            AUTH_BROWSER: (self.browser_combo, self.browser_hint),
            AUTH_COOKIES_FILE: (self.cookies_widget,),
            AUTH_PASSWORD: (self.username_edit, self.password_edit),
        }
        for row_method, widgets in rows.items():
            for widget in widgets:
                self._form.setRowVisible(widget, row_method == method)

    def _set_ffmpeg_location(self, location: str) -> None:
        """Store a new ffmpeg location and refresh the status.

        Args:
            location: ffmpeg executable or folder, empty to search the PATH
        """
        self.settings.ffmpeg_location = location.strip()
        self.ffmpeg_edit.setText(self.settings.ffmpeg_location)
        save_settings()
        self._update_ffmpeg_status()

    def _on_ffmpeg_edited(self) -> None:
        """Save the ffmpeg location typed by the user."""
        if self.ffmpeg_edit.text().strip() != self.settings.ffmpeg_location:
            self._set_ffmpeg_location(self.ffmpeg_edit.text())

    def _browse_ffmpeg(self) -> None:
        """Choose the ffmpeg executable with a file dialog."""
        path, _filter = QFileDialog.getOpenFileName(
            self,
            _("settings_select_ffmpeg"),
            self.settings.ffmpeg_location,
            "ffmpeg (ffmpeg ffmpeg.exe);;*",
        )
        if path:
            self._set_ffmpeg_location(path)

    def _clear_ffmpeg(self) -> None:
        """Go back to searching ffmpeg in the PATH."""
        self._set_ffmpeg_location("")

    def _on_h264_toggled(self, checked: bool) -> None:
        """Save the H.264 preference.

        Args:
            checked: Whether H.264 video must be preferred
        """
        self.settings.prefer_h264 = checked
        save_settings()

    def _on_method_changed(self, index: int) -> None:
        """Save the authentication method and show its rows.

        Args:
            index: Index of the selected method
        """
        self.settings.auth_method = self.auth_method_combo.itemData(index)
        save_settings()
        self._update_auth_visibility()

    def _on_browser_changed(self, index: int) -> None:
        """Save the browser the cookies are read from.

        Args:
            index: Index of the selected browser
        """
        self.settings.cookies_browser = self.browser_combo.itemData(index)
        save_settings()

    def _on_cookies_edited(self) -> None:
        """Save the cookies file typed by the user."""
        self.settings.cookies_file = self.cookies_edit.text().strip()
        save_settings()

    def _browse_cookies(self) -> None:
        """Choose the cookies file with a file dialog."""
        path, _filter = QFileDialog.getOpenFileName(
            self,
            _("auth_select_cookies"),
            self.settings.cookies_file,
            "cookies (*.txt);;*",
        )
        if path:
            self.cookies_edit.setText(path)
            self._on_cookies_edited()

    def _on_username_edited(self) -> None:
        """Save the username typed by the user."""
        self.settings.username = self.username_edit.text().strip()
        save_settings()

    def _on_password_changed(self, text: str) -> None:
        """Keep the password in memory only (never saved).

        Args:
            text: Password typed by the user
        """
        self.settings.password = text
