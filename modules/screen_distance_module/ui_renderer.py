import cv2


class DistanceUIRenderer:

    def draw_distance_panel(
        self,
        frame,
        distance,
        status,
        recommendation
    ):

        overlay = frame.copy()

        cv2.rectangle(
            overlay,
            (10, 10),
            (450, 180),
            (20, 20, 20),
            -1
        )

        alpha = 0.7

        cv2.addWeighted(
            overlay,
            alpha,
            frame,
            1 - alpha,
            0,
            frame
        )

        cv2.putText(
            frame,
            "SCREEN DISTANCE AI",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (0, 255, 255),
            2
        )

        cv2.line(
            frame,
            (20, 55),
            (420, 55),
            (255, 255, 255),
            1
        )

        cv2.putText(
            frame,
            f"Distance: {distance} cm",
            (20, 90),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Status: {status}",
            (20, 125),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )

        cv2.putText(
            frame,
            recommendation,
            (20, 160),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        return frame