# 🚀 AURIX — Intelligent Desktop Voice Assistant

**An AI-powered desktop voice assistant designed to make human-computer interaction smarter, faster, and more intuitive.**

AURIX is a Python-based intelligent desktop assistant that combines voice recognition, AI-powered conversations, desktop automation, and an interactive graphical interface into one unified system.

The goal of AURIX is to create a personalized desktop environment where users can interact with their computer naturally through voice commands.

---

## ✨ Features

- 🎙️ **Voice Interaction** — Interact with your desktop using natural voice commands.
- 🧠 **AI Intelligence** — AI-powered conversational capabilities.
- 🤖 **Multi-AI Integration** — Designed to support OpenAI, Google Gemini, and Ollama.
- 💻 **Desktop Automation** — Control desktop applications and system operations.
- 🌐 **Browser Automation** — Open websites and perform browser-related actions.
- 📁 **File Management** — Access files, folders, and storage locations.
- ⌨️ **Keyboard & Mouse Control** — Perform computer operations through automation.
- 📋 **Task Management** — Manage tasks through assistant commands.
- 🎨 **Interactive GUI** — A futuristic desktop interface built using PyQt6.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| PyQt6 | Desktop graphical interface |
| SpeechRecognition | Voice recognition |
| PyAudio | Audio input |
| PyAutoGUI | Desktop automation |
| OpenAI API | AI integration |
| Google Gemini API | AI integration |
| Ollama | Local AI integration |

*Technologies and integrations depend on the implemented project configuration.*

## 📂 Project Architecture

```text
AURIX/
│
├── aurix.py
│
├── core/
│   ├── voice.py
│   ├── brain.py
│   └── context.py
│
├── desktop/
│   ├── apps.py
│   ├── system.py
│   ├── keyboard.py
│   └── mouse.py
│
├── browser/
│   ├── browser.py
│   └── search.py
│
├── files/
│   ├── explorer.py
│   └── storage.py
│
├── tasks/
│   └── todo.py
│
├── config/
│   └── settings.py
│
├── data/
├── logs/
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/anshulsharma230807-sys/Aurix.git
```

### 2. Navigate to the project

```bash
cd Aurix
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

Add your API credentials:

```env
OPENAI_API_KEY=your_openai_api_key
GEMINI_API_KEY=your_gemini_api_key
```

Never upload your actual `.env` file or API credentials to GitHub.

### 5. Run AURIX

```bash
python aurix.py
```

## 🖥️ Interface

AURIX aims to provide a futuristic desktop assistant experience with an interactive HUD-style interface.

<!-- Add your AURIX screenshot here -->
<!-- Example: ![AURIX Interface](assets/aurix-dashboard.png) -->

## 🗺️ Development Roadmap

- [x] Core project structure
- [x] Voice interaction foundation
- [x] Desktop automation foundation
- [x] Interactive GUI foundation
- [ ] Advanced conversational intelligence
- [ ] Improved contextual memory
- [ ] Advanced workspace automation
- [ ] Enhanced browser intelligence
- [ ] Cross-platform compatibility

## 🔒 Security

- API keys are stored in local environment variables.
- Sensitive credentials should never be committed.
- Users should review automation commands before execution.

## 👨‍💻 Developer

**Anshul Sharma**

Computer Science Engineering Student

GitHub: [@anshulsharma230807-sys](https://github.com/anshulsharma230807-sys)

## 📌 Project Status

**Status:** Under Active Development

AURIX is continuously evolving with new intelligent features, automation capabilities, and interface improvements.

---

*Building a smarter way to interact with computers.*
