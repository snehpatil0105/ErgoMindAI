import time

from ultralytics import YOLO

from pathlib import Path

class MobileDetector:

    def __init__(self):

        # LOAD YOLO MODEL
        model_path = (
            Path(__file__).resolve().parents[2]
            / "yolov8n.pt"
        )

        self.model = YOLO(str(model_path))

        # MOBILE TIMER
        self.mobile_start_time = None
        self.mobile_detected = False

        self.missed_frames = 0
        self.phone_confidence = 0

        self.confirm_frames = 0
        self.lost_frames = 0
        self.phone_visible = False

        # DETECTION STABILITY
        self.detection_frames = 0

    # ==========================
    # DETECT MOBILE
    # ==========================

    def detect_mobile(
        self,
        frame
    ):

        results = self.model(
            frame,
            verbose=False,
            conf=0.75
        )

        phone_detected = False
        for result in results:

            for box in result.boxes:

                class_id = int(box.cls[0])

                class_name = (
                    self.model.names[class_id]
                )

                # MOBILE DETECTION
                if class_name == "cell phone":

                    x1, y1, x2, y2 = box.xyxy[0]
                    box_width = x2 - x1
                    box_height = y2 - y1
                    area = box_width * box_height
                    confidence = float(box.conf[0])

                    if area < 18000:
                        continue

                    frame_height, frame_width = frame.shape[:2]

                    center_x = (x1 + x2) / 2
                    center_y = (y1 + y2) / 2

                    # ==========================
                    # VALID PHONE REGION
                    # ==========================

                    valid_x = (
                        center_x > frame_width * 0.15
                        and
                        center_x < frame_width * 0.85
                    )

                    valid_y = (
                        center_y > frame_height * 0.15
                        and
                        center_y < frame_height * 0.90
                    )

                    # ==========================
                    # PHONE SIZE CHECK
                    # ==========================

                    valid_size = (
                        area > 18000
                    )

                    # ==========================
                    # FINAL VALIDATION
                    # ==========================

                    if (
                        confidence > 0.75
                        and valid_x
                        and valid_y
                        and valid_size
                    ):

                        self.confirm_frames += 1
                        self.lost_frames = 0

                        if self.confirm_frames >= 2:

                            phone_detected = True

                            self.phone_visible = True

                            self.phone_confidence = confidence

                            self.detection_frames += 1

        # ==========================
        # PHONE FOUND
        # ==========================

        if phone_detected:

            self.phone_visible = True

            self.lost_frames = 0

            if not self.mobile_detected:

                self.mobile_start_time = time.time()

                self.mobile_detected = True

            elapsed_time = (
                time.time()
                - self.mobile_start_time
            )

        # ==========================
        # PHONE NOT FOUND
        # ==========================

        else:

            self.lost_frames += 1

            # SMALL BUFFER
            if self.lost_frames > 8:

                self.phone_visible = False

                self.mobile_detected = False

                self.confirm_frames = 0

                self.phone_confidence = 0

                self.detection_frames = 0

                elapsed_time = 0

            else:

                # HOLD LAST STATE FOR FEW FRAMES
                elapsed_time = (
                    time.time()
                    - self.mobile_start_time
                ) if self.mobile_start_time else 0

        return (
            self.phone_visible,
            elapsed_time
        )