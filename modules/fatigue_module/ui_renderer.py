import cv2


class UIRenderer:

    def draw_panel(
        self,
        frame,
        data
    ):

        overlay = frame.copy()

        # PANEL BACKGROUND
        cv2.rectangle(
            overlay,
            (10, 10),
            (420, 280),
            (30, 30, 30),
            -1
        )

        # TRANSPARENCY
        alpha = 0.7

        cv2.addWeighted(
            overlay,
            alpha,
            frame,
            1 - alpha,
            0,
            frame
        )

        # TITLE
        cv2.putText(
            frame,
            "ERGOMIND AI",
            (25, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )

        # DIVIDER
        cv2.line(
            frame,
            (20, 55),
            (400, 55),
            (255, 255, 255),
            1
        )

        y = 90

        for label, value, color in data:

            text = f"{label}: {value}"

            cv2.putText(
                frame,
                text,
                (25, y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                color,
                2
            )

            y += 35

        return frame