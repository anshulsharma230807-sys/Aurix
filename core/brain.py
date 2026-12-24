
# ============================================================
# AURIX - COMMAND BRAIN
# File: core/brain.py
# ============================================================


class CommandBrain:

    def __init__(self, ai_provider=None, context=None):
        self.ai_provider = ai_provider
        self.context = context


        # ====================================================
        # GREETINGS
        # ====================================================

        self.greeting_words = [
            "hello",
            "hi",
            "hey",
            "good morning",
            "good afternoon",
            "good evening",
            "good night"
        ]

        # ====================================================
        # SYSTEM COMMANDS
        # ====================================================

        self.system_words = [
            "shutdown",
            "shut down",
            "restart",
            "reboot",
            "sleep",
            "sleep mode",
            "lock computer",
            "lock my computer",
            "volume up",
            "volume down",
            "mute",
            "unmute",
            " increase brightness",
            "decrease brightness",
        ]

        # ====================================================
        # KEYBOARD
        # ====================================================

        self.keyboard_words = [
            "type ",
            "write ",
            "press ",
            "enter",
            "backspace",
            "space",
            "tab",
            "escape",
            "copy",
            "paste",
            "select all",
            "delete"
        ]

        # ====================================================
        # MOUSE
        # ====================================================

        self.mouse_words = [
            "move mouse",
            "move the mouse",
            "move my mouse",
            "click",
            "double click",
            "right click",
            "left click",
            "scroll",
            "drag down",
            "drag up",
            "drag left",
            "drag right",
        ]

        # ====================================================
        # BROWSER
        # ====================================================

        self.browser_words = [
            "open youtube",
            "open youtube.com",
            "go to youtube",
            "youtube",

            "open chrome",
            "open google chrome",
            "open edge",
            "open microsoft edge",
              "login",

            "new tab",
            "close tab",
            "next tab",
            "previous tab",
            "refresh page",
            "go back",
            "go forward",
            "close browser"
        ]

        # ====================================================
        # SEARCH
        # ====================================================

        self.search_words = [
            "search",
            "google",
            "look up",
            "find information",
            "find",
            "search for",
            "open google"
        ]

        # ====================================================
        # FILES
        # ====================================================

        self.file_words = [
            "open file",
            "open folder",
            "create file",
            "create folder",
            "delete file",
            "delete folder",
            "downloads",
            "download",
            "documents",
            "desktop",
            "pictures",
            "videos"
        ]

        # ====================================================
        # STORAGE
        # ====================================================

        self.storage_words = [
            "show my drives",
            "show drives",
            "my drives",
            "list drives",
            "drive",
            "drives",
            "storage",
            "disk",
            "c drive",
            "d drive",
            "e drive"
        ]

        # ====================================================
        # TASKS
        # ====================================================

        self.task_words = [
            "add task",
            "create task",
            "new task",
            "my tasks",
            "show tasks",
            "complete task",
            "delete task",
            "todo",
            "to do"
        ]

        # ====================================================
        # APPLICATIONS
        # ====================================================

        self.app_words = [
            "open chrome",
            "open google chrome",
            "open edge",
            "open firefox",
            "open notepad",
            "open calculator",
            "open calc",
            "open vscode",
            "open vs code",
            "open visual studio code",
            "open command prompt",
            "open cmd",
            "open powershell",
            "open file explorer",
            "open explorer",
            "open task manager",
            "open settings",
            "open whatsapp",
            "open spotify",
            "open discord"
        ]

    # ========================================================
    # UNDERSTAND COMMAND
    # ========================================================

    def understand(self, command):

        if not command:
            return "unknown"

        command = str(command).lower().strip()

        # ====================================================
        # DIRECT WEBSITE OPENING
        # Keep "open Google" separate from web-search commands.
        # ====================================================

        if command in [
            "open google",
            "open google.com",
            "go to google",
            "go to google.com",
        ]:
            return "browser"

        # ====================================================
        # GREETING
        # ====================================================

        if command in self.greeting_words:
            return "greeting"

        # ====================================================
        # SYSTEM
        # ====================================================

        if self.contains(command, self.system_words):
            return "system"

        # ====================================================
        # MOUSE
        # ====================================================

        if self.contains(command, self.mouse_words):
            return "mouse"

        # ====================================================
        # KEYBOARD
        # ====================================================

        if self.contains(command, self.keyboard_words):
            return "keyboard"

        # ====================================================
        # TASKS
        # ====================================================

        if self.contains(command, self.task_words):
            return "task"

        # ====================================================
        # STORAGE
        # ====================================================

        if self.contains(command, self.storage_words):
            return "storage"

        # ====================================================
        # FILES
        # ====================================================

        if self.contains(command, self.file_words):
            return "files"

        # ====================================================
        # APPLICATIONS
        # ====================================================

        if self.contains(command, self.app_words):
            return "open_app"

        # ====================================================
        # BROWSER
        # ====================================================

        if self.contains(command, self.browser_words):
            return "browser"

        # ====================================================
        # SEARCH
        # ====================================================

        if self.contains(command, self.search_words):
            return "search"

        # ====================================================
        # UNKNOWN
        # ====================================================

        return "unknown"

    # ========================================================
    # KEYWORD CHECK
    # ========================================================

    def contains(self, command, words):

        for word in words:

            if word in command:
                return True

        return False

    # ========================================================
    # ANALYZE COMMAND
    # ========================================================

    def analyze(self, command):

        intent = self.understand(command)

        return {
            "command": command,
            "intent": intent,
            "is_known": intent != "unknown"
        }

    # ========================================================
    # GREETING RESPONSE
    # ========================================================

    def greeting_response(self, command):

        command = str(command).lower().strip()

        if "good morning" in command:
            return "Good morning Sir. How can I help you?"

        elif "good afternoon" in command:
            return "Good afternoon Sir. How can I help you?"

        elif "good evening" in command:
            return "Good evening Sir. How can I help you?"

        elif "good night" in command:
            return "Good night Sir. Have a great day."

        elif command in ["hello", "hi", "hey"]:
            return "Hello Sir. How can I help you?"

        return "Hello Sir. How can I help you."

    def assistant_response(self, command):
        """Answer an unhandled conversational request through the AI adapter."""
        if self.ai_provider is None:
            from core.ai_provider import AIProvider
            self.ai_provider = AIProvider()
        context = self.context.get_context() if self.context else None
        return self.ai_provider.respond(command, context=context)

