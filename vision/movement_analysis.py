
class MovementAnalyzer:

    def analyze(self, landmarks):

        if landmarks is None:
            return "Unknown"

        points = landmarks.landmark

        # نقاط الكتف والورك
        left_shoulder = points[11]
        right_shoulder = points[12]

        left_hip = points[23]
        right_hip = points[24]

        # التأكد من وضوح النقاط
        required_points = [
            left_shoulder,
            right_shoulder,
            left_hip,
            right_hip
        ]

        for point in required_points:

            if (
                point.visibility < 0.6
                or not (0 <= point.x <= 1)
                or not (0 <= point.y <= 1)
            ):
                return "Unknown"

        # حساب مركز الكتفين والوركين
        shoulder_x = (
            left_shoulder.x + right_shoulder.x
        ) / 2

        shoulder_y = (
            left_shoulder.y + right_shoulder.y
        ) / 2

        hip_x = (
            left_hip.x + right_hip.x
        ) / 2

        hip_y = (
            left_hip.y + right_hip.y
        ) / 2

        # حساب اتجاه الجذع
        horizontal_difference = abs(
            shoulder_x - hip_x
        )

        vertical_difference = abs(
            shoulder_y - hip_y
        )

        if horizontal_difference > vertical_difference * 1.5:
            return "Possibly Horizontal"

        elif vertical_difference > horizontal_difference * 1.5:
            return "Possibly Upright"

        else:
            return "Uncertain"
