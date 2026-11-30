import time


class FallDetector:

    def __init__(self):
        self.previous_posture = None
        self.change_time = None
        self.alert_active = False

    def detect(self, posture):

        current_time = time.time()

        if posture == "Unknown":
            return "Insufficient Data"

        if posture == "Possibly Lying":

            if self.previous_posture != "Possibly Lying":
                self.change_time = current_time

            elif self.change_time is not None:
                elapsed = current_time - self.change_time

                if elapsed >= 5:
                    self.alert_active = True

        else:
            self.change_time = None
            self.alert_active = False

        self.previous_posture = posture

        if self.alert_active:
            return "Possible Fall - Check Required"

        return "Normal Monitoring"
