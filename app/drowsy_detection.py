
# drowsy_detection.py
import time
import numpy as np
import mediapipe as mp
import cv2

drawing_utils = mp.solutions.drawing_utils
mp_facemesh = mp.solutions.face_mesh

# Landmark indices chosen for EAR
LEFT_EYE_IDXS = [362, 385, 387, 263, 373, 380]
RIGHT_EYE_IDXS = [33, 160, 158, 133, 153, 144]


def distance(p1, p2):
    """L2 distance between two (x, y) tuples"""
    return ((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2) ** 0.5

def denormalize_coordinates(x, y, frame_w, frame_h):
    """Convert normalized mediapipe coords to pixel coords"""
    if 0 <= x <= 1 and 0 <= y <= 1:
        return int(x * frame_w), int(y * frame_h)
    return None

def get_ear(landmarks, idxs, frame_w, frame_h):
    """Compute EAR for one eye and return denormalized coordinates.

    landmarks: list of NormalizedLandmark
    idxs: 6 indices in order P1..P6
    """
    coords = []
    try:
        for i in idxs:
            lm = landmarks[i]
            coord = denormalize_coordinates(lm.x, lm.y, frame_w, frame_h)
            coords.append(coord)

        P2_P6 = distance(coords[1], coords[5])
        P3_P5 = distance(coords[2], coords[4])
        P1_P4 = distance(coords[0], coords[3])

        ear = (P2_P6 + P3_P5) / (2.0 * P1_P4) if P1_P4 != 0 else 0.0
    except Exception:
        ear = 0.0
        coords = None

    return ear, coords


def calculate_avg_ear(landmarks, image_w, image_h):
    left_ear, left_coords = get_ear(landmarks, LEFT_EYE_IDXS, image_w, image_h)
    right_ear, right_coords = get_ear(landmarks, RIGHT_EYE_IDXS, image_w, image_h)
    avg_ear = (left_ear + right_ear) / 2.0
    return avg_ear, (left_coords, right_coords)


def get_mediapipe_app(max_num_faces=1, refine_landmarks=True, min_detection_confidence=0.5, min_tracking_confidence=0.5):
    """Return an initialized FaceMesh object."""
    return mp_facemesh.FaceMesh(
        max_num_faces=max_num_faces,
        refine_landmarks=refine_landmarks,
        min_detection_confidence=min_detection_confidence,
        min_tracking_confidence=min_tracking_confidence,
    )


def plot_eye_landmarks(frame, left_coords, right_coords, color=(0, 255, 0)):
    """Draw small circles for eye landmarks and return a horizontally flipped frame for selfie-view."""
    for lm_coords in [left_coords, right_coords]:
        if lm_coords:
            for coord in lm_coords:
                # coord can be None if denormalization failed
                if coord:
                    cv2.circle(frame, coord, 2, color, -1)
    # flip for selfie view
    return cv2.flip(frame, 1)


# We'll import cv2 only when needed to avoid top-level dependency issues in some environments
import cv2


class VideoFrameHandler:
    def __init__(self):
        self.eye_idxs = {"left": LEFT_EYE_IDXS, "right": RIGHT_EYE_IDXS}
        self.RED = (0, 0, 255)
        self.GREEN = (0, 255, 0)
        self.facemesh_model = get_mediapipe_app()

        self.state_tracker = {
            "start_time": time.perf_counter(),
            "DROWSY_TIME": 0.0,
            "COLOR": self.GREEN,
            "play_alarm": False,
        }
        self.EAR_txt_pos = (10, 30)

    def process(self, frame: np.ndarray, thresholds: dict):
        # frame expected in BGR
        # Convert to RGB as mediapipe expects RGB
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Improve performance by marking not writeable
        frame_rgb.flags.writeable = False
        frame_h, frame_w, _ = frame_rgb.shape

        results = self.facemesh_model.process(frame_rgb)

        # default: flip frame for selfie view in the "no-detection" branch later
        play_alarm = False

        if results.multi_face_landmarks:
            landmarks = results.multi_face_landmarks[0].landmark
            EAR, coords = calculate_avg_ear(landmarks, frame_w, frame_h)

            # Plot landmarks on the original BGR frame (not the rgb copy). We'll draw then flip.
            frame = plot_eye_landmarks(frame, coords[0], coords[1], self.state_tracker["COLOR"])

            if EAR < thresholds["EAR_THRESH"]:
                end_time = time.perf_counter()
                self.state_tracker["DROWSY_TIME"] += end_time - self.state_tracker["start_time"]
                self.state_tracker["start_time"] = end_time
                self.state_tracker["COLOR"] = self.RED

                if self.state_tracker["DROWSY_TIME"] >= thresholds["WAIT_TIME"]:
                    self.state_tracker["play_alarm"] = True
                    play_alarm = True
            else:
                self.state_tracker["start_time"] = time.perf_counter()
                self.state_tracker["DROWSY_TIME"] = 0.0
                self.state_tracker["COLOR"] = self.GREEN
                self.state_tracker["play_alarm"] = False

            EAR_txt = f"EAR: {round(EAR, 2)}"
            DROWSY_TIME_txt = f"DROWSY: {round(self.state_tracker['DROWSY_TIME'], 3)} Secs"

            # put text (note: frame is already flipped by plot_eye_landmarks)
            frame = cv2.putText(frame, EAR_txt, self.EAR_txt_pos, cv2.FONT_HERSHEY_SIMPLEX, 0.7, self.state_tracker["COLOR"], 2)
            frame = cv2.putText(frame, DROWSY_TIME_txt, (10, int(frame_h // 2 * 1.7)), cv2.FONT_HERSHEY_SIMPLEX, 0.7, self.state_tracker["COLOR"], 2)

        else:
            # no detection: reset trackers and present a flipped frame for selfie view
            self.state_tracker["start_time"] = time.perf_counter()
            self.state_tracker["DROWSY_TIME"] = 0.0
            self.state_tracker["COLOR"] = self.GREEN
            self.state_tracker["play_alarm"] = False
            frame = cv2.flip(frame, 1)

        return frame, self.state_tracker["play_alarm"]

