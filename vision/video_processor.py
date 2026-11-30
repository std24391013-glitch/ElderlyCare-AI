import cv2
import av
import mediapipe as mp

from streamlit_webrtc import VideoProcessorBase

from vision.pose_detection import PoseDetector
from vision.movement_analysis import MovementAnalyzer
from vision.fall_detection import FallDetector


class VideoProcessor(VideoProcessorBase):

    def __init__(self):

        self.pose_detector = PoseDetector()
        self.movement_analyzer = MovementAnalyzer()
        self.fall_detector = FallDetector()

    def recv(self, frame):

        try:
            image = frame.to_ndarray(format="bgr24")

            landmarks = self.pose_detector.detect_pose(image)

            posture = self.movement_analyzer.analyze(landmarks)

            alert = self.fall_detector.detect(posture)

            if landmarks is not None:

                mp.solutions.drawing_utils.draw_landmarks(
                    image,
                    landmarks,
                    mp.solutions.pose.POSE_CONNECTIONS
                )

            cv2.putText(
                image,
                f"Posture: {posture}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            cv2.putText(
                image,
                f"Status: {alert}",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 0, 255),
                2
            )

            return av.VideoFrame.from_ndarray(
                image,
                format="bgr24"
            )

        except Exception as error:

            print(f"Video Processing Error: {error}")

            return frame

    def close(self):

        self.pose_detector.close()
