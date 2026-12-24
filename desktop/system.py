# ============================================================
# AURIX - WINDOWS SYSTEM CONTROL
# File: desktop/system.py
# ============================================================

import os
import subprocess
import time


# ============================================================
# SYSTEM COMMAND
# ============================================================

def system_command(command):

    command = command.lower().strip()


    # ========================================================
    # SHUTDOWN
    # ========================================================

    if (
        "shutdown" in command
        or "shut down" in command
    ):

        # Safety confirmation
        print()
        print("WARNING: Shutdown requested.")

        return shutdown_computer()


    # ========================================================
    # RESTART
    # ========================================================

    if (
        "restart" in command
        or "reboot" in command
    ):

        print()
        print("WARNING: Restart requested.")

        return restart_computer()


    # ========================================================
    # SLEEP
    # ========================================================

    if "sleep" in command:

        return sleep_computer()


    # ========================================================
    # LOCK
    # ========================================================

    if "lock" in command:

        return lock_computer()


    # ========================================================
    # VOLUME UP
    # ========================================================

    if (
        "volume up" in command
        or "increase volume" in command
        or "increase the volume" in command
    ):

        return volume_up()


    # ========================================================
    # VOLUME DOWN
    # ========================================================

    if (
        "volume down" in command
        or "decrease volume" in command
        or "decrease the volume" in command
    ):

        return volume_down()


    # ========================================================
    # MUTE
    # ========================================================

    if "mute" in command:

        return mute_volume()


    # ========================================================
    # UNMUTE
    # ========================================================

    if "unmute" in command:

        return unmute_volume()


    # ========================================================
    # UNKNOWN
    # ========================================================

    return None


# ============================================================
# SHUTDOWN
# ============================================================

def shutdown_computer():

    print(
        "Computer will shutdown in 10 seconds."
    )

    subprocess.Popen(
        "shutdown /s /t 10",
        shell=True
    )

    return (
        "The computer will shut down in ten seconds."
    )


# ============================================================
# CANCEL SHUTDOWN
# ============================================================

def cancel_shutdown():

    subprocess.Popen(
        "shutdown /a",
        shell=True
    )

    return "Shutdown cancelled."


# ============================================================
# RESTART
# ============================================================

def restart_computer():

    print(
        "Computer will restart in 10 seconds."
    )

    subprocess.Popen(
        "shutdown /r /t 10",
        shell=True
    )

    return (
        "The computer will restart in ten seconds."
    )


# ============================================================
# SLEEP
# ============================================================

def sleep_computer():

    try:

        subprocess.Popen(
            [
                "powershell.exe",
                "-NoProfile",
                "-Command",
                "Add-Type -AssemblyName System.Windows.Forms; "
                "[System.Windows.Forms.Application]::SetSuspendState("
                "'Suspend', $false, $false)"
            ]
        )

        return "Putting the computer to sleep."

    except Exception as error:

        print(
            "Sleep error:",
            error
        )

        return "I could not put the computer to sleep."


# ============================================================
# LOCK COMPUTER
# ============================================================

def lock_computer():

    try:

        subprocess.Popen(
            "rundll32.exe user32.dll,LockWorkStation",
            shell=True
        )

        return "Locking the computer."

    except Exception as error:

        print(
            "Lock error:",
            error
        )

        return "I could not lock the computer."


# ============================================================
# VOLUME UP
# ============================================================

def volume_up():

    try:

        import pyautogui

        # Windows volume up key
        pyautogui.press(
            "volumeup",
            presses=5,
            interval=0.05
        )

        return "Increasing the volume."


    except Exception as error:

        print(
            "Volume error:",
            error
        )

        return "I could not change the volume."


# ============================================================
# VOLUME DOWN
# ============================================================

def volume_down():

    try:

        import pyautogui

        pyautogui.press(
            "volumedown",
            presses=5,
            interval=0.05
        )

        return "Decreasing the volume."


    except Exception as error:

        print(
            "Volume error:",
            error
        )

        return "I could not change the volume."


# ============================================================
# MUTE
# ============================================================

def mute_volume():

    try:

        import pyautogui

        pyautogui.press("volumemute")

        return "Muting the volume."


    except Exception as error:

        print(
            "Mute error:",
            error
        )

        return "I could not mute the volume."


# ============================================================
# UNMUTE
# ============================================================

def unmute_volume():

    try:

        import pyautogui

        pyautogui.press("volumemute")

        return "Unmuting the volume."


    except Exception as error:

        print(
            "Unmute error:",
            error
        )

        return "I could not unmute the volume."