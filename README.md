# J.A.R.V.I.S. Core: Standalone Arc-Reactor Desktop HUD Interface

An advanced, hardware-accelerated desktop virtual assistant interface modeled after Iron Man's holographic tech. This system decouples from standard web browser execution entirely, launching a borderless, translucent native Windows software window powered by **PyQt6** and **Three.js**, running dynamically synchronized with an offline asynchronous Python voice automation loop.

---

## 🌌 Core System Architecture

The application splits computational workloads across two main execution layers to ensure ultra-low latency voice interception without freezing the 3D rendering pipeline:

1. **The Automation Brain (Python Backend):** Runs an asynchronous background thread managing localized microphone hotword detection, speech processing pipelines via the Google GenAI Client SDK, and an independent local WebSocket broadcast server hosting a telemetry gateway on `port 8765`.
2. **The Holographic HUD (WebGL/PyQt6 Frontend):** A hardware-accelerated desktop view shell with all native Windows title bars, borders, and window frames stripped away. It injects full alpha transparency straight onto your desktop wallpaper, displaying a fully reactive 3D kinetic matrix orb that alters state based on active network packets.

---

## ⚡ Live Vector States

The system switches visual layouts dynamically based on runtime JSON payload tokens broadcasted from the Python backend core:

* 📡 **STANDBY (Amber Stark Theme):** The kinetic vector rings rotate lazily in opposite directions, indicating the background loop is humming safely in an idle state.
* 🎙️ **LISTENING (Neon Cyan / High Scale):** The core instantly expands its radius boundaries and speeds up rotation constraints the exact millisecond audio triggers on the microphone array.
* ⚡ **PROCESSING (Yellow / High Frequency):** While compiling tokens through the neural AI client API, the entire matrix grid undergoes high-frequency vibration transforms.
* 🔊 **SPEAKING (Coral Pulse):** During audio playback emission, the central energy core modulates its glow radius dynamically to mimic a breathing digital waveform.

---

## 🛠️ Built With

* **Python 3.11+** - Underlying asynchronous thread management and event system.
* **PyQt6 & QtWebEngine** - Native Windows desktop frameless software window layer.
* **Three.js (WebGL)** - Hardware-accelerated 3D coordinate particle engine rendering.
* **WebSockets** - Low-latency bidirectional local networking bridge.
* **Google GenAI SDK** - Core natural language processing model engine.
* **Python-Dotenv** - Secure, locked local environment variable handling.

---

## 🚀 Local Deployment Setup

To execute this architecture natively on your machine, configure the directory environment as follows:

### 1. File Structure Configuration
Ensure your files are resting in the same project partition space:
```text
D:\J.A.R.V.I.S Project\
├── .venv/               # Isolated Python Sandbox
├── .env                # Private API credentials (Hidden from Git)
├── .gitignore          # Cloud deployment filters
├── jarvis.py           # Core Python Script Pipeline
└── index.html          # Reactive 3D WebGL Mesh HUD
