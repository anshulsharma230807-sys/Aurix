"""
AURIX Configuration Settings

All common settings for the AURIX assistant
are stored in this file.
"""

import os

try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None


# ============================================================
# PROJECT PATHS
# ============================================================

# Main project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load project-local secrets without overriding variables already set by the
# user's shell or service manager.
if load_dotenv is not None:
    load_dotenv(os.path.join(BASE_DIR, ".env"), override=False)

AI_PROVIDER = os.getenv("AURIX_AI_PROVIDER", "openai").strip().lower()
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-5.2")
ANTHROPIC_MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-5")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")


# Data directory
DATA_DIR = os.path.join(BASE_DIR, "data")

# Logs directory
LOG_DIR = os.path.join(BASE_DIR, "logs")


# ============================================================
# DATA FILES
# ============================================================

TASK_FILE = os.path.join(DATA_DIR, "tasks.json")

CONTEXT_FILE = os.path.join(DATA_DIR, "context.json")

LOG_FILE = os.path.join(LOG_DIR, "aurix.log")


# ============================================================
# AURIX INFORMATION
# ============================================================

ASSISTANT_NAME = "AURIX"

VERSION = "1.0.0"

CREATOR = "Anshul"


# ============================================================
# VOICE SETTINGS
# ============================================================

# Voice recognition language
VOICE_LANGUAGE = "en-IN"

# Text-to-speech language
TTS_LANGUAGE = "en"

# Speech speed
SPEECH_RATE = 170

# Speech volume
SPEECH_VOLUME = 1.0

# How long AURIX waits for speech
LISTEN_TIMEOUT = 5

# Maximum time allowed for a phrase
PHRASE_TIME_LIMIT = 8


# ============================================================
# BROWSER SETTINGS
# ============================================================

# Default browser home page
HOME_PAGE = "https://www.google.com"

# Search engine
SEARCH_ENGINE = "https://www.google.com/search?q="


# ============================================================
# DESKTOP SETTINGS
# ============================================================

# Default application names
APPLICATIONS = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "paint": "mspaint.exe",
    "command prompt": "cmd.exe",
}


# ============================================================
# TODO SETTINGS
# ============================================================

# Automatically create data files if they don't exist
AUTO_CREATE_DATA = True


# ============================================================
# LOGGING SETTINGS
# ============================================================

LOG_LEVEL = "INFO"


# ============================================================
# CREATE REQUIRED DIRECTORIES
# ============================================================

def create_directories():
    """
    Create required project directories.
    """

    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(LOG_DIR, exist_ok=True)


# Create directories when settings are loaded
if AUTO_CREATE_DATA:
    create_directories()
