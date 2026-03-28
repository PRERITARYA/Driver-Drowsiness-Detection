<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:e63946,50:e76f51,100:f4a261&height=200&section=header&text=Driver%20Drowsiness%20Detection&fontSize=40&fontColor=ffffff&fontAlignY=38&desc=Real-Time%20%C2%B7%20Computer%20Vision%20%C2%B7%20AI-Powered%20Safety&descAlignY=58&descSize=18" width="100%"/>

<!-- BADGES -->
<p>
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/OpenCV-4.8.1-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white"/>
  <img src="https://img.shields.io/badge/MediaPipe-FaceMesh-00897B?style=for-the-badge&logo=google&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-1.29.0-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/WebRTC-Live%20Stream-333333?style=for-the-badge&logo=webrtc&logoColor=white"/>
  <img src="https://img.shields.io/badge/License-MIT-00C853?style=for-the-badge"/>
</p>

<br/>

> **"Every 25 seconds, a person dies in a road accident. Drowsy driving is a leading cause."**
>
> A real-time computer vision system that watches your eyes so you don't have to —
> detecting drowsiness the moment it starts, and sounding the alarm before it's too late.

<br/>

[🐛 Report Bug](https://github.com/PRERITARYA/Driver-Drowsiness-Detection/issues) &nbsp;·&nbsp;
[✨ Request Feature](https://github.com/PRERITARYA/Driver-Drowsiness-Detection/issues)

</div>

---

## 🎯 What It Does

This application uses your **webcam** to monitor your eyes in real time. Using **MediaPipe FaceMesh** to track 478 facial landmarks and the **Eye Aspect Ratio (EAR)** algorithm to measure eye openness — the moment your eyes stay closed too long, a loud alarm fires to wake you up.

No cloud. No lag. No subscriptions. Just pure computer vision running locally in your browser via **Streamlit + WebRTC**.

---

## ✨ Features

### 👁️ Real-Time Eye Tracking
- Detects **478 facial landmarks** using MediaPipe FaceMesh
- Tracks **6 precise landmarks per eye** for accurate EAR computation
- Renders live **green/red eye landmark overlays** directly on the video feed

### 📐 Eye Aspect Ratio (EAR) Algorithm
- Mathematically computes eye openness using the ratio of vertical to horizontal eye distances
- Displays live **EAR score** on the video frame
- Tracks cumulative **drowsy time in seconds** with millisecond precision

### 🚨 Intelligent Alarm System
- Alarm triggers only when EAR stays below threshold for a **configurable duration** — no false positives from a single blink
- Uses `simpleaudio` for instant `.wav` audio playback
- Alarm stops automatically the moment alertness is detected

### 🎛️ Fully Adjustable Thresholds
- **EAR Threshold slider** (0.0 – 0.4) — tune sensitivity to your eye shape
- **Wait Time slider** (0.0 – 5.0s) — control how long before the alarm fires

### 🌐 Browser-Based Live Video via WebRTC
- No need to install a desktop app — runs entirely in the browser
- Uses `streamlit-webrtc` with Google STUN + OpenRelay TURN servers for reliable peer connections
- Works on **Windows, Mac, and Linux**

---

## 🧠 How It Works

```
Webcam Feed (BGR)
      │
      ▼
MediaPipe FaceMesh  ──►  478 Facial Landmarks Detected
      │
      ▼
Extract 6 Eye Landmarks (Left + Right)
      │
      ▼
Calculate EAR = (P2–P6 + P3–P5) / (2 × P1–P4)
      │
      ├── EAR ≥ Threshold  ──►  Eyes Open  →  Reset Timer  →  GREEN overlay
      │
      └── EAR < Threshold  ──►  Eyes Closed  →  Start Timer
                                      │
                                      └── Timer ≥ Wait Time  →  🚨 ALARM  →  RED overlay
```

### EAR Formula

```
        |P2-P6| + |P3-P5|
EAR  =  ─────────────────
             2 |P1-P4|
```

Where P1–P6 are the 6 eye landmark coordinates. A fully open eye has EAR ≈ 0.25–0.30. A closed eye drops below **0.18** (default threshold).

---

## 🏗️ Project Structure

```
Driver-Drowsiness-Detection/
│
├── app/
│   ├── streamlit_app.py        # 🌐 Main Streamlit UI + WebRTC streamer
│   ├── drowsy_detection.py     # 🧠 Core EAR logic + MediaPipe FaceMesh
│   └── video_processor.py      # 🎥 WebRTC VideoProcessor wrapper
│
├── audio/
│   └── wake_up.wav             # 🔊 Alarm sound file
│
├── requirements.txt            # 📦 All dependencies
└── README.md
```

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| **UI Framework** | Streamlit 1.29.0 |
| **Live Video** | streamlit-webrtc 0.47.1 + WebRTC |
| **Face Landmark Detection** | MediaPipe FaceMesh |
| **Computer Vision** | OpenCV 4.8.1 |
| **Video Frame Processing** | PyAV (av 10.0.0) |
| **Alarm Audio** | simpleaudio 1.0.4 |
| **Numerical Computing** | NumPy 1.26.4 |
| **Language** | Python 3.10+ |

---

## ⚙️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/PRERITARYA/Driver-Drowsiness-Detection.git
cd Driver-Drowsiness-Detection
```

### 2. Create a virtual environment
```bash
python -m venv venv
```

Activate it:

```bash
# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
streamlit run app/streamlit_app.py
```

Open your browser at **http://localhost:8501**, allow camera permission, and press **START**. 🎬

---

## 🎛️ Configuring Thresholds

Once the app is running, use the two sliders in the sidebar to tune detection:

| Slider | Default | What it controls |
|---|---|---|
| **EAR Threshold** | `0.18` | How closed the eyes must be to count as drowsy. Lower = less sensitive. |
| **Wait Time** | `1.0s` | How many seconds of closed eyes before the alarm fires. |

---

## 📦 Requirements

```txt
streamlit==1.29.0
streamlit-webrtc==0.47.1
opencv-python==4.8.1.78
mediapipe==0.10.9
av==10.0.0
numpy==1.26.4
simpleaudio==1.0.4
pyarrow==14.0.2
```

---

## ⚠️ Important Notes

- **Alarm sound** plays on the machine where Streamlit is running (local dev). If deployed to a cloud server, the alarm won't play in the browser without additional client-side audio handling.
- **Camera access** must be granted in the browser for WebRTC to work.
- **Lighting matters** — ensure your face is well-lit for optimal landmark detection accuracy.
- MediaPipe FaceMesh works best with a **single face** in the frame (`max_num_faces=1`).

---

## 🚀 Use Cases

| 👤 Who | 💡 How |
|---|---|
| **Long-haul truck drivers** | Mount a laptop/tablet running the app for continuous monitoring |
| **Night shift drivers** | Detect micro-sleeps before they become fatal |
| **Researchers** | Use EAR data for fatigue and attention studies |
| **Fleet operators** | Integrate into driver monitoring systems |

---

## 👨‍💻 Author

<div align="center">

**Prerit Arya**
B.Tech Computer Science & Engineering

[![GitHub](https://img.shields.io/badge/GitHub-PRERITARYA-181717?style=for-the-badge&logo=github)](https://github.com/PRERITARYA)

</div>

---

## 🙏 Acknowledgements

- Core EAR algorithm adapted from the **LearnOpenCV** tutorial on driver drowsiness detection
- Face landmark detection powered by **Google MediaPipe**
- WebRTC streaming via **streamlit-webrtc** by Yuichiro Tachibana

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:f4a261,50:e76f51,100:e63946&height=120&section=footer" width="100%"/>

**⭐ If this project helped you, please give it a star!**

*Stay alert. Stay safe. 🚗💨*

</div>
