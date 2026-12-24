# ============================================================
# AURIX - DESKTOP APPLICATION CONTROL
# File: desktop/apps.py
# ============================================================

import os
import subprocess


# ============================================================
# APPLICATION PATHS
# ============================================================

APPLICATIONS = {

    # -------------------------
    # Windows Applications
    # -------------------------

    "notepad": "notepad.exe",

    "calculator": "calc.exe",

    "calc": "calc.exe",

    "paint": "mspaint.exe",

    "file explorer": "explorer.exe",

    "explorer": "explorer.exe",

    "task manager": "taskmgr.exe",

    "command prompt": "cmd.exe",

    "cmd": "cmd.exe",

    "powershell": "powershell.exe",

    "settings": "ms-settings:",

    # -------------------------
    # Browsers
    # -------------------------

    "chrome": "chrome",

    "google chrome": "chrome",

    "edge": "msedge",

    "microsoft edge": "msedge",

    "firefox": "firefox",

    # -------------------------
    # Common Apps
    # -------------------------

    "vscode": "code",

    "vs code": "code",

    "visual studio code": "code",

    "spotify": "spotify",

    "discord": "discord"
}


# ============================================================
# OPEN APPLICATION
# ============================================================

def open_app(command):

    if not command:
        return "I could not identify that application."

    command = str(command).lower().strip()

    # ========================================================
    # REMOVE COMMON WORDS
    # ========================================================

    command = command.replace("please", "")
    command = command.replace("aurix", "")
    command = command.replace("jarvis", "")

    command = command.strip()

    # ========================================================
    # FIND APPLICATION
    # ========================================================

    selected_app = None

    for name in APPLICATIONS:

        if name in command:

            selected_app = name
            break

    if selected_app is None:

        return "I could not identify that application."

    program = APPLICATIONS[selected_app]

    # ========================================================
    # OPEN APPLICATION
    # ========================================================

    try:

        # ----------------------------------------------------
        # Windows URI
        # ----------------------------------------------------

        if program.endswith(":"):

            os.startfile(program)

        # ----------------------------------------------------
        # Chrome
        # ----------------------------------------------------

        elif program == "chrome":

            subprocess.Popen(
                ["cmd", "/c", "start", "", "chrome"],
                shell=False
            )

        # ----------------------------------------------------
        # Microsoft Edge
        # ----------------------------------------------------

        elif program == "msedge":

            subprocess.Popen(
                ["cmd", "/c", "start", "", "msedge"],
                shell=False
            )

        # ----------------------------------------------------
        # Firefox
        # ----------------------------------------------------

        elif program == "firefox":

            subprocess.Popen(
                ["cmd", "/c", "start", "", "firefox"],
                shell=False
            )

        # ----------------------------------------------------
        # VS Code
        # ----------------------------------------------------

        elif program == "code":

            subprocess.Popen(
                ["cmd", "/c", "start", "", "code"],
                shell=False
            )

        # ----------------------------------------------------
        # Spotify
        # ----------------------------------------------------

        elif program == "spotify":

            subprocess.Popen(
                ["cmd", "/c", "start", "", "spotify"],
                shell=False
            )

        # ----------------------------------------------------
        # Discord
        # ----------------------------------------------------

        elif program == "discord":

            subprocess.Popen(
                ["cmd", "/c", "start", "", "discord"],
                shell=False
            )

        # ----------------------------------------------------
        # Normal Windows applications
        # ----------------------------------------------------

        else:

            subprocess.Popen(
                program,
                shell=True
            )

        print(
            f"Opened application: {selected_app}"
        )

        return f"Opening {selected_app}."

    except Exception as error:

        print()
        print("Application error:", error)
        print()

        return (
            f"I could not open {selected_app}."
        )


# ============================================================
# AURIX APPLICATION COMMAND
# ============================================================

def app_command(command):

    """
    Main application command function used by aurix.py.
    """

    return open_app(command)


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    print(open_app("open notepad"))
