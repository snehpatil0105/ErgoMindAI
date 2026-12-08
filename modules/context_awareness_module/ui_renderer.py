import cv2


class ContextUIRenderer:

    def draw_context_panel(
        self,
        frame,
        active_window,
        context,
        recommendation
    ):

        overlay = frame.copy()

        cv2.rectangle(
            overlay,
            (10, 10),
            (500, 220),
            (25, 25, 25),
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
            "CONTEXT AWARENESS AI",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (0, 255, 255),
            2
        )

        cv2.line(
            frame,
            (20, 55),
            (470, 55),
            (255, 255, 255),
            1
        )

        cv2.putText(
            frame,
            f"Active App: {active_window[:35]}",
            (20, 95),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"Context: {context}",
            (20, 135),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 0),
            2
        )

        cv2.putText(
            frame,
            recommendation,
            (20, 180),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        return frame