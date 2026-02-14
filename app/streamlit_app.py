import asyncio
import sys

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

# streamlit_app.py
import os
import av
import cv2
import streamlit as st
from streamlit_webrtc import VideoHTMLAttributes, webrtc_streamer, RTCConfiguration
from streamlit_webrtc import VideoProcessorBase

from drowsy_detection import VideoFrameHandler

# Optional alarm sound playback (local machine only)
try:
    import simpleaudio as sa
    SIMPLEAUDIO_AVAILABLE = True
except Exception:
    SIMPLEAUDIO_AVAILABLE = False


# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Drowsiness Detection", layout="centered")
st.title("Driver Drowsiness Detection")


# ---------------- USER CONTROLS ----------------
col1, col2 = st.columns(2)

with col1:
    EAR_THRESH = st.slider("Eye Aspect Ratio threshold", 0.0, 0.4, 0.18, 0.01)

with col2:
    WAIT_TIME = st.slider("Seconds to wait before sounding alarm", 0.0, 5.0, 1.0, 0.25)

thresholds = {"EAR_THRESH": EAR_THRESH, "WAIT_TIME": WAIT_TIME}


# ---------------- ALARM PLAYER ----------------
ALARM_ENABLED = True
ALARM_FILE = os.path.join("audio", "wake_up.wav")

class DrowsyProcessor(VideoProcessorBase):
    def __init__(self):
        self.handler = VideoFrameHandler()

    def recv(self, frame: av.VideoFrame):
        img = frame.to_ndarray(format="bgr24").copy()

        processed_frame, play_alarm = self.handler.process(img, thresholds)

        if play_alarm and ALARM_ENABLED:
            alarm_player.play()
        else:
            alarm_player.stop()

        return av.VideoFrame.from_ndarray(processed_frame, format="bgr24")

class AlarmPlayer:
    def __init__(self, wav_path):
        self.wav_path = wav_path
        self._playing = False
        self._play_obj = None
        self._wave_data = None
        self._params = None

        if SIMPLEAUDIO_AVAILABLE and os.path.exists(self.wav_path):
            try:
                import wave
                wf = wave.open(self.wav_path, "rb")
                self._wave_data = wf.readframes(wf.getnframes())
                self._params = (
                    wf.getnchannels(),
                    wf.getsampwidth(),
                    wf.getframerate(),
                )
                wf.close()
            except Exception:
                self._wave_data = None

    def play(self):
        if not SIMPLEAUDIO_AVAILABLE or self._wave_data is None:
            return
        if self._playing:
            return

        try:
            self._play_obj = sa.play_buffer(
                self._wave_data,
                num_channels=self._params[0],
                bytes_per_sample=self._params[1],
                sample_rate=self._params[2],
            )
            self._playing = True
        except Exception:
            self._playing = False

    def stop(self):
        if self._play_obj:
            try:
                self._play_obj.stop()
            except Exception:
                pass
        self._playing = False


alarm_player = AlarmPlayer(ALARM_FILE)





# ---------------- WEBRTC CONFIG ----------------
RTC_CONFIGURATION = RTCConfiguration(
    {
        "iceServers": [
            {
                "urls": ["stun:stun.l.google.com:19302"]
            },
            {
                "urls": [
                    "turn:openrelay.metered.ca:80",
                    "turn:openrelay.metered.ca:443",
                    "turn:openrelay.metered.ca:443?transport=tcp",
                ],
                "username": "openrelayproject",
                "credential": "openrelayproject",
            },
        ]
    }
)


webrtc_streamer(
    key="drowsiness-detection",
    async_processing=True,
    video_processor_factory=DrowsyProcessor,
    rtc_configuration=RTC_CONFIGURATION,
    media_stream_constraints={"video": True, "audio": False},
    video_html_attrs=VideoHTMLAttributes(autoPlay=True, controls=False, muted=True),
)


# ---------------- FOOTER ----------------
st.write(
    "**Notes:** This plays alarm sound on the machine where Streamlit runs (local dev). "
    "If deployed online, the alarm won't play in the browser without client-side audio handling."
)

st.markdown("---")
st.write("Author: Adapted from LearnOpenCV tutorial — MediaPipe + EAR")
