import math


class EyeAnalyzer:

    def calculate_distance(self, point1, point2):

        x1, y1 = point1
        x2, y2 = point2

        distance = math.sqrt(
            (x2 - x1) ** 2 +
            (y2 - y1) ** 2
        )

        return distance

    def calculate_eye_ratio(
        self,
        top_point,
        bottom_point,
        left_point,
        right_point
    ):

        vertical_distance = self.calculate_distance(
            top_point,
            bottom_point
        )

        horizontal_distance = self.calculate_distance(
            left_point,
            right_point
        )

        if horizontal_distance == 0:
            return 0

        eye_ratio = vertical_distance / horizontal_distance

        return eye_ratio

    def detect_blink(self, eye_ratio):

        if eye_ratio < 0.20:
            return "Blinking"

        elif eye_ratio < 0.25:
            return "Tired Eyes"

        else:
            return "Eyes Open"