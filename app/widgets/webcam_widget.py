# FILE: app/widgets/webcam_widget.py

import cv2

from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QFrame
)

from PyQt6.QtGui import (
    QImage,
    QPixmap,
    QFont
)

from PyQt6.QtCore import Qt


class WebcamWidget(QWidget):

    def __init__(self, shared_state):

        super().__init__()

        self.state = shared_state

        self.setup_ui()

    # ==========================================
    # UI SETUP
    # ==========================================

    def setup_ui(self):

        self.setMinimumHeight(360)
        self.setMaximumHeight(480)

        main_layout = QHBoxLayout()

        main_layout.setContentsMargins(
            0,
            0,
            0,
            0
        )

        main_layout.setSpacing(24)

        self.setLayout(main_layout)

        # ==========================================
        # CAMERA CONTAINER
        # ==========================================

        camera_container = QFrame()

        camera_container.setStyleSheet(
            """
            QFrame{

                background:#020617;

                border:1px solid #1E293B;

                border-radius:30px;
            }
            """
        )

        camera_layout = QVBoxLayout()

        camera_layout.setContentsMargins(
            10,
            10,
            10,
            10
        )

        camera_layout.setSpacing(10)

        camera_container.setLayout(camera_layout)

        # ==========================================
        # TOP BAR
        # ==========================================

        top_bar = QHBoxLayout()

        
        self.live_badge = QLabel("⚪ OFFLINE")

        self.live_badge.setFixedHeight(34)

        self.live_badge.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.live_badge.setStyleSheet(
            """
            background:#111827;
            color:white;
            border-radius:12px;
            padding-left:14px;
            padding-right:14px;
            font-size:13px;
            font-weight:700;
            """
        )

        top_bar.addWidget(self.live_badge)

        camera_layout.addLayout(top_bar)

        # ==========================================
        # CAMERA LABEL
        # ==========================================

        self.camera_label = QLabel()

        self.camera_label.setMinimumSize(520, 300)

        self.camera_label.setMaximumHeight(520)

        self.camera_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.camera_label.setScaledContents(False)

        self.camera_label.setStyleSheet(
            """
            background:#020617;

            border-radius:18px;
            """
        )

        self.camera_label.setText(
            "Starting AI Camera..."
        )

        self.camera_label.setStyleSheet(
            """
            color:#CBD5E1;

            background:#020617;

            border-radius:18px;

            font-size:16px;
            """
        )

        camera_layout.addWidget(self.camera_label)

        # ==========================================
        # FOOTER
        # ==========================================

        footer = QHBoxLayout()

        self.fps_label = QLabel("FPS: 0")
        self.fps_label.setStyleSheet("color:#94A3B8; font-size:12px;")
        footer.addWidget(self.fps_label)
        footer.addStretch()

        self.resolution_label = QLabel(
            "Resolution: --"
        )

        self.resolution_label.setStyleSheet(
            """
            color:#94A3B8;

            font-size:12px;
            """
        )

        footer.addWidget(self.resolution_label)

        camera_layout.addLayout(footer)

        # ==========================================
        # STATUS PANEL
        # ==========================================

        status_panel = QFrame()

        status_panel.setMaximumHeight(470)

        status_panel.setFixedWidth(240)

        status_panel.setStyleSheet(
            """
            QFrame{

                background:#0F172A;

                border:1px solid #1E293B;

                border-radius:24px;
            }
            """
        )

        status_layout = QVBoxLayout()

        status_layout.setContentsMargins(
            14,
            10,
            14,
            10
        )

        status_layout.setSpacing(3)

        status_panel.setLayout(status_layout)

        # ==========================================
        # STATUS ITEMS
        # ==========================================

        self.posture_status = self.create_status_item(
            "🧍",
            "Posture",
            "Analyzing"
        )

        self.fatigue_status = self.create_status_item(
            "😊",
            "Fatigue",
            "Analyzing"
        )

        self.head_status = self.create_status_item(
            "🧠",
            "Head Position",
            "Neutral"
        )

        self.distance_status = self.create_status_item(
            "🖥",
            "Screen Distance",
            "Optimal"
        )

        self.mobile_status = self.create_status_item(
            "📱",
            "Mobile Usage",
            "None"
        )

        status_layout.addWidget(self.posture_status)

        status_layout.addWidget(self.fatigue_status)

        status_layout.addWidget(self.head_status)

        status_layout.addWidget(self.distance_status)

        status_layout.addWidget(self.mobile_status)

        status_layout.addStretch()

        content_wrapper = QFrame()

        content_layout = QHBoxLayout()

        content_layout.setContentsMargins(
            0,
            0,
            0,
            0
        )

        content_layout.setSpacing(14)

        content_wrapper.setLayout(content_layout)

        content_layout.addWidget(
            camera_container,
            72
        )

        content_layout.addWidget(
            status_panel,
            28
        )

        main_layout.addWidget(content_wrapper)
    # ==========================================
    # STATUS ITEM
    # ==========================================

    def create_status_item(

        self,

        icon,

        title,

        value
    ):

        frame = QFrame()

        frame.setStyleSheet(
            """
            QFrame{

                border-bottom:1px solid #1E293B;
            }
            """
        )

        layout = QVBoxLayout()

        layout.setSpacing(0)

        frame.setLayout(layout)

        title_label = QLabel(
            f"{icon}  {title}"
        )

        title_label.setStyleSheet(
            """
            color:#CBD5E1;

            font-size:13px;

            font-weight:600;

            background:transparent;
            """
        )

        value_label = QLabel(value)

        value_label.setStyleSheet(
            """
            color:#22C55E;

            font-size:15px;

            font-weight:700;

            background:transparent;
            """
        )

        layout.addWidget(title_label)

        layout.addWidget(value_label)

        frame.value_label = value_label

        return frame

    # ==========================================
    # UPDATE FRAME
    # ==========================================

    def update_frame(self):

        frame = self.state.current_frame

        if frame is None or frame.size == 0:

            self.camera_label.clear()

            self.camera_label.setText(
                "Camera Offline"
            )

            self.live_badge.setText(
                "⚪ OFFLINE"
            )

            self.fps_label.setText("FPS: 0")
            self.resolution_label.setText("Resolution: --")

            for item in (
                self.posture_status,
                self.fatigue_status,
                self.head_status,
                self.distance_status,
                self.mobile_status
            ):
                item.value_label.setText("Unavailable")

            return

        # OpenCV frames are BGR; Qt expects RGB.
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w, _ = rgb.shape
        image = QImage(
            rgb.data, w, h, int(rgb.strides[0]),
            QImage.Format.Format_RGB888
        ).copy()
        pixmap = QPixmap.fromImage(image).scaled(
            self.camera_label.size(),
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.FastTransformation
        )
        self.camera_label.setPixmap(pixmap)
        self.resolution_label.setText(f"Resolution: {w}x{h}")
        self.live_badge.setText("🔴 LIVE")

        # ==========================================
        # UPDATE LIVE STATUS
        # ==========================================

        self.posture_status.value_label.setText(
            self.state.posture_status
        )

        self.fatigue_status.value_label.setText(
            self.state.fatigue_level
        )

        fatigue_text = (
            self.state.fatigue_level
        )

        if "High" in fatigue_text:

            fatigue_color = "#EF4444"

        elif "Moderate" in fatigue_text:

            fatigue_color = "#F59E0B"

        else:

            fatigue_color = "#22C55E"

        self.fatigue_status.value_label.setStyleSheet(
            f"""
            color:{fatigue_color};

            font-size:15px;

            font-weight:700;

            background:transparent;
            """
        )

        self.head_status.value_label.setText(
            self.state.head_position
        )

        self.distance_status.value_label.setText(
            self.state.distance_status
        )

        self.mobile_status.value_label.setText(
            self.state.mobile_status
        )

        self.fps_label.setText(
            f"FPS: {int(self.state.fps)}"
        )