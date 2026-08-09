# JARVISOS 🤖

### Personal AI Assistant for Windows

JARVISOS is a personal AI assistant designed to bring voice interaction, AI conversation, computer vision, memory, and system automation together in a single intelligent desktop environment.

The project is being developed as a modular foundation for a more advanced **JARVIS-style AI operating environment**.

---

## 🚀 Current Features

### 🎙️ Voice Assistant

* Voice command recognition
* AI-powered conversational responses
* Natural interaction with the assistant

### 🧠 AI & Memory

* AI conversation
* Persistent memory system
* Personal information and task storage
* Modular AI brain architecture

### 👁️ Computer Vision

* Camera integration
* Face detection
* Face recognition
* Vision-based assistant capabilities

### 💻 System Control

* Launch applications
* Execute system commands
* Control Windows functions
* Automate common desktop tasks

---

## 🏗️ Architecture

JARVISOS is organized into modular components so that individual capabilities can be developed independently.

```text
JARVISOS/
│
├── brain.py              # AI reasoning and responses
├── main.py               # Main application entry point
├── listener.py           # Voice input
├── speak.py              # Text-to-speech
├── wake.py               # Wake-word handling
├── commands.py           # System commands
├── command.py            # Command processing
├── memory.py             # Memory management
├── gui.py                # User interface
│
├── vision/
│   ├── camera.py         # Camera interface
│   ├── face_detection.py # Face detection
│   ├── face_recognition.py
│   ├── live_vision.py
│   ├── object_detection.py
│   └── ocr.py
│
├── memory/
│   ├── memory_manager.py
│   ├── history.json
│   ├── notes.json
│   └── task.json
│
├── plugins/
│   └── youtube.py
│
├── system/
│   └── system_monitor.py
│
├── models/               # Required lightweight models
├── scripts/              # Utility scripts
├── requirements.txt      # Python dependencies
└── README.md
```

---

## ⚙️ Technology Stack

| Technology                  | Purpose                       |
| --------------------------- | ----------------------------- |
| Python                      | Core development              |
| Ollama / LLM                | AI conversation               |
| OpenCV                      | Computer vision               |
| InsightFace                 | Face recognition              |
| MediaPipe                   | Vision and gesture processing |
| PyAudio / SpeechRecognition | Voice input                   |
| pyttsx3                     | Text-to-speech                |
| FFmpeg                      | Audio/video processing        |
| JSON                        | Local memory storage          |
| Git / GitHub                | Version control               |

---

## 🖥️ Requirements

Recommended environment:

* Windows 10/11
* Python 3.10+
* Webcam
* Microphone
* Git
* Sufficient storage for AI/vision dependencies

Some features may require additional system-level dependencies.

---

## 📥 Installation

### 1. Clone the repository

```bash
git clone https://github.com/sohamthange2007-ui/JARVISOS.git
cd JARVISOS
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```cmd
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start JARVISOS

```bash
python main.py
```

> Some computer-vision and AI features may require additional model files or system dependencies.

---

## 🧠 Project Vision

The long-term goal of JARVISOS is to evolve from a basic desktop assistant into a highly integrated personal AI environment.

Planned capabilities include:

* Advanced conversational intelligence
* Improved contextual memory
* Real-time computer vision
* Voice-controlled desktop automation
* Hand-gesture interaction
* Screen understanding
* OCR and document understanding
* Advanced AI-powered system monitoring
* Futuristic animated user interface
* Modular plugin architecture
* More autonomous task execution

---

## 🔐 Privacy

JARVISOS is designed around local computer interaction and local data storage.

Personal runtime data, face images, virtual environments, temporary files, and large model files should **not** be committed to the public repository.

Sensitive information such as API keys, passwords, tokens, and private personal data should never be committed to GitHub.

---

## 📌 Project Status

**Development Status: Active Development 🚧**

JARVISOS is an experimental personal AI assistant project. Features are continuously being developed, tested, and improved.

---

## 🤝 Contributing

Contributions, ideas, bug reports, and improvements are welcome.

If you find an issue:

1. Open an Issue on GitHub.
2. Describe the problem.
3. Include relevant error messages and environment information.
4. Provide steps to reproduce the issue when possible.

For larger changes, create a separate branch and submit a Pull Request.

---

## ⭐ Support the Project

If you find JARVISOS interesting, consider giving the repository a ⭐ on GitHub.

Your feedback and ideas can help shape the future development of the project.

---

## 👨‍💻 Developer

**Soham Thange**

Computer Science Student
Building JARVISOS as a personal AI assistant and long-term AI systems project.

---

## 📄 License

License information will be added as the project matures.


Notes
- `brain.py` currently uses the `ollama` client. If `ollama` isn't installed or available, `ask()` returns a helpful message.
- `command.py` provides simple system actions (chrome, notepad, calculator). Extend it to add more OS-specific commands.
- Consider adding a proper wake-word engine (Porcupine) and a robust AI backend (OpenAI, local LLMs).
