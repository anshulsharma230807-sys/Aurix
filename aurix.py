# ============================================================
# AURIX - MAIN PROGRAM
# Intelligent Desktop Automation Assistant
# ============================================================

import logging

from config.settings import (
    create_directories,
    LOG_FILE
)

from core.voice import VoiceEngine
from core.brain import CommandBrain
from core.context import AurixContext

from desktop.apps import app_command
from desktop.system import system_command
from desktop.keyboard import keyboard_command
from desktop.mouse import mouse_command

from browser.browser import browser_command
from browser.search import search_command

from files.explorer import file_command
from files.storage import storage_command

from tasks.todo import task_command


# ============================================================
# LOGGING
# ============================================================

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("AURIX")


# ============================================================
# BANNER
# ============================================================

def show_banner():

    print()
    print("=" * 65)
    print("                         AURIX")
    print("              Intelligent Desktop Assistant")
    print("=" * 65)
    print()


# ============================================================
# AVAILABLE COMMANDS
# ============================================================

def show_commands():

    print()
    print("You can say:")

    print("  Open Chrome")
    print("  Open Google")
    print("  Search Java tutorials")
    print("  Open YouTube")
    print("  Open Downloads")
    print("  Show my drives")
    print("  Type hello world")
    print("  Move the mouse")
    print("  Go to sleep mode")
    print("  Shutdown my computer")
    print("  Exit")

    print()


# ============================================================
# COMMAND EXECUTION
# ============================================================

def execute_command(command):

    if not command:
        return True

    command = command.strip().lower()

    if not command:
        return True

    logger.info("COMMAND: %s", command)
    context.set_last_command(command)

    try:

        # ====================================================
        # EXIT
        # ====================================================

        if command in [
            "exit",
            "quit",
            "close aurix",
            "stop aurix"
        ]:

            voice.speak(
                "Goodbye Sir. AURIX is shutting down."
            )

            return False


        # ====================================================
        # UNDERSTAND COMMAND
        # ====================================================

        analysis = brain.analyze(command)

        intent = analysis["intent"]

        print()
        print("INTENT:", intent)
        print()


        # ====================================================
        # GREETING
        # ====================================================

        if intent == "greeting":

            response = brain.greeting_response(command)
            voice.speak(response)
            return True


        # ====================================================
        # SYSTEM
        # ====================================================

        if intent == "system":

            result = system_command(command)

            if result:
                voice.speak(result)

            return True


        # ====================================================
        # MOUSE
        # ====================================================

        elif intent == "mouse":

            result = mouse_command(command)

            if result:
                voice.speak(result)

            return True


        # ====================================================
        # KEYBOARD
        # ====================================================

        elif intent == "keyboard":

            result = keyboard_command(command)

            if result:
                voice.speak(result)

            return True


        # ====================================================
        # TASKS
        # ====================================================

        elif intent == "task":

            result = task_command(command)

            if result:
                voice.speak(result)

            return True


        # ====================================================
        # STORAGE
        # ====================================================

        elif intent == "storage":

            result = storage_command(command)

            if result:
                voice.speak(result)

            return True


        # ====================================================
        # FILES
        # ====================================================

        elif intent == "files":

            result = file_command(command)

            if result:
                voice.speak(result)

            return True


        # ====================================================
        # APPLICATION
        # ====================================================

        elif intent == "open_app":

            result = app_command(command)

            if result:
                voice.speak(result)

            return True


        # ====================================================
        # BROWSER
        # ====================================================

        elif intent == "browser":

            result = browser_command(command)

            if result:
                voice.speak(result)

            return True


        # ====================================================
        # SEARCH
        # ====================================================

        elif intent == "search":

            result = search_command(command)

            if result:

                voice.speak(
                    "Searching the web."
                )

            return True


        # ====================================================
        # UNKNOWN
        # ====================================================

        else:
            message = brain.assistant_response(command)

            if not message:
                message = "I couldn't prepare a response. Please try again."

            print("AURIX:", message)

            voice.speak(message)

            logger.warning(
                "Unknown command: %s",
                command
            )

            return True


    except Exception as error:

        print()
        print("AURIX ERROR:", error)
        print()

        logger.exception(
            "Error while processing command"
        )

        voice.speak(
            "I encountered an error while "
            "processing that command."
        )

        return True


# ============================================================
# MAIN
# ============================================================

def main():

    global voice
    global brain
    global context


    # ========================================================
    # CREATE DIRECTORIES
    # ========================================================

    create_directories()


    # ========================================================
    # SHOW BANNER
    # ========================================================

    show_banner()


    # ========================================================
    # CREATE COMMAND BRAIN
    # ========================================================

    context = AurixContext()
    brain = CommandBrain(context=context)


    # ========================================================
    # CREATE VOICE ENGINE
    # ========================================================

    try:

        voice = VoiceEngine()

    except Exception as error:

        print()
        print("=" * 60)
        print("AURIX VOICE ENGINE ERROR")
        print("=" * 60)
        print(error)
        print("=" * 60)

        logger.exception(
            "Voice engine initialization failed"
        )

        return


    # ========================================================
    # MICROPHONE SETUP
    # ========================================================

    if not voice.setup_microphone():

        print()
        print(
            "AURIX could not initialize the microphone."
        )

        return


    # ========================================================
    # MICROPHONE CALIBRATION
    # ========================================================

    voice.calibrate()


    # ========================================================
    # GREETING
    # ========================================================

    voice.speak(
        "Hello Sir. I am AURIX. "
        "I am ready to assist you."
    )


    # ========================================================
    # READY
    # ========================================================

    print()
    print("=" * 65)
    print("                    AURIX IS READY")
    print("=" * 65)

    show_commands()


    # ========================================================
    # MAIN LISTENING LOOP
    # ========================================================

    while True:

        try:

            command = voice.listen()

            if not command:
                continue

            should_continue = execute_command(command)

            if not should_continue:
                break


        except KeyboardInterrupt:

            print()
            print(
                "AURIX: Goodbye Sir."
            )

            break


        except Exception as error:

            print()
            print(
                "AURIX LOOP ERROR:",
                error
            )

            logger.exception(
                "Main loop error"
            )


    # ========================================================
    # SHUTDOWN
    # ========================================================

    print()
    print("=" * 65)
    print("                    AURIX STOPPED")
    print("=" * 65)
    print()


# ============================================================
# PROGRAM ENTRY
# ============================================================

if __name__ == "__main__":
    main()
