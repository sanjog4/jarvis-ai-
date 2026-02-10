# A.D.A V2 - Advanced Design Assistant & Autonomous PC Operator

![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11-blue?logo=python)
![React](https://img.shields.io/badge/React-18.2-61DAFB?logo=react)
![Electron](https://img.shields.io/badge/Electron-28-47848F?logo=electron)
![Gemini](https://img.shields.io/badge/Google%20Gemini-Native%20Audio-4285F4?logo=google)
![License](https://img.shields.io/badge/License-MIT-green)

> **A.D.A** = **A**dvanced **D**esign **A**ssistant (and Elite Autonomous Computer Operator)

ADA V2 is a sophisticated AI assistant designed for multimodal interaction and proactive task execution. It combines Google's Gemini 2.0/2.5 Native Audio with real-time computer vision, autonomous browser navigation, and a **Self-Correction Brain** for elite PC operation.

---

## 🌟 Capabilities at a Glance

| Feature | Description | Technology |
|---------|-------------|------------|
| **🗣️ Low-Latency Voice** | Real-time conversation with interrupt handling | Gemini 2.5 Native Audio |
| **🤖 Autonomous PC Op** | Proactive desktop automation with **Self-Correction** | RAV Loop (PyAutoGUI + Vision) |
| **🌐 Web Agent** | Autonomous browser navigation and data extraction | Playwright + Chromium |
| **📑 File Analysis** | Deep analysis of PDFs, Code, and Images | Gemini Multimodal Context |
| **💬 Telegram Control** | Remote command execution via Telegram bot | `python-telegram-bot` |
| **🧊 Parametric CAD** | Editable 3D model generation from voice prompts | `build123d` → STL |
| **🖨️ 3D Printing** | Slicing and wireless print job submission | OrcaSlicer + Moonraker |
| **🏠 Smart Home** | Voice control for TP-Link Kasa devices | `python-kasa` |
| **🛡️ Self-Healing API** | Automatic fallback between Gemini model versions | Model Rotation Logic |

---

## 🧠 Core Technologies & "Stuff"

### 🚀 Autonomous Operation (The RAV Loop)
ADA isn't just a chatbot; she is an operator. She uses a **Reasoning-Action-Verification (RAV)** loop to ensure tasks are completed correctly:
1.  **Reasoning**: Analyzes the screen to find buttons, text, or coordinates.
2.  **Action**: Executes clicks, types, or navigates.
3.  **Verification**: Captures a fresh screenshot to "judge" if the action succeeded. If it failed (e.g., a popup blocked the path), she detects it and self-corrects immediately.

### 📱 Self-Brain & Telegram Remote
Equipped with a separate "Brain" module, ADA can be reached even when you are away:
*   **Remote Commands**: Send tasks to ADA via Telegram.
*   **Screen Peeking**: Ask ADA to "see screen" and send you a screenshot of your PC remotely.
*   **Proactive Alerts**: ADA can notify you when a print finishes or a task is complete.

### 📂 Multimodal File Mastery
You can drag and drop or mention files for ADA to analyze:
*   **PDFs/Docs**: Summarize long documents or extract specific data.
*   **Images**: Visual analysis of UI designs, sketches, or photos.
*   **Code**: Debugging and architectural analysis of your local codebase.

### 🦾 Minority Report UI
Hand tracking via MediaPipe allows for futuristic window management:
*   **Grab & Move**: Draggable UI windows that respond to fist/hand gestures.
*   **Modular Mode**: Collapse the assistant into a futuristic "orb" that follows your hand.

---

## 🏗️ Architecture Overview

```mermaid
graph TB
    subgraph Frontend ["Frontend (Electron + React)"]
        UI[React UI]
        THREE[Three.js 3D Viewer]
        GESTURE[MediaPipe Gestures]
        SOCKET_C[Socket.IO Client]
    end
    
    subgraph Backend ["Backend (Python 3.11 + FastAPI)"]
        SERVER[server.py<br/>Socket.IO Server]
        ADA[ada.py<br/>Gemini Live API]
        WEB[web_agent.py<br/>Playwright Browser]
        CAD[cad_agent.py<br/>CAD + build123d]
        PRINTER[printer_agent.py<br/>3D Printing]
        TELEGRAM[telegram_bot.py<br/>Remote Brain]
        PC[pc_controls.py<br/>RAV Loop Automation]
    end
    
    UI --> SOCKET_C
    SOCKET_C <--> SERVER
    SERVER --> ADA
    ADA --> PC
    ADA --> WEB
    ADA --> CAD
    ADA --> TELEGRAM
    SERVER --> PRINTER
```

---

## 🛠️ Setup & Installation

### 1. Requirements
*   **Python 3.10 or 3.11**
*   **Node.js 18+**
*   **Google Gemini API Key** (Get it at [AI Studio](https://aistudio.google.com/))

### 2. Quick Setup (Windows)
We provide a convenient batch file for one-click setup and launch:
1.  Clone the repo.
2.  Run `Launch_ADA.bat`.
3.  The script will create a Virtual Environment, install dependencies, and generate a `.env` file for your keys.

### 3. Manual Setup
```bash
# Backend
conda create -n ada_v2 python=3.11 && conda activate ada_v2
pip install -r requirements.txt
playwright install chromium

# Frontend
npm install
npm run dev
```

---

## ⚙️ Configuration (`.env`)

Create a `.env` in the root directory:
```env
GEMINI_API_KEY=your_key_here
TELEGRAM_BOT_TOKEN=your_bot_token (optional)
AUTHORIZED_USER_ID=your_id (optional)
AI_PROVIDER=gemini # choices: gemini, groq, ollama
```

---

## ✅ First Flight Checklist
1.  **Voice**: Say "Hello Ada" — she should respond in real-time.
2.  **PC Op**: Say "Open Notepad and type I am alive."
3.  **Vision**: Say "See screen" to trigger visual reasoning.
4.  **Web**: Say "Search YouTube for tech news."
5.  **CAD**: Say "Generate a 3D model of a nut and bolt."

---

## 🔒 Security & Safety
*   **Local Processing**: Screen captures and webcam data are processed locally.
*   **Permission Gateboarding**: ADA will ask for confirmation before performing "high-risk" actions like writing files or browsing the web (configurable in `settings.json`).
*   **Face Authentication**: Optional local biometric lock to prevent unauthorized access to your AI.

---

## 🤝 Contributing
We welcome contributions to ADA's "Brain"! 
1. Fork it. 2. Create a feature branch. 3. Submit a PR.

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  <strong>Built with 🤖 by Nazir Louis & AI Collaborators</strong><br>
  <em>Bridging Vision, Design, and Automation</em>
</p>
