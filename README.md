🚗 Driver Drowsiness Detection using Computer Vision

This project detects driver drowsiness in real-time using MediaPipe FaceMesh + Eye Aspect Ratio (EAR) and triggers an alarm when the driver's eyes remain closed for a certain duration.

Features

Real-time webcam detection

Eye landmark tracking

EAR calculation

Drowsiness alert

Alarm sound

Streamlit Web App

🧠 Tech Stack

Python

OpenCV

MediaPipe

Streamlit

WebRTC

⚙️ Installation (2 Minutes Setup)
1️⃣ Clone the repository
git clone https://github.com/YOUR_USERNAME/Driver-Drowsiness-Detection.git
cd Driver-Drowsiness-Detection

2️⃣ Create virtual environment
python -m venv venv


Activate:

Windows

venv\Scripts\activate


Mac/Linux

source venv/bin/activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Run the app
streamlit run app/streamlit_app.py


Open browser:

http://localhost:8501


Allow camera permission and press START.

How it Works

The system calculates Eye Aspect Ratio (EAR).
If EAR falls below threshold for a certain time → alarm triggers.
