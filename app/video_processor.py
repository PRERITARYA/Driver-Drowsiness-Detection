import av
from drowsy_detection import VideoFrameHandler


class VideoProcessor:
    def __init__(self):
        self.handler = VideoFrameHandler()
        self.thresholds = {
            "EAR_THRESH": 0.18,
            "WAIT_TIME": 1.0
        }

    def recv(self, frame):
        img = frame.to_ndarray(format="bgr24")

        processed_frame, _ = self.handler.process(img, self.thresholds)

        return av.VideoFrame.from_ndarray(processed_frame, format="bgr24")
