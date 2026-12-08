from PyQt6.QtWidgets import (

    QWidget,
    QLabel,
    QPushButton,

    QVBoxLayout,
    QHBoxLayout,

    QFrame
)

from PyQt6.QtCore import Qt


class ProfilePage(QWidget):

    def __init__(self, shared_state):

        super().__init__()

        self.state = shared_state

        self.setup_ui()

    def setup_ui(self):

        self.setStyleSheet(
            """
            QWidget{

                background:#F8FAFC;
            }
            """
        )

        main_layout = QVBoxLayout()

        main_layout.setContentsMargins(
            40,
            40,
            40,
            40
        )

        main_layout.setSpacing(25)

        # ==========================
        # TITLE
        # ==========================

        title = QLabel("Profile")

        title.setStyleSheet(
            """
            font-size:34px;
            font-weight:700;
            color:#0F172A;
            """
        )

        main_layout.addWidget(title)

        # ==========================
        # PROFILE CARD
        # ==========================

        profile_card = QFrame()

        profile_card.setStyleSheet(
            """
            QFrame{

                background:white;

                border-radius:24px;

                border:1px solid #E2E8F0;
            }
            """
        )

        card_layout = QVBoxLayout()

        card_layout.setContentsMargins(
            35,
            35,
            35,
            35
        )

        card_layout.setSpacing(20)

        # USERNAME
        username = QLabel(
            f"Username: {self.state.username}"
        )

        username.setStyleSheet(
            """
            font-size:18px;
            font-weight:600;
            color:#0F172A;
            """
        )

        # EMAIL
        email = QLabel(
            f"Email: {self.state.email}"
        )

        email.setStyleSheet(
            """
            font-size:16px;
            color:#475569;
            """
        )

        # FACE STATUS
        self.face_status = QLabel(
            "Face Verification: Not Verified"
        )

        self.face_status.setStyleSheet(
            """
            font-size:16px;
            color:#DC2626;
            font-weight:600;
            """
        )

        # VERIFY BUTTON
        self.verify_btn = QPushButton(
            "Verify Your Face"
        )

        self.verify_btn.setMinimumHeight(55)

        self.verify_btn.setStyleSheet(
            """
            QPushButton{

                background:#2563EB;

                color:white;

                border:none;

                border-radius:16px;

                font-size:16px;

                font-weight:600;
            }

            QPushButton:hover{

                background:#1D4ED8;
            }
            """
        )

        # CHANGE PASSWORD
        self.password_btn = QPushButton(
            "Change Password"
        )

        self.password_btn.setMinimumHeight(55)

        self.password_btn.setStyleSheet(
            """
            QPushButton{

                background:#F1F5F9;

                color:#0F172A;

                border:none;

                border-radius:16px;

                font-size:16px;

                font-weight:600;
            }
            """
        )

        # LOGOUT BUTTON
        self.logout_btn = QPushButton(
            "Logout"
        )

        self.logout_btn.setMinimumHeight(55)

        self.logout_btn.setStyleSheet(
            """
            QPushButton{

                background:#DC2626;

                color:white;

                border:none;

                border-radius:16px;

                font-size:16px;

                font-weight:700;
            }

            QPushButton:hover{

                background:#B91C1C;
            }
            """
        )

        card_layout.addWidget(username)

        card_layout.addWidget(email)

        card_layout.addSpacing(15)

        card_layout.addWidget(self.face_status)

        card_layout.addWidget(self.verify_btn)

        card_layout.addWidget(self.password_btn)

        card_layout.addSpacing(20)

        card_layout.addWidget(self.logout_btn)

        profile_card.setLayout(card_layout)

        main_layout.addWidget(profile_card)

        main_layout.addStretch()

        self.setLayout(main_layout)