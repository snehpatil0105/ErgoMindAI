class ScreenDistanceAnalyzer:

    def estimate_distance(
        self,
        face_width
    ):

        # Approximate estimation
       def estimate_distance(self, face_width):

            if face_width <= 0:
                return None

            distance = 6000 / face_width

            return round(distance, 1)

    def analyze_distance(
        self,
        estimated_distance
    ):
        if estimated_distance is None:
            return (
                "Unknown",
                "Unable to estimate screen distance"
            )

        if estimated_distance < 45:

            status = "Too Close"

            recommendation = (
                "Move farther from screen"
            )

        elif estimated_distance <= 75:

            status = "Ideal Distance"

            recommendation = (
                "Good screen distance"
            )

        else:

            status = "Too Far"

            recommendation = (
                "Move slightly closer"
            )

        return status, recommendation