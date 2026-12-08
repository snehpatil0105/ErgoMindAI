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

from auth.auth_manager import AuthManager

from auth.otp_manager import (
    OTPManager
)

from auth.email_sender import (
    EmailSender
)

class SignupWindow(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle(
            "ErgoMind AI - Signup"
        )

        self.auth_manager = AuthManager()

        self.resize(1450, 850)

        self.setStyleSheet(
            MAIN_STYLE
        )

        # ==========================
        # OTP SYSTEM
        # ==========================

        self.otp_manager = (
            OTPManager()
        )

        self.email_sender = (
            EmailSender()
        )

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

        right_layout.setSpacing(22)

        # TITLE
        title = QLabel(
            "Create account"
        )

        title.setObjectName(
            "mainTitle"
        )

        right_layout.addWidget(
            title
        )

        # SUBTITLE
        sub = QLabel(
            "Start your AI-powered journey."
        )

        sub.setObjectName(
            "subTitle"
        )

        right_layout.addWidget(
            sub
        )

        right_layout.addSpacing(25)

        # USERNAME
        self.username_input = (
            QLineEdit()
        )

        self.username_input.setPlaceholderText(
            "Enter username"
        )

        self.username_input.setMinimumHeight(
            58
        )

        right_layout.addWidget(
            self.username_input
        )

        # EMAIL
        self.email_input = (
            QLineEdit()
        )

        self.email_input.setPlaceholderText(
            "Enter your email"
        )

        self.email_input.setMinimumHeight(
            58
        )

        right_layout.addWidget(
            self.email_input
        )

        # SEND OTP BUTTON
        send_otp_button = QPushButton(
            "Send OTP"
        )

        send_otp_button.setObjectName(
            "primaryButton"
        )

        send_otp_button.setMinimumHeight(
            58
        )

        send_otp_button.clicked.connect(
            self.send_otp
        )

        right_layout.addWidget(
            send_otp_button
        )

        right_layout.addSpacing(10)

        right_layout.addStretch()

        # LOGIN LABEL
        login_button = QPushButton(
            "Already have an account? Login"
        )

        login_button.setObjectName(
            "linkButton"
        )

        login_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        login_button.clicked.connect(
            self.open_login
        )

        right_layout.addWidget(
            login_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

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
    # SEND OTP
    # ==========================

    def send_otp(self):

        email = (
            self.email_input.text()
        )

        # ==========================
        # CHECK EXISTING USER
        # ==========================

        if self.auth_manager.user_exists(email):

            QMessageBox.warning(

                self,

                "Error",

                "User already exists."
            )

            return

        username = (
            self.username_input.text()
        )

        if not username or not email:

            QMessageBox.warning(

                self,

                "Error",

                "Please enter all fields."
            )

            return

        # GENERATE OTP
        otp = (
            self.otp_manager.generate_otp()
        )

        # SEND EMAIL
        success = (
            self.email_sender.send_otp(

                email,

                otp
            )
        )

        if success:

            QMessageBox.information(

                self,

                "Success",

                "OTP sent successfully."
            )

            # ==========================
            # OPEN OTP WINDOW
            # ==========================

            from auth.otp_verification_window import (
                OTPVerificationWindow
            )

            self.otp_window = (
                OTPVerificationWindow(

                    self.otp_manager,

                    email,

                    username
                )
            )

            self.otp_window.show()

            self.hide()

        else:

            QMessageBox.critical(

                self,

                "Error",

                "Failed to send OTP."
            )

    # ==========================
    # OPEN LOGIN
    # ==========================

    def open_login(self):

        from auth.login_window import (
            LoginWindow
        )

        self.login_window = (
            LoginWindow()
        )

        self.login_window.show()

        self.hide()