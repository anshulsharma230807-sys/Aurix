# ============================================================
# AURIX - KEYBOARD CONTROL
# File: desktop/keyboard.py
# ============================================================

import time
import pyautogui


# ============================================================
# KEYBOARD COMMAND
# ============================================================

def keyboard_command(command):

    command = command.lower().strip()


    # ========================================================
    # TYPE
    # ========================================================

    if command.startswith("type "):

        text = command[5:]

        return type_text(text)


    if command.startswith("write "):

        text = command[6:]

        return type_text(text)


    # ========================================================
    # PRESS ENTER
    # ========================================================

    if (
        command == "enter"
        or "press enter" in command
    ):

        pyautogui.press("enter")

        return "Pressed enter."


    # ========================================================
    # BACKSPACE
    # ========================================================

    if (
        command == "backspace"
        or "press backspace" in command
    ):

        pyautogui.press("backspace")

        return "Pressed backspace."


    # ========================================================
    # TAB
    # ========================================================

    if (
        command == "tab"
        or "press tab" in command
    ):

        pyautogui.press("tab")

        return "Pressed tab."


    # ========================================================
    # ESCAPE
    # ========================================================

    if (
        command == "escape"
        or command == "esc"
        or "press escape" in command
    ):

        pyautogui.press("esc")

        return "Pressed escape."


    # ========================================================
    # SPACE
    # ========================================================

    if (
        command == "space"
        or "press space" in command
    ):

        pyautogui.press("space")

        return "Pressed space."


    # ========================================================
    # DELETE
    # ========================================================

    if (
        command == "delete"
        or "press delete" in command
    ):

        pyautogui.press("delete")

        return "Pressed delete."


    # ========================================================
    # COPY
    # ========================================================

    if command == "copy":

        pyautogui.hotkey(
            "ctrl",
            "c"
        )

        return "Copied."


    # ========================================================
    # PASTE
    # ========================================================

    if command == "paste":

        pyautogui.hotkey(
            "ctrl",
            "v"
        )

        return "Pasted."


    # ========================================================
    # SELECT ALL
    # ========================================================

    if (
        command == "select all"
        or "select everything" in command
    ):

        pyautogui.hotkey(
            "ctrl",
            "a"
        )

        return "Selected everything."


    # ========================================================
    # SAVE
    # ========================================================

    if command == "save":

        pyautogui.hotkey(
            "ctrl",
            "s"
        )

        return "Saved."


    # ========================================================
    # UNDO
    # ========================================================

    if command == "undo":

        pyautogui.hotkey(
            "ctrl",
            "z"
        )

        return "Undo complete."


    # ========================================================
    # REDO
    # ========================================================

    if command == "redo":

        pyautogui.hotkey(
            "ctrl",
            "y"
        )

        return "Redo complete."


    # ========================================================
    # CLOSE WINDOW
    # ========================================================

    if (
        command == "close window"
        or command == "close this window"
    ):

        pyautogui.hotkey(
            "alt",
            "f4"
        )

        return "Closing the window."


    # ========================================================
    # MINIMIZE WINDOW
    # ========================================================

    if "minimize window" in command:

        pyautogui.hotkey(
            "alt",
            "space"
        )

        time.sleep(0.2)

        pyautogui.press("n")

        return "Minimizing the window."


    # ========================================================
    # UNKNOWN
    # ========================================================

    return None


# ============================================================
# TYPE TEXT
# ============================================================

def type_text(text):

    if not text:

        return "There is nothing to type."


    try:

        pyautogui.write(
            text,
            interval=0.02
        )

        print(
            "Typed:",
            text
        )

        return f"I typed {text}."


    except Exception as error:

        print(
            "Typing error:",
            error
        )

        return "I could not type that."