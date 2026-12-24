import os
import sys

from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLineEdit,
    QListWidget,
    QMessageBox
)


# ============================================================
# FILE EXPLORER WINDOW
# ============================================================

class FileExplorer(QMainWindow):

    def __init__(self):

        super().__init__()

        self.setWindowTitle(
            "AURIX File Explorer"
        )

        self.resize(1000, 650)

        # ====================================================
        # CENTRAL WIDGET
        # ====================================================

        central = QWidget()

        self.setCentralWidget(central)

        main_layout = QVBoxLayout(
            central
        )

        # ====================================================
        # TOP NAVIGATION BAR
        # ====================================================

        top_bar = QHBoxLayout()

        self.back_button = QPushButton(
            "←"
        )

        self.forward_button = QPushButton(
            "→"
        )

        self.up_button = QPushButton(
            "↑"
        )

        self.refresh_button = QPushButton(
            "⟳"
        )

        self.path_bar = QLineEdit()

        self.path_bar.setPlaceholderText(
            "Enter folder path..."
        )

        top_bar.addWidget(
            self.back_button
        )

        top_bar.addWidget(
            self.forward_button
        )

        top_bar.addWidget(
            self.up_button
        )

        top_bar.addWidget(
            self.refresh_button
        )

        top_bar.addWidget(
            self.path_bar
        )

        main_layout.addLayout(
            top_bar
        )

        # ====================================================
        # FILE LIST
        # ====================================================

        self.file_list = QListWidget()

        main_layout.addWidget(
            self.file_list
        )

        # ====================================================
        # PATH AND HISTORY
        # ====================================================

        self.current_path = os.path.expanduser(
            "~"
        )

        self.history = []

        self.history_index = -1

        # ====================================================
        # BUTTON EVENTS
        # ====================================================

        self.back_button.clicked.connect(
            self.go_back
        )

        self.forward_button.clicked.connect(
            self.go_forward
        )

        self.up_button.clicked.connect(
            self.go_up
        )

        self.refresh_button.clicked.connect(
            self.refresh
        )

        self.path_bar.returnPressed.connect(
            self.open_path
        )

        self.file_list.itemDoubleClicked.connect(
            self.item_double_clicked
        )

        # ====================================================
        # LOAD HOME DIRECTORY
        # ====================================================

        self.load_directory(
            self.current_path
        )

    # ========================================================
    # LOAD DIRECTORY
    # ========================================================

    def load_directory(
        self,
        path,
        save_history=True
    ):

        path = os.path.abspath(
            os.path.expanduser(path)
        )

        if not os.path.isdir(path):

            QMessageBox.warning(
                self,
                "Error",
                "Folder does not exist."
            )

            return False

        # ----------------------------------------------------
        # SAVE HISTORY
        # ----------------------------------------------------

        if save_history:

            # Remove forward history
            if (
                self.history_index >= 0
                and self.history_index < len(self.history) - 1
            ):

                self.history = self.history[
                    :self.history_index + 1
                ]

            if (
                not self.history
                or self.history[-1] != path
            ):

                self.history.append(
                    path
                )

                self.history_index = (
                    len(self.history) - 1
                )

        # ----------------------------------------------------
        # UPDATE CURRENT PATH
        # ----------------------------------------------------

        self.current_path = path

        self.path_bar.setText(
            path
        )

        self.file_list.clear()

        # ----------------------------------------------------
        # LOAD FILES
        # ----------------------------------------------------

        try:

            entries = sorted(
                os.listdir(path),
                key=lambda item: item.lower()
            )

            for entry in entries:

                full_path = os.path.join(
                    path,
                    entry
                )

                if os.path.isdir(full_path):

                    display_name = (
                        "📁 " + entry
                    )

                else:

                    display_name = (
                        "📄 " + entry
                    )

                self.file_list.addItem(
                    display_name
                )

        except PermissionError:

            QMessageBox.warning(
                self,
                "Permission Denied",
                "You do not have permission "
                "to access this folder."
            )

            return False

        except Exception as error:

            QMessageBox.warning(
                self,
                "Error",
                str(error)
            )

            return False

        return True

    # ========================================================
    # OPEN PATH
    # ========================================================

    def open_path(self):

        path = self.path_bar.text().strip()

        if not path:

            return

        self.load_directory(
            path
        )

    # ========================================================
    # DOUBLE CLICK FILE/FOLDER
    # ========================================================

    def item_double_clicked(
        self,
        item
    ):

        name = item.text()

        # ----------------------------------------------------
        # Remove icon
        # ----------------------------------------------------

        if name.startswith("📁 "):

            name = name[2:]

        elif name.startswith("📄 "):

            name = name[2:]

        # ----------------------------------------------------
        # Create full path
        # ----------------------------------------------------

        full_path = os.path.join(
            self.current_path,
            name
        )

        # ----------------------------------------------------
        # OPEN DIRECTORY
        # ----------------------------------------------------

        if os.path.isdir(full_path):

            self.load_directory(
                full_path
            )

        # ----------------------------------------------------
        # OPEN FILE
        # ----------------------------------------------------

        elif os.path.isfile(full_path):

            try:

                os.startfile(
                    full_path
                )

            except Exception as error:

                QMessageBox.warning(
                    self,
                    "Error",
                    str(error)
                )

    # ========================================================
    # GO BACK
    # ========================================================

    def go_back(self):

        if self.history_index > 0:

            self.history_index -= 1

            path = self.history[
                self.history_index
            ]

            self.load_directory(
                path,
                save_history=False
            )

    # ========================================================
    # GO FORWARD
    # ========================================================

    def go_forward(self):

        if (
            self.history_index
            < len(self.history) - 1
        ):

            self.history_index += 1

            path = self.history[
                self.history_index
            ]

            self.load_directory(
                path,
                save_history=False
            )

    # ========================================================
    # GO UP
    # ========================================================

    def go_up(self):

        parent = os.path.dirname(
            self.current_path
        )

        if parent and parent != self.current_path:

            self.load_directory(
                parent
            )

    # ========================================================
    # REFRESH
    # ========================================================

    def refresh(self):

        self.load_directory(
            self.current_path,
            save_history=False
        )


