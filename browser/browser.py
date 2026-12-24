# ============================================================
# AURIX - CUSTOM BROWSER
# File: browser/browser.py
# ============================================================

import sys
import os
import subprocess

from PyQt6.QtCore import QUrl
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLineEdit,
    QPushButton,
    QTabWidget
)

from PyQt6.QtWebEngineWidgets import QWebEngineView

from .search import create_url


# ============================================================
# HOME PAGE
# ============================================================

HOME_URL = "https://www.google.com"


# ============================================================
# BROWSER TAB
# ============================================================

class BrowserTab(QWidget):

    def __init__(self, url=HOME_URL):

        super().__init__()

        layout = QVBoxLayout(self)

        self.webview = QWebEngineView()

        layout.addWidget(self.webview)

        self.webview.setUrl(
            QUrl(url)
        )


# ============================================================
# AURIX BROWSER
# ============================================================

class AurixBrowser(QMainWindow):

    def __init__(self, start_url=HOME_URL):

        super().__init__()

        self.setWindowTitle(
            "AURIX Browser"
        )

        self.resize(
            1400,
            850
        )

        # ====================================================
        # CENTRAL WIDGET
        # ====================================================

        central = QWidget()

        self.setCentralWidget(
            central
        )

        main_layout = QVBoxLayout(
            central
        )

        # ====================================================
        # NAVIGATION BAR
        # ====================================================

        navigation = QHBoxLayout()

        self.back_button = QPushButton("←")

        self.forward_button = QPushButton("→")

        self.reload_button = QPushButton("⟳")

        self.home_button = QPushButton("⌂")

        self.url_bar = QLineEdit()

        self.url_bar.setPlaceholderText(
            "Search Google or enter website..."
        )

        navigation.addWidget(
            self.back_button
        )

        navigation.addWidget(
            self.forward_button
        )

        navigation.addWidget(
            self.reload_button
        )

        navigation.addWidget(
            self.home_button
        )

        navigation.addWidget(
            self.url_bar
        )

        main_layout.addLayout(
            navigation
        )

        # ====================================================
        # TABS
        # ====================================================

        self.tabs = QTabWidget()

        self.tabs.setTabsClosable(
            True
        )

        self.tabs.currentChanged.connect(
            self.tab_changed
        )

        self.tabs.tabCloseRequested.connect(
            self.close_tab
        )

        main_layout.addWidget(
            self.tabs
        )

        # ====================================================
        # BUTTON CONNECTIONS
        # ====================================================

        self.back_button.clicked.connect(
            self.go_back
        )

        self.forward_button.clicked.connect(
            self.go_forward
        )

        self.reload_button.clicked.connect(
            self.reload
        )

        self.home_button.clicked.connect(
            self.go_home
        )

        self.url_bar.returnPressed.connect(
            self.navigate
        )

        # ====================================================
        # FIRST TAB
        # ====================================================

        self.add_tab(
            start_url,
            "AURIX"
        )

    # ========================================================
    # ADD TAB
    # ========================================================

    def add_tab(
        self,
        url=HOME_URL,
        title="New Tab"
    ):

        tab = BrowserTab(url)

        index = self.tabs.addTab(
            tab,
            title
        )

        self.tabs.setCurrentIndex(
            index
        )

        tab.webview.titleChanged.connect(
            lambda title,
            browser=tab.webview:
            self.update_title(
                browser,
                title
            )
        )

        tab.webview.urlChanged.connect(
            lambda url,
            browser=tab.webview:
            self.update_url(
                browser,
                url
            )
        )

    # ========================================================
    # CURRENT TAB
    # ========================================================

    def current_browser(self):

        tab = self.tabs.currentWidget()

        if tab:

            return tab.webview

        return None

    # ========================================================
    # NAVIGATE
    # ========================================================

    def navigate(self):

        text = self.url_bar.text().strip()

        if not text:
            return

        url = create_url(text)

        browser = self.current_browser()

        if browser:

            browser.setUrl(
                QUrl(url)
            )

    # ========================================================
    # BACK
    # ========================================================

    def go_back(self):

        browser = self.current_browser()

        if browser:

            browser.back()

    # ========================================================
    # FORWARD
    # ========================================================

    def go_forward(self):

        browser = self.current_browser()

        if browser:

            browser.forward()

    # ========================================================
    # RELOAD
    # ========================================================

    def reload(self):

        browser = self.current_browser()

        if browser:

            browser.reload()

    # ========================================================
    # HOME
    # ========================================================

    def go_home(self):

        browser = self.current_browser()

        if browser:

            browser.setUrl(
                QUrl(HOME_URL)
            )

    # ========================================================
    # UPDATE URL
    # ========================================================

    def update_url(
        self,
        browser,
        url
    ):

        if browser == self.current_browser():

            self.url_bar.setText(
                url.toString()
            )

            self.url_bar.setCursorPosition(
                0
            )

    # ========================================================
    # UPDATE TAB TITLE
    # ========================================================

    def update_title(
        self,
        browser,
        title
    ):

        for i in range(
            self.tabs.count()
        ):

            tab = self.tabs.widget(i)

            if (
                tab
                and tab.webview == browser
            ):

                if not title:

                    title = "New Tab"

                if len(title) > 25:

                    title = (
                        title[:25]
                        + "..."
                    )

                self.tabs.setTabText(
                    i,
                    title
                )

                break

    # ========================================================
    # TAB CHANGED
    # ========================================================

    def tab_changed(
        self,
        index
    ):

        browser = self.current_browser()

        if browser:

            self.url_bar.setText(
                browser.url().toString()
            )

    # ========================================================
    # CLOSE TAB
    # ========================================================

    def close_tab(
        self,
        index
    ):

        if self.tabs.count() <= 1:

            return

        widget = self.tabs.widget(
            index
        )

        self.tabs.removeTab(
            index
        )

        if widget:

            widget.deleteLater()


