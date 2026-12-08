# FILE: app/widgets/topbar.py

from PyQt6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QFrame,
    QSizePolicy
)

from PyQt6.QtCore import Qt

from PyQt6.QtGui import (
    QFont
)


class Topbar(QWidget):

    def __init__(self):

        super().__init__()

        self.setup_ui()

    # =========================================
    # UI SETUP
    # =========================================

    def setup_ui(self):

        self.setFixedHeight(100)

        self.setStyleSheet(
            """
            background:#FFFFFF;
            border:none;
            """
        )

        # =========================================
        # MAIN LAYOUT
        # =========================================

        main_layout = QHBoxLayout()

        main_layout.setContentsMargins(
            10,
            10,
            10,
            10
        )

        main_layout.setSpacing(20)

        self.setLayout(main_layout)

        # =========================================
        # LEFT SECTION
        # =========================================

        left_section = QVBoxLayout()

        left_section.setSpacing(2)

        self.title = QLabel("Dashboard")

        self.title.setFont(
            QFont(
                "Segoe UI",
                20,
                700
            )
        )

        self.title.setStyleSheet(
            """
            color:#0F172A;
            background:transparent;
            """
        )

        self.subtitle = QLabel(
            "Welcome back!"
        )

        self.subtitle.setStyleSheet(
            """
            color:#64748B;
            font-size:14px;
            font-weight:500;
            background:transparent;
            """
        )

        self.subtitle.setTextFormat(
            Qt.TextFormat.PlainText
        )

        left_section.addWidget(self.title)

        left_section.addWidget(self.subtitle)

        left_container = QWidget()

        left_container.setLayout(left_section)

        left_container.setMinimumWidth(220)

        main_layout.addWidget(left_container)

        # =========================================
        # SEARCH BAR
        # =========================================

        self.search = QLineEdit()

        self.search.setPlaceholderText(
            "🔍  Search anything..."
        )

        self.search.setFixedHeight(54)

        self.search.setMinimumWidth(260)

        self.search.setMaximumWidth(500)

        self.search.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed
        )

        self.search.setStyleSheet(
            """
            QLineEdit{

                background:#F8FAFC;

                border:1px solid #E2E8F0;

                border-radius:20px;

                padding-left:20px;

                padding-right:20px;

                color:#0F172A;

                font-size:14px;
            }

            QLineEdit:focus{

                border:2px solid #2563EB;

                background:white;
            }
            """
        )

        main_layout.addWidget(
            self.search,
            stretch=1
        )

        # =========================================
        # PRODUCTIVITY STATUS CHIP
        # =========================================

        self.status_chip = QLabel(
            "⚪ Neutral"
        )

        self.status_chip.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.status_chip.setFixedHeight(48)

        self.status_chip.setMinimumWidth(150)

        self.status_chip.setStyleSheet(
            """
            background:#F1F5F9;

            border:none;

            border-radius:18px;

            color:#64748B;

            font-size:14px;

            font-weight:700;

            padding-left:12px;

            padding-right:12px;
            """
        )

        main_layout.addWidget(
            self.status_chip
        )

        # =========================================
        # NOTIFICATION BUTTON
        # =========================================

        notify_btn = QPushButton("🔔")

        notify_btn.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        notify_btn.setFixedSize(
            48,
            48
        )

        notify_btn.setStyleSheet(
            """
            QPushButton{

                background:#F8FAFC;

                border:none;

                border-radius:16px;

                font-size:18px;
            }

            QPushButton:hover{

                background:#EFF6FF;
            }
            """
        )

        main_layout.addWidget(notify_btn)

    def update_header(
        self,
        title,
        subtitle=""
    ):

        self.title.setText(title)

        self.subtitle.setText(subtitle)

    def update_productivity_status(
        self,
        category
    ):

        if category == "Productive":

            self.status_chip.setText(
                "🟢 Productive"
            )

            self.status_chip.setStyleSheet(
                """
                background:#DCFCE7;
                border:none;
                border-radius:18px;
                color:#16A34A;
                font-size:14px;
                font-weight:700;
                padding-left:12px;
                padding-right:12px;
                """
            )

        elif category == "Distracting":

            self.status_chip.setText(
                "🔴 Distracting"
            )

            self.status_chip.setStyleSheet(
                """
                background:#FEE2E2;
                border:none;
                border-radius:18px;
                color:#DC2626;
                font-size:14px;
                font-weight:700;
                padding-left:12px;
                padding-right:12px;
                """
            )

        else:

            self.status_chip.setText(
                "⚪ Neutral"
            )

            self.status_chip.setStyleSheet(
                """
                background:#F1F5F9;
                border:none;
                border-radius:18px;
                color:#64748B;
                font-size:14px;
                font-weight:700;
                padding-left:12px;
                padding-right:12px;
                """
            )