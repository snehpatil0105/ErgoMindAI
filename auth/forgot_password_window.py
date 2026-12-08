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

from PyQt6.QtCore import Qt

from auth.auth_theme import (
    MAIN_STYLE
)

from auth.otp_manager import (
    OTPManager
)

from auth.email_sender import (
    EmailSender
)

from auth.auth_manager import (
    AuthManager
)


class ForgotPasswordWindow(QWidget):

    def __init__(self, shared_state):

        super().__init__()

        self.shared_state = shared_state

        self.setWindowTitle(
            "ErgoMind AI - Password Recovery"
        )

        self.resize(1450, 850)

        self.setStyleSheet(
            MAIN_STYLE
        )

        # SYSTEMS
        self.otp_manager = (
            OTPManager()
        )

        self.email_sender = (
            EmailSender()
        )

        self.auth_manager = (
            AuthManager()
        )

        # STEP TRACKER
        self.current_step = 1
        self.recovery_email = None

        self.setup_ui()

    # ==========================
    # UI SETUP
    # ==========================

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
            "Recover access.<br>"
            "<span style='color:#2563EB;'>"
            "Stay secure."
            "</span><br>"
            "Continue safely."
        )

        left_title.setTextFormat(
            Qt.TextFormat.RichText
        )

        left_layout.addWidget(
            left_title
        )

        # SUBTITLE
        subtitle = QLabel(
            "Securely recover your account\n"
            "using OTP verification and\n"
            "password reset protection."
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

        self.right_layout = QVBoxLayout()

        self.right_layout.setContentsMargins(
            120,
            90,
            120,
            90
        )

        self.right_layout.setSpacing(22)

        # TITLE
        self.title = QLabel(
            "Forgot password?"
        )

        self.title.setObjectName(
            "mainTitle"
        )

        self.right_layout.addWidget(
            self.title
        )

        # SUBTITLE
        self.subtitle = QLabel(
            "Enter your email to receive an OTP."
        )

        self.subtitle.setObjectName(
            "subTitle"
        )

        self.right_layout.addWidget(
            self.subtitle
        )

        self.right_layout.addSpacing(20)

        # ==========================
        # EMAIL INPUT
        # ==========================

        self.email_input = QLineEdit()

        self.email_input.setPlaceholderText(
            "Enter your email"
        )

        self.email_input.setMinimumHeight(
            58
        )

        self.right_layout.addWidget(
            self.email_input
        )

        # ==========================
        # OTP INPUT
        # ==========================

        self.otp_input = QLineEdit()

        self.otp_input.setPlaceholderText(
            "Enter OTP"
        )

        self.otp_input.setMinimumHeight(
            58
        )

        self.otp_input.hide()

        self.right_layout.addWidget(
            self.otp_input
        )

        # ==========================
        # NEW PASSWORD
        # ==========================

        self.password_input = QLineEdit()

        self.password_input.setPlaceholderText(
            "Enter new password"
        )

        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        self.password_input.setMinimumHeight(
            58
        )

        self.password_input.hide()

        self.right_layout.addWidget(
            self.password_input
        )

        # ==========================
        # CONFIRM PASSWORD
        # ==========================

        self.confirm_password_input = (
            QLineEdit()
        )

        self.confirm_password_input.setPlaceholderText(
            "Confirm new password"
        )

        self.confirm_password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        self.confirm_password_input.setMinimumHeight(
            58
        )

        self.confirm_password_input.hide()

        self.right_layout.addWidget(
            self.confirm_password_input
        )

        self.right_layout.addSpacing(15)

        # ==========================
        # ACTION BUTTON
        # ==========================

        self.action_button = QPushButton(
            "Send OTP"
        )

        self.action_button.setObjectName(
            "primaryButton"
        )

        self.action_button.setMinimumHeight(
            58
        )

        self.action_button.clicked.connect(
            self.handle_steps
        )

        self.right_layout.addWidget(
            self.action_button
        )

        # BACK BUTTON
        back_button = QPushButton(
            "← Back to Login"
        )

        back_button.setObjectName(
            "linkButton"
        )

        back_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.right_layout.addWidget(
            back_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        self.right_layout.addStretch()

        right_panel.setLayout(
            self.right_layout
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
    # HANDLE STEPS
    # ==========================

    def handle_steps(self):

        # ==========================
        # STEP 1
        # SEND OTP
        # ==========================

        if self.current_step == 1:

            email = (
                self.email_input.text()
            )

            if not email:

                QMessageBox.warning(

                    self,

                    "Error",

                    "Please enter your email."
                )

                return

            if not self.auth_manager.user_exists(email):

                QMessageBox.warning(
                    self,
                    "Error",
                    "No account found with this email."
                )

                return

            otp = (
                self.otp_manager.generate_otp()
            )

            success = (
                self.email_sender.send_otp(

                    email,

                    otp
                )
            )

            if success:

                self.recovery_email = email
                self.email_input.setReadOnly(True)

                self.current_step = 2

                self.title.setText(
                    "Verify OTP"
                )

                self.subtitle.setText(
                    "Enter the OTP sent to your email."
                )

                self.otp_input.show()

                self.action_button.setText(
                    "Verify OTP"
                )

            else:

                QMessageBox.warning(

                    self,

                    "Error",

                    "Failed to send OTP."
                )

        # ==========================
        # STEP 2
        # VERIFY OTP
        # ==========================

        elif self.current_step == 2:

            entered_otp = (
                self.otp_input.text()
            )

            verified = (
                self.otp_manager.verify_otp(
                    entered_otp
                )
            )

            if verified:

                self.current_step = 3

                self.title.setText(
                    "Reset Password"
                )

                self.subtitle.setText(
                    "Create your new password."
                )

                self.password_input.show()

                self.confirm_password_input.show()

                self.action_button.setText(
                    "Update Password"
                )

            else:

                QMessageBox.warning(

                    self,

                    "Error",

                    "Invalid OTP."
                )

        # ==========================
        # STEP 3
        # UPDATE PASSWORD
        # ==========================

        elif self.current_step == 3:

            password = (
                self.password_input.text()
            )

            confirm_password = (
                self.confirm_password_input.text()
            )

            if not password or not confirm_password:

                QMessageBox.warning(
                    self,
                    "Error",
                    "Please fill all fields."
                )

                return

            if password != confirm_password:

                QMessageBox.warning(

                    self,

                    "Error",

                    "Passwords do not match."
                )

                return

            updated = self.auth_manager.update_password(
                self.recovery_email,
                password
            )

            if not updated:

                QMessageBox.warning(
                    self,
                    "Error",
                    "Unable to update password."
                )

                return

            QMessageBox.information(

                self,

                "Success",

                "Password updated successfully."
            )

            from auth.login_window import (
                LoginWindow
            )

            self.login_window = (
                LoginWindow(self.shared_state)
            )

            self.login_window.show()

            self.close()