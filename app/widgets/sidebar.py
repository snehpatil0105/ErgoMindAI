# FILE: app/widgets/sidebar.py

from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QSizePolicy
)

from PyQt6.QtCore import Qt

from PyQt6.QtGui import QFont


class Sidebar(QWidget):

    def __init__(self):

        super().__init__()

        self.setup_ui()

    # ==========================
    # UI SETUP
    # ==========================

    def setup_ui(self):

        self.setFixedWidth(280)

        self.setStyleSheet(
            """
            QWidget{

                background:qlineargradient(
                    spread:pad,
                    x1:0,
                    y1:0,
                    x2:0,
                    y2:1,

                    stop:0 #0F172A,
                    stop:1 #1D4ED8
                );

                border:none;
            }
            """
        )

        # MAIN LAYOUT
        self.layout = QVBoxLayout()

        self.layout.setContentsMargins(
            24,
            28,
            24,
            28
        )

        self.layout.setSpacing(18)

        # ==========================
        # LOGO
        # ==========================

        logo = QLabel(
            "⊙ ErgoMind AI"
        )

        logo.setFont(
            QFont(
                "Segoe UI",
                18,
                700
            )
        )

        logo.setStyleSheet(
            """
            color:white;
            margin-bottom:20px;
            """
        )

        self.layout.addWidget(logo)

        # ==========================
        # NAVIGATION BUTTONS
        # ==========================

        self.dashboard_btn = self.create_button(
            "Dashboard",
            active=True
        )

        self.analytics_btn = self.create_button(
            "Analytics"
        )

        # self.reports_btn = self.create_button(
        #    "Reports"
        #  )s

        self.settings_btn = self.create_button(
            "Settings"
        )

        self.profile_btn = self.create_button(
            "Profile"
        )

        self.profile_btn.setEnabled(False)

        self.profile_btn.setToolTip(
            "Profile feature coming soon"
        )

        self.nav_buttons = [
            self.dashboard_btn,
            self.analytics_btn,
            # self.reports_btn,
            self.settings_btn,
            self.profile_btn
        ]

        self.layout.addWidget(
            self.dashboard_btn
        )

        self.layout.addWidget(
            self.analytics_btn
        )

        # self.layout.addWidget(
        #     self.reports_btn
        # )

        self.layout.addWidget(
            self.settings_btn
        )

        self.layout.addWidget(
             self.profile_btn
        )

        # PUSH REMAINING SPACE
        self.layout.addStretch()

        # ==========================
        # STATUS CARD
        # ==========================

        status_card = QFrame()

        status_card.setStyleSheet(
            """
            QFrame{

                background:rgba(
                    255,
                    255,
                    255,
                    0.08
                );

                border:1px solid rgba(
                    255,
                    255,
                    255,
                    0.10
                );

                border-radius:20px;
            }
            """
        )

        status_layout = QVBoxLayout()

        status_layout.setContentsMargins(
            18,
            18,
            18,
            18
        )

        status_layout.setSpacing(8)

        status_title = QLabel(
            "System Status"
        )

        status_title.setStyleSheet(
            """
            color:white;
            font-size:15px;
            font-weight:600;
            """
        )

        status_text = QLabel(
            "ErgoMind AI"
        )

        status_text.setStyleSheet(
            """
            color:#86EFAC;
            font-size:13px;
            """
        )

        status_layout.addWidget(
            status_title
        )

        status_layout.addWidget(
            status_text
        )

        status_card.setLayout(
            status_layout
        )

        self.layout.addWidget(
            status_card
        )

        self.setLayout(
            self.layout
        )

    # ==========================
    # CREATE BUTTON
    # ==========================

    def create_button(

        self,

        text,

        active=False
    ):

        button = QPushButton(text)

        button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        button.setMinimumHeight(56)

        button.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Fixed
        )

        if active:

            button.setStyleSheet(
                """
                QPushButton{

                    background:#2563EB;

                    color:white;

                    border:none;

                    border-radius:16px;

                    font-size:15px;

                    font-weight:600;

                    text-align:left;

                    padding-left:20px;
                }

                QPushButton:hover{

                    background:#3B82F6;
                }
                """
            )

        else:

            button.setStyleSheet(
                """
                QPushButton{

                    background:transparent;

                    color:rgba(
                        255,
                        255,
                        255,
                        0.88
                    );

                    border:none;

                    border-radius:16px;

                    font-size:15px;

                    font-weight:500;

                    text-align:left;

                    padding-left:20px;
                }

                QPushButton:hover{

                    background:rgba(
                        255,
                        255,
                        255,
                        0.08
                    );
                }
                """
            )

        return button
    
    def set_active(self, active_button):

        for button in self.nav_buttons:

            button.setStyleSheet(
                """
                QPushButton{

                    background:transparent;

                    color:rgba(
                        255,
                        255,
                        255,
                        0.88
                    );

                    border:none;

                    border-radius:16px;

                    font-size:15px;

                    font-weight:500;

                    text-align:left;

                    padding-left:20px;
                }

                QPushButton:hover{

                    background:rgba(
                        255,
                        255,
                        255,
                        0.08
                    );
                }
                """
            )

        active_button.setStyleSheet(
            """
            QPushButton{

                background:#2563EB;

                color:white;

                border:none;

                border-radius:16px;

                font-size:15px;

                font-weight:600;

                text-align:left;

                padding-left:20px;
            }

            QPushButton:hover{

                background:#3B82F6;
            }
            """
        )