class MovementAnalyzer:

    def analyze(self, landmarks):

        if landmarks is None:
            return "Unknown"

        points = landmarks.landmark

        # نقاط الجسم الأساسية
        left_shoulder = points[11]
        right_shoulder = points[12]

        left_hip = points[23]
        right_hip = points[24]

        left_knee = points[25]
        right_knee = points[26]

        # التأكد من وضوح النقاط
        required_points = [
            left_shoulder,
            right_shoulder,
            left_hip,
            right_hip,
            left_knee,
            right_knee
        ]

        for point in required_points:
            if point.visibility < 0.5:
                return "Unknown"

        # حساب متوسط مواقع الجسم
        shoulder_y = (
            left_shoulder.y + right_shoulder.y
        ) / 2

        hip_y = (
            left_hip.y + right_hip.y
        ) / 2

        knee_y = (
            left_knee.y + right_knee.y
        ) / 2

        # تحليل وضعية الجسم بشكل أولي
        if abs(shoulder_y - hip_y) < 0.15:
            return "Possibly Lying"

        elif abs(hip_y - knee_y) < 0.12:
            return "Possibly Sitting"

        else:
            return "Possibly Standing"
