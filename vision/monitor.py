from vision.camera import Camera
from vision.pose_detection import PoseDetector
from vision.movement_analysis import MovementAnalyzer
from vision.fall_detection import FallDetector


class ElderlyMonitor:

    def __init__(self):

        self.camera = Camera()
        self.pose_detector = PoseDetector()
        self.movement_analyzer = MovementAnalyzer()
        self.fall_detector = FallDetector()

    def start(self):

        if not self.camera.is_opened():
            return "Camera Not Available"

        frame = self.camera.read_frame()

        if frame is None:
            return "Frame Not Available"

        landmarks = self.pose_detector.detect_pose(frame)

        posture = self.movement_analyzer.analyze(landmarks)

        alert = self.fall_detector.detect(posture)

        return {
            "posture": posture,
            "alert": alert
        }

    def stop(self):

    if self.camera is not None:
        self.camera.release()

    if self.pose_detector is not None:
        self.pose_detector.close()
