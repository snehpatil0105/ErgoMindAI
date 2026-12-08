from PyQt6.QtWidgets import (

    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,

    QVBoxLayout,
    QHBoxLayout,

    QFrame,
    QMessageBox
)
from auth.email_sender import EmailSender

from PyQt6.QtCore import Qt

from auth.auth_theme import (
    MAIN_STYLE
)

from auth.otp_manager import (
    OTPManager
)


class OTPVerificationWindow(QWidget):

    def __init__(

        self,

        otp_manager,

        user_email,

        username
    ):

        super().__init__()

        self.otp_manager = (
            otp_manager
        )

        self.user_email = (
            user_email
        )

        self.username = username

        self.setWindowTitle(
            "ErgoMind AI - OTP Verification"
        )

        self.resize(1450, 850)

        self.setStyleSheet(
            MAIN_STYLE
        )

        self.setup_ui()

    # ==========================
    # UI SETUP
    # ==========================

    def resend_otp(self):

        otp = self.otp_manager.generate_otp()

        success = EmailSender().send_otp(
            self.user_email,
            otp
        )

        if success:

            for box in self.otp_boxes:
                box.clear()

            QMessageBox.information(
                self,
                "Success",
                "New OTP sent successfully."
            )

        else:

            self.otp_manager.current_otp = None

            QMessageBox.warning(
                self,
                "Error",
                "Failed to send OTP."
            )

    def setup_ui(self):

        main_layout = QHBoxLayout()

        main_layout.setContentsMargins(
            40,
            40,
            40,
            40
        )

        main_layout.setSpacing(0)

        # ==========================
        # LEFT PANEL
        # ==========================

        left_panel = QFrame()

        left_panel.setObjectName(
            "leftPanel"
        )

        left_layout = QVBoxLayout()

        left_layout.setContentsMargins(
            60,
            60,
            60,
            60
        )

        # LOGO
        logo = QLabel(
            "◉ ErgoMind AI"
        )

        logo.setObjectName(
            "logo"
        )

        left_layout.addWidget(
            logo
        )

        left_layout.addStretch()

        # TITLE
        left_title = QLabel()

        left_title.setObjectName(
            "leftTitle"
        )

        left_title.setText(
            "Smart insights.<br>"
            "<span style='color:#2563EB;'>"
            "Better you."
            "</span><br>"
            "Every day."
        )

        left_title.setTextFormat(
            Qt.TextFormat.RichText
        )

        left_layout.addWidget(
            left_title
        )

        # SUBTITLE
        subtitle = QLabel(
            "Your AI-powered productivity\n"
            "companion for a focused,\n"
            "balanced and smarter life."
        )

        subtitle.setObjectName(
            "leftSubtitle"
        )

        left_layout.addWidget(
            subtitle
        )

        left_layout.addStretch()

        # FOOTER
        footer = QLabel(
            "🛡 Your data is safe with us."
        )

        footer.setObjectName(
            "footer"
        )

        left_layout.addWidget(
            footer
        )

        left_panel.setLayout(
            left_layout
        )

        # ==========================
        # RIGHT PANEL
        # ==========================

        right_panel = QFrame()

        right_panel.setObjectName(
            "rightPanel"
        )

        right_layout = QVBoxLayout()

        right_layout.setContentsMargins(
            120,
            90,
            120,
            90
        )

        right_layout.setSpacing(25)

        # TITLE
        title = QLabel(
            "Verify your email"
        )

        title.setObjectName(
            "mainTitle"
        )

        right_layout.addWidget(
            title
        )

        # SUBTITLE
        sub = QLabel(
            f"We've sent a 6-digit code to\n"
            f"{self.user_email}"
        )

        sub.setObjectName(
            "subTitle"
        )

        right_layout.addWidget(
            sub
        )

        right_layout.addSpacing(25)

        # ==========================
        # OTP BOXES
        # ==========================

        otp_layout = QHBoxLayout()

        otp_layout.setSpacing(15)

        self.otp_boxes = []

        for _ in range(6):

            otp_box = QLineEdit()

            otp_box.setMaxLength(1)

            otp_box.setAlignment(
                Qt.AlignmentFlag.AlignCenter
            )

            otp_box.setFixedSize(
                65,
                65
            )

            otp_box.setStyleSheet(
                """
                font-size:24px;
                font-weight:bold;
                border-radius:14px;
                """
            )

            self.otp_boxes.append(
                otp_box
            )

            otp_layout.addWidget(
                otp_box
            )

        right_layout.addLayout(
            otp_layout
        )

        right_layout.addSpacing(20)

        # RESEND TEXT
        resend_label = QLabel(
            "Didn't receive the code?"
        )

        resend_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        resend_label.setStyleSheet(
            """
            color:#64748B;
            background:transparent;
            font-size:14px;
            """
        )

        right_layout.addWidget(
            resend_label
        )

        # RESEND BUTTON
        resend_button.clicked.connect(self.resend_otp)

        resend_button = QPushButton(
            "Resend OTP"
        )

        resend_button.setObjectName(
            "linkButton"
        )

        resend_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        resend_button.setFixedWidth(
            150
        )

        right_layout.addWidget(
            resend_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        right_layout.addSpacing(25)

        # VERIFY BUTTON
        verify_button = QPushButton(
            "Verify OTP"
        )

        verify_button.setObjectName(
            "primaryButton"
        )

        verify_button.setMinimumHeight(
            58
        )

        verify_button.clicked.connect(
            self.verify_otp
        )

        right_layout.addWidget(
            verify_button
        )

        # BACK BUTTON
        back_button = QPushButton(
            "← Back"
        )

        back_button.setObjectName(
            "linkButton"
        )

        back_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        right_layout.addWidget(
            back_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        right_layout.addStretch()

        right_panel.setLayout(
            right_layout
        )

        # PANEL SIZE
        left_panel.setMinimumWidth(
            620
        )

        right_panel.setMinimumWidth(
            760
        )

        # ADD PANELS
        main_layout.addWidget(
            left_panel,
            5
        )

        main_layout.addWidget(
            right_panel,
            6
        )

        self.setLayout(
            main_layout
        )

    # ==========================
    # VERIFY OTP
    # ==========================

    def verify_otp(self):

        entered_otp = ""

        for box in self.otp_boxes:

            entered_otp += box.text()

        verified = (
            self.otp_manager.verify_otp(
                entered_otp
            )
        )

        if verified:

            QMessageBox.information(

                self,

                "Success",

                "OTP Verified Successfully"
            )

            # ==========================
            # OPEN PASSWORD WINDOW
            # ==========================

            from auth.password_setup_window import (
                PasswordSetupWindow
            )

            self.password_window = (
                PasswordSetupWindow(

                    self.username,

                    self.user_email
                )
            )

            self.password_window.show()

            self.close()


        else:

            QMessageBox.warning(

                self,

                "Error",

                "Invalid OTP"
            )