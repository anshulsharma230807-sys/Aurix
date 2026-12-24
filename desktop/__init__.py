# ============================================================
# AURIX DESKTOP PACKAGE
# ============================================================

from .apps import open_app, app_command
from .system import system_command
from .keyboard import keyboard_command
from .mouse import mouse_command

__all__ = [
    "open_app",
    "app_command",
    "system_command",
    "keyboard_command",
    "mouse_command",
]
