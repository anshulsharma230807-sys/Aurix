import os
import shutil


# ============================================================
# FILE STORAGE
# ============================================================

class FileStorage:

    # ========================================================
    # CREATE FILE
    # ========================================================

    @staticmethod
    def create_file(path, content=""):

        try:

            folder = os.path.dirname(
                os.path.abspath(path)
            )

            if folder:
                os.makedirs(
                    folder,
                    exist_ok=True
                )

            with open(
                path,
                "w",
                encoding="utf-8"
            ) as file:

                file.write(content)

            return True

        except Exception as error:

            print(
                f"Error creating file: {error}"
            )

            return False

    # ========================================================
    # READ FILE
    # ========================================================

    @staticmethod
    def read_file(path):

        try:

            with open(
                path,
                "r",
                encoding="utf-8"
            ) as file:

                return file.read()

        except Exception as error:

            print(
                f"Error reading file: {error}"
            )

            return None

    # ========================================================
    # WRITE FILE
    # ========================================================

    @staticmethod
    def write_file(path, content):

        try:

            with open(
                path,
                "w",
                encoding="utf-8"
            ) as file:

                file.write(content)

            return True

        except Exception as error:

            print(
                f"Error writing file: {error}"
            )

            return False

    # ========================================================
    # APPEND FILE
    # ========================================================

    @staticmethod
    def append_file(path, content):

        try:

            with open(
                path,
                "a",
                encoding="utf-8"
            ) as file:

                file.write(content)

            return True

        except Exception as error:

            print(
                f"Error appending file: {error}"
            )

            return False

    # ========================================================
    # DELETE FILE
    # ========================================================

    @staticmethod
    def delete_file(path):

        try:

            if os.path.isfile(path):

                os.remove(path)

                return True

            return False

        except Exception as error:

            print(
                f"Error deleting file: {error}"
            )

            return False

    # ========================================================
    # RENAME FILE
    # ========================================================

    @staticmethod
    def rename_file(old_path, new_path):

        try:

            os.rename(
                old_path,
                new_path
            )

            return True

        except Exception as error:

            print(
                f"Error renaming file: {error}"
            )

            return False

    # ========================================================
    # COPY FILE
    # ========================================================

    @staticmethod
    def copy_file(source, destination):

        try:

            shutil.copy2(
                source,
                destination
            )

            return True

        except Exception as error:

            print(
                f"Error copying file: {error}"
            )

            return False

    # ========================================================
    # MOVE FILE
    # ========================================================

    @staticmethod
    def move_file(source, destination):

        try:

            shutil.move(
                source,
                destination
            )

            return True

        except Exception as error:

            print(
                f"Error moving file: {error}"
            )

            return False

    # ========================================================
    # EXISTS
    # ========================================================

    @staticmethod
    def exists(path):

        return os.path.exists(path)

    # ========================================================
    # GET FILE SIZE
    # ========================================================

    @staticmethod
    def get_size(path):

        try:

            return os.path.getsize(
                path
            )

        except Exception:

            return 0

    # ========================================================
    # GET EXTENSION
    # ========================================================

    @staticmethod
    def get_extension(path):

        return os.path.splitext(
            path
        )[1]

    # ========================================================
    # GET FILE NAME
    # ========================================================

    @staticmethod
    def get_name(path):

        return os.path.basename(
            path
        )

    # ========================================================
    # LIST DIRECTORY
    # ========================================================

    @staticmethod
    def list_directory(path):

        try:

            return os.listdir(path)

        except Exception as error:

            print(
                f"Error listing directory: {error}"
            )

            return []


# ============================================================
# STORAGE COMMAND
# ============================================================

def storage_command(command):

    """
    Handle basic file storage commands for AURIX.

    Examples:

        create file test.txt
        read file test.txt
        delete file test.txt
        list files
    """

    if not command:

        return None

    command = command.strip()

    lower_command = command.lower()

    # ========================================================
    # SHOW WINDOWS DRIVES
    # ========================================================

    if any(phrase in lower_command for phrase in [
        "show my drive",
        "show drives",
        "my drives",
        "list drives",
        "show storage",
    ]):

        if os.name == "nt":
            drives = [
                f"{letter}:\\\\"
                for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
                if os.path.exists(f"{letter}:\\\\")
            ]
        else:
            drives = ["/"]

        if not drives:
            return "I could not find any available drives."

        return "Available drives: " + ", ".join(drives)

    # ========================================================
    # LIST FILES
    # ========================================================

    if (
        lower_command == "list files"
        or lower_command == "show files"
        or lower_command == "list directory"
    ):

        try:

            files = FileStorage.list_directory(
                os.getcwd()
            )

            if not files:

                return "The directory is empty."

            return "\n".join(files)

        except Exception as error:

            return f"Unable to list files: {error}"

    # ========================================================
    # CREATE FILE
    # ========================================================

    if lower_command.startswith(
        "create file "
    ):

        filename = command[
            len("create file "):
        ].strip()

        if not filename:

            return "Please specify a file name."

        success = FileStorage.create_file(
            filename
        )

        if success:

            return f"File {filename} created successfully."

        return f"Unable to create {filename}."

    # ========================================================
    # READ FILE
    # ========================================================

    if lower_command.startswith(
        "read file "
    ):

        filename = command[
            len("read file "):
        ].strip()

        if not filename:

            return "Please specify a file name."

        content = FileStorage.read_file(
            filename
        )

        if content is None:

            return f"Unable to read {filename}."

        if content == "":

            return f"{filename} is empty."

        return content

    # ========================================================
    # DELETE FILE
    # ========================================================

    if lower_command.startswith(
        "delete file "
    ):

        filename = command[
            len("delete file "):
        ].strip()

        if not filename:

            return "Please specify a file name."

        success = FileStorage.delete_file(
            filename
        )

        if success:

            return f"File {filename} deleted successfully."

        return f"File {filename} was not found."

    # ========================================================
    # UNKNOWN COMMAND
    # ========================================================

    return None


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    print(
        "Testing FileStorage..."
    )

    test_file = "test_storage.txt"

    if FileStorage.create_file(
        test_file,
        "Hello from AURIX."
    ):

        print(
            "File created."
        )

    content = FileStorage.read_file(
        test_file
    )

    print(
        "Content:",
        content
    )

    FileStorage.delete_file(
        test_file
    )

    print(
        "Test completed."
    )