# ============================================================
# GLOBAL EXPLORER WINDOW
# ============================================================

_explorer_window = None


# ============================================================
# START FILE EXPLORER
# ============================================================

def start_file_explorer():

    global _explorer_window

    app = QApplication.instance()

    if app is None:

        app = QApplication(
            sys.argv
        )

    # If explorer is already open,
    # bring it to the front.

    if _explorer_window is not None:

        try:

            if _explorer_window.isVisible():

                _explorer_window.raise_()
                _explorer_window.activateWindow()

                return _explorer_window

        except RuntimeError:

            _explorer_window = None

    # Create new explorer

    _explorer_window = FileExplorer()

    _explorer_window.show()

    return _explorer_window


# ============================================================
# FILE COMMAND
# ============================================================

def file_command(command):

    """
    Handle file-related commands from AURIX.

    Supported commands:

        open file explorer
        open explorer
        file explorer
        open aurix file explorer
    """

    if not command:

        return None

    command = command.lower().strip()

    # --------------------------------------------------------
    # OPEN FILE EXPLORER
    # --------------------------------------------------------

    if (
        command == "open file explorer"
        or command == "open explorer"
        or command == "file explorer"
        or command == "open files"
        or command == "open file manager"
    ):

        start_file_explorer()

        return "File Explorer opened."

    # --------------------------------------------------------
    # OPEN AURIX FILE EXPLORER
    # --------------------------------------------------------

    if (
        "jarvis file explorer" in command
    ):

        start_file_explorer()

        return "AURIX File Explorer opened."

    # --------------------------------------------------------
    # UNKNOWN COMMAND
    # --------------------------------------------------------

    return None


# ============================================================
# RUN DIRECTLY
# ============================================================

if __name__ == "__main__":

    app = QApplication(
        sys.argv
    )

    window = FileExplorer()

    window.show()

    sys.exit(
        app.exec()
    )