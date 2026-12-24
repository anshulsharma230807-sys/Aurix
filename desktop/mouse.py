# ============================================================
# AURIX - MOUSE CONTROL
# File: desktop/mouse.py
# ============================================================

import pyautogui


# ============================================================
# MOUSE COMMAND
# ============================================================

def mouse_command(command):

    command = command.lower().strip()


    # ========================================================
    # MOVE MOUSE
    # ========================================================

    if (
        "move mouse" in command
        or "move the mouse" in command
    ):

        return move_mouse()


    # ========================================================
    # DOUBLE CLICK
    # ========================================================

    if (
        "double click" in command
        or "double-click" in command
    ):

        pyautogui.doubleClick()

        return "Double clicked."


    # ========================================================
    # RIGHT CLICK
    # ========================================================

    if (
        "right click" in command
        or "right-click" in command
    ):

        pyautogui.rightClick()

        return "Right clicked."


    # ========================================================
    # LEFT CLICK
    # ========================================================

    if (
        "left click" in command
        or command == "click"
        or command == "click it"
    ):

        pyautogui.click()

        return "Clicked."


    # ========================================================
    # SCROLL UP
    # ========================================================

    if (
        "scroll up" in command
        or "scroll upward" in command
        or "scroll up the page" in command
    ):

        pyautogui.scroll(5)

        return "Scrolling up."


    # ========================================================
    # SCROLL DOWN
    # ========================================================

    if (
        "scroll down" in command
        or "scroll downward" in command
        or "scroll down the page" in command
    ):

        pyautogui.scroll(-5)

        return "Scrolling down."


    # ========================================================
    # GET MOUSE POSITION
    # ========================================================

    if (
        "mouse position" in command
        or "where is the mouse" in command
    ):

        position = pyautogui.position()

        print(
            "Mouse position:",
            position
        )

        return (
            f"The mouse is at "
            f"{position.x}, {position.y}."
        )


    return None


# ============================================================
# MOVE MOUSE
# ============================================================

def move_mouse():

    try:

        screen_width, screen_height = (
            pyautogui.size()
        )

        # Move to the center of the screen
        center_x = screen_width // 2
        center_y = screen_height // 2

        pyautogui.moveTo(
            center_x,
            center_y,
            duration=0.3
        )

        return "I moved the mouse to the center of the screen."


    except Exception as error:

        print(
            "Mouse error:",
            error
        )

        return "I could not move the mouse."