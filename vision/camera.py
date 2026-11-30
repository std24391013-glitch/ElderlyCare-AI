import cv2


class Camera:

    def __init__(self, camera_index=0):

        self.camera = cv2.VideoCapture(camera_index)

    def is_opened(self):

        return (
            self.camera is not None
            and self.camera.isOpened()
        )

    def read_frame(self):

        if not self.is_opened():
            return None

        try:
            success, frame = self.camera.read()

            if success and frame is not None:
                return frame

            return None

        except Exception as error:
            print(f"Camera Error: {error}")
            return None

    def release(self):

        if self.camera is not None:
            self.camera.release()
            self.camera = None
