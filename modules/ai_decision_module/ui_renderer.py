import cv2


class DecisionUIRenderer:

    def draw_ai_panel(
        self,
        frame,
        priority,
        action,
        ai_mode
    ):

        overlay = frame.copy()

        cv2.rectangle(
            overlay,
            (10, 10),
            (520, 220),
            (15, 15, 15),
            -1
        )

        alpha = 0.75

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
            "AI DECISION ENGINE",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (0, 255, 255),
            2
        )

        cv2.line(
            frame,
            (20, 55),
            (490, 55),
            (255, 255, 255),
            1
        )

        cv2.putText(
            frame,
            f"Priority: {priority}",
            (20, 95),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            2
        )

        cv2.putText(
            frame,
            f"Action: {action}",
            (20, 135),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.75,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"AI Mode: {ai_mode}",
            (20, 180),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 0),
            2
        )

        return frame