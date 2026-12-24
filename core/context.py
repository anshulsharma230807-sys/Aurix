# ============================================================
# AURIX - CONTEXT MEMORY
# File: core/context.py
# ============================================================


class AurixContext:

    def __init__(self):

        # ====================================================
        # CURRENT STATE
        # ====================================================

        self.current_application = None

        self.current_website = None

        self.current_browser = None

        self.current_folder = None

        self.current_file = None

        self.current_task = None

        self.last_command = None

        self.last_search = None

        self.last_action = None


    # ========================================================
    # APPLICATION
    # ========================================================

    def set_application(self, application):

        self.current_application = application

        self.last_action = (
            f"Opened {application}"
        )


    def get_application(self):

        return self.current_application


    # ========================================================
    # WEBSITE
    # ========================================================

    def set_website(self, website):

        self.current_website = website

        self.last_action = (
            f"Opened {website}"
        )


    def get_website(self):

        return self.current_website


    # ========================================================
    # BROWSER
    # ========================================================

    def set_browser(self, browser):

        self.current_browser = browser

        self.last_action = (
            f"Using {browser}"
        )


    def get_browser(self):

        return self.current_browser


    # ========================================================
    # FOLDER
    # ========================================================

    def set_folder(self, folder):

        self.current_folder = folder

        self.last_action = (
            f"Opened folder {folder}"
        )


    def get_folder(self):

        return self.current_folder


    # ========================================================
    # FILE
    # ========================================================

    def set_file(self, file):

        self.current_file = file

        self.last_action = (
            f"Opened file {file}"
        )


    def get_file(self):

        return self.current_file


    # ========================================================
    # TASK
    # ========================================================

    def set_task(self, task):

        self.current_task = task

        self.last_action = (
            f"Task: {task}"
        )


    def get_task(self):

        return self.current_task


    # ========================================================
    # LAST COMMAND
    # ========================================================

    def set_last_command(self, command):

        self.last_command = command


    def get_last_command(self):

        return self.last_command


    # ========================================================
    # LAST SEARCH
    # ========================================================

    def set_last_search(self, search):

        self.last_search = search

        self.last_action = (
            f"Searched for {search}"
        )


    def get_last_search(self):

        return self.last_search


    # ========================================================
    # LAST ACTION
    # ========================================================

    def set_last_action(self, action):

        self.last_action = action


    def get_last_action(self):

        return self.last_action


    # ========================================================
    # FULL CONTEXT
    # ========================================================

    def get_context(self):

        return {

            "application":
                self.current_application,

            "website":
                self.current_website,

            "browser":
                self.current_browser,

            "folder":
                self.current_folder,

            "file":
                self.current_file,

            "task":
                self.current_task,

            "last_command":
                self.last_command,

            "last_search":
                self.last_search,

            "last_action":
                self.last_action
        }


    # ========================================================
    # PRINT CONTEXT
    # ========================================================

    def show_context(self):

        print()
        print("=" * 50)
        print("AURIX CURRENT CONTEXT")
        print("=" * 50)

        context = self.get_context()

        for key, value in context.items():

            print(
                f"{key:20} : {value}"
            )

        print("=" * 50)

# Backward compatibility for any older imports.
JarvisContext = AurixContext