# ============================================================
# RUN AURIX BROWSER PROCESS
# ============================================================

def run_browser(url=HOME_URL):

    app = QApplication(
        sys.argv
    )

    window = AurixBrowser(
        url
    )

    window.show()

    sys.exit(
        app.exec()
    )


# ============================================================
# BROWSER COMMAND
# ============================================================

def browser_command(command):

    if not command:

        return None

    command = str(
        command
    ).lower().strip()

    url = None

    # ========================================================
    # SEARCH
    # ========================================================

    if command.startswith(
        "search "
    ):

        text = command[
            len("search "):
        ].strip()

        if text:

            url = create_url(
                text
            )

    # ========================================================
    # OPEN
    # ========================================================

    elif command.startswith(
        "open "
    ):

        website = command[
            len("open "):
        ].strip()

        if website:

            url = create_url(
                website
            )

    # ========================================================
    # GO TO
    # ========================================================

    elif command.startswith(
        "go to "
    ):

        website = command[
            len("go to "):
        ].strip()

        if website:

            url = create_url(
                website
            )

    # ========================================================
    # YOUTUBE
    # ========================================================

    elif (
        "youtube" in command
    ):

        url = (
            "https://www.youtube.com"
        )

    # ========================================================
    # NOTHING FOUND
    # ========================================================

    if not url:

        return None

    # ========================================================
    # START A SEPARATE BROWSER PROCESS
    # ========================================================

    try:

        project_root = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )

        subprocess.Popen(
            [
                sys.executable,
                "-m",
                "browser.browser",
                url
            ],
            cwd=project_root,
            creationflags=(
                subprocess.CREATE_NEW_PROCESS_GROUP
            )
            if sys.platform == "win32"
            else 0
        )

        return (
            "Opening the website."
        )

    except Exception as error:

        print(
            "Browser process error:",
            error
        )

        return (
            "I could not open the browser."
        )


# ============================================================
# DIRECT EXECUTION
# ============================================================

if __name__ == "__main__":

    url = HOME_URL

    if len(sys.argv) > 1:

        url = sys.argv[1]

    run_browser(
        url
    )