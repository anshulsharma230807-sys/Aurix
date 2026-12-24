import os
import json
from datetime import datetime


# ============================================================
# PATH
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DATA_DIR = os.path.join(
    BASE_DIR,
    "data"
)

TASK_FILE = os.path.join(
    DATA_DIR,
    "tasks.json"
)


# ============================================================
# CREATE DATA DIRECTORY
# ============================================================

os.makedirs(
    DATA_DIR,
    exist_ok=True
)


# ============================================================
# TODO MANAGER
# ============================================================

class TodoManager:

    def __init__(self):

        self.tasks = []

        self.load_tasks()

    # ========================================================
    # LOAD TASKS
    # ========================================================

    def load_tasks(self):

        if not os.path.exists(
            TASK_FILE
        ):

            self.tasks = []

            self.save_tasks()

            return

        try:

            with open(
                TASK_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

                if isinstance(data, list):

                    self.tasks = data

                else:

                    self.tasks = []

        except (
            json.JSONDecodeError,
            FileNotFoundError
        ):

            self.tasks = []

    # ========================================================
    # SAVE TASKS
    # ========================================================

    def save_tasks(self):

        with open(
            TASK_FILE,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.tasks,
                file,
                indent=4,
                ensure_ascii=False
            )

    # ========================================================
    # GET NEXT ID
    # ========================================================

    def get_next_id(self):

        if not self.tasks:

            return 1

        return max(
            task.get("id", 0)
            for task in self.tasks
        ) + 1

    # ========================================================
    # ADD TASK
    # ========================================================

    def add_task(self, title):

        if not title:

            return None

        task = {
            "id": self.get_next_id(),
            "title": title,
            "completed": False,
            "created_at": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        }

        self.tasks.append(
            task
        )

        self.save_tasks()

        return task

    # ========================================================
    # GET ALL TASKS
    # ========================================================

    def get_tasks(self):

        return self.tasks

    # ========================================================
    # GET PENDING TASKS
    # ========================================================

    def get_pending_tasks(self):

        return [
            task
            for task in self.tasks
            if not task.get(
                "completed",
                False
            )
        ]

    # ========================================================
    # GET COMPLETED TASKS
    # ========================================================

    def get_completed_tasks(self):

        return [
            task
            for task in self.tasks
            if task.get(
                "completed",
                False
            )
        ]

    # ========================================================
    # FIND TASK
    # ========================================================

    def find_task(self, task_id):

        try:

            task_id = int(
                task_id
            )

        except ValueError:

            return None

        for task in self.tasks:

            if task.get("id") == task_id:

                return task

        return None

    # ========================================================
    # COMPLETE TASK
    # ========================================================

    def complete_task(self, task_id):

        task = self.find_task(
            task_id
        )

        if task is None:

            return False

        task["completed"] = True

        self.save_tasks()

        return True

    # ========================================================
    # UNCOMPLETE TASK
    # ========================================================

    def uncomplete_task(self, task_id):

        task = self.find_task(
            task_id
        )

        if task is None:

            return False

        task["completed"] = False

        self.save_tasks()

        return True

    # ========================================================
    # DELETE TASK
    # ========================================================

    def delete_task(self, task_id):

        task = self.find_task(
            task_id
        )

        if task is None:

            return False

        self.tasks.remove(
            task
        )

        self.save_tasks()

        return True

    # ========================================================
    # UPDATE TASK
    # ========================================================

    def update_task(
        self,
        task_id,
        new_title
    ):

        task = self.find_task(
            task_id
        )

        if task is None:

            return False

        task["title"] = new_title

        self.save_tasks()

        return True

    # ========================================================
    # CLEAR COMPLETED
    # ========================================================

    def clear_completed(self):

        self.tasks = [
            task
            for task in self.tasks
            if not task.get(
                "completed",
                False
            )
        ]

        self.save_tasks()

    # ========================================================
    # CLEAR ALL
    # ========================================================

    def clear_all(self):

        self.tasks = []

        self.save_tasks()

    # ========================================================
    # COUNTS
    # ========================================================

    def task_count(self):

        return len(
            self.tasks
        )

    def pending_count(self):

        return len(
            self.get_pending_tasks()
        )

    def completed_count(self):

        return len(
            self.get_completed_tasks()
        )

    # ========================================================
    # DISPLAY TASKS
    # ========================================================

    def display_tasks(self):

        if not self.tasks:

            return "You have no tasks."

        result = []

        for task in self.tasks:

            status = (
                "✓"
                if task.get("completed", False)
                else "○"
            )

            result.append(
                f'{task["id"]}. {status} {task["title"]}'
            )

        return "\n".join(
            result
        )


# ============================================================
# GLOBAL TODO MANAGER
# ============================================================

todo_manager = TodoManager()


# ============================================================
# TASK COMMAND
# ============================================================

def task_command(command):

    """
    Handle task commands from AURIX.

    Examples:

        add task study Java
        add task complete React assignment
        show tasks
        show my tasks
        complete task 1
        delete task 1
        update task 1 study Python
        clear completed tasks
        clear all tasks
    """

    if not command:

        return None

    command = command.strip()

    lower_command = command.lower()

    # ========================================================
    # ADD TASK
    # ========================================================

    if lower_command.startswith(
        "add task "
    ):

        title = command[
            len("add task "):
        ].strip()

        if not title:

            return "Please specify the task."

        task = todo_manager.add_task(
            title
        )

        if task:

            return (
                f'Task added: "{title}"'
            )

        return "Unable to add the task."

    # ========================================================
    # SHOW TASKS
    # ========================================================

    if (
        lower_command == "show tasks"
        or lower_command == "show my tasks"
        or lower_command == "list tasks"
        or lower_command == "my tasks"
    ):

        return todo_manager.display_tasks()

    # ========================================================
    # SHOW PENDING TASKS
    # ========================================================

    if (
        lower_command == "show pending tasks"
        or lower_command == "pending tasks"
    ):

        tasks = todo_manager.get_pending_tasks()

        if not tasks:

            return "You have no pending tasks."

        result = []

        for task in tasks:

            result.append(
                f'{task["id"]}. {task["title"]}'
            )

        return "\n".join(
            result
        )

    # ========================================================
    # SHOW COMPLETED TASKS
    # ========================================================

    if (
        lower_command == "show completed tasks"
        or lower_command == "completed tasks"
    ):

        tasks = todo_manager.get_completed_tasks()

        if not tasks:

            return "You have no completed tasks."

        result = []

        for task in tasks:

            result.append(
                f'{task["id"]}. {task["title"]}'
            )

        return "\n".join(
            result
        )

    # ========================================================
    # COMPLETE TASK
    # ========================================================

    if lower_command.startswith(
        "complete task "
    ):

        task_id = command[
            len("complete task "):
        ].strip()

        if todo_manager.complete_task(
            task_id
        ):

            return (
                f"Task {task_id} completed."
            )

        return (
            f"Task {task_id} not found."
        )

    # ========================================================
    # UNCOMPLETE TASK
    # ========================================================

    if lower_command.startswith(
        "uncomplete task "
    ):

        task_id = command[
            len("uncomplete task "):
        ].strip()

        if todo_manager.uncomplete_task(
            task_id
        ):

            return (
                f"Task {task_id} marked as pending."
            )

        return (
            f"Task {task_id} not found."
        )

    # ========================================================
    # DELETE TASK
    # ========================================================

    if lower_command.startswith(
        "delete task "
    ):

        task_id = command[
            len("delete task "):
        ].strip()

        if todo_manager.delete_task(
            task_id
        ):

            return (
                f"Task {task_id} deleted."
            )

        return (
            f"Task {task_id} not found."
        )

    # ========================================================
    # UPDATE TASK
    # ========================================================

    if lower_command.startswith(
        "update task "
    ):

        remaining = command[
            len("update task "):
        ].strip()

        parts = remaining.split(
            " ",
            1
        )

        if len(parts) < 2:

            return (
                "Please provide task ID and new title."
            )

        task_id = parts[0]

        new_title = parts[1].strip()

        if todo_manager.update_task(
            task_id,
            new_title
        ):

            return (
                f"Task {task_id} updated."
            )

        return (
            f"Task {task_id} not found."
        )

    # ========================================================
    # CLEAR COMPLETED
    # ========================================================

    if (
        lower_command == "clear completed tasks"
        or lower_command == "clear completed"
    ):

        todo_manager.clear_completed()

        return "Completed tasks cleared."

    # ========================================================
    # CLEAR ALL
    # ========================================================

    if (
        lower_command == "clear all tasks"
        or lower_command == "delete all tasks"
    ):

        todo_manager.clear_all()

        return "All tasks cleared."

    # ========================================================
    # TASK COUNT
    # ========================================================

    if (
        lower_command == "task count"
        or lower_command == "how many tasks"
    ):

        return (
            f"You have {todo_manager.task_count()} tasks. "
            f"{todo_manager.pending_count()} pending and "
            f"{todo_manager.completed_count()} completed."
        )

    # ========================================================
    # UNKNOWN COMMAND
    # ========================================================

    return None


# ============================================================
# DIRECT TEST
# ============================================================

if __name__ == "__main__":

    print(
        "AURIX Todo Manager"
    )

    print(
        task_command(
            "add task Test AURIX"
        )
    )

    print()

    print(
        task_command(
            "show tasks"
        )
    )