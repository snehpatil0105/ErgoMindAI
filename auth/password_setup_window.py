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

from auth.auth_manager import (
    AuthManager
)

from auth.otp_verification_window import (
    OTPVerificationWindow
)

class PasswordSetupWindow(QWidget):

    def __init__(
            
            self,

            username,

            email
    ):

        super().__init__()

        self.setWindowTitle(
            "ErgoMind AI - Password Setup"
        )

        self.auth_manager = (
            AuthManager()
        )

        self.resize(1450, 850)

        self.setStyleSheet(
            MAIN_STYLE
        )

        self.username = username

        self.email = email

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

        right_layout.setSpacing(25)

        # VERIFIED ICON
        icon = QLabel(
            "🔒"
        )

        icon.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        icon.setStyleSheet(
            """
            font-size:70px;
            background:transparent;
            """
        )

        right_layout.addWidget(
            icon
        )

        # TITLE
        title = QLabel(
            "Email verified!"
        )

        title.setObjectName(
            "mainTitle"
        )

        title.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        right_layout.addWidget(
            title
        )

        # SUBTITLE
        sub = QLabel(
            "You can now set your password\n"
            "to create your account."
        )

        sub.setObjectName(
            "subTitle"
        )

        sub.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        right_layout.addWidget(
            sub
        )

        right_layout.addSpacing(25)

        # PASSWORD INPUT
        self.password_input = (
            QLineEdit()
        )

        self.password_input.setPlaceholderText(
            "Enter your password"
        )

        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        self.password_input.setMinimumHeight(
            58
        )

        right_layout.addWidget(
            self.password_input
        )

        # CONFIRM PASSWORD
        self.confirm_password_input = (
            QLineEdit()
        )

        self.confirm_password_input.setPlaceholderText(
            "Confirm your password"
        )

        self.confirm_password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        self.confirm_password_input.setMinimumHeight(
            58
        )

        right_layout.addWidget(
            self.confirm_password_input
        )

        right_layout.addSpacing(20)

        # CONTINUE BUTTON
        continue_button = QPushButton(
            "Continue"
        )

        continue_button.setObjectName(
            "primaryButton"
        )

        continue_button.setMinimumHeight(
            58
        )

        continue_button.clicked.connect(
            self.validate_passwords
        )

        right_layout.addWidget(
            continue_button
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
    # VALIDATE PASSWORDS
    # ==========================

    def validate_passwords(self):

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

        created = (
            self.auth_manager.create_user(

                self.username,

                self.email,

                password
            )
        )

        if not created:

            QMessageBox.warning(

                self,

                "Error",

                "User already exists."
            )

            return

        QMessageBox.information(

            self,

            "Success",

            "Account created successfully."
        )

        # ==========================
        # START USER SESSION
        # ==========================

        from auth.session_manager import (
            SessionManager
        )

        created_user = self.auth_manager.login_user(

            self.email,

            password
        )

        if not created_user:

            QMessageBox.warning(
                self,
                "Error",
                "Account created. Please log in again."
            )

            return

        SessionManager.start_session(
            created_user
        )

        # ==========================
        # OPEN DASHBOARD
        # ==========================

        from core.shared_state import (
            SharedState
        )

        from app.main_window import (
            MainWindow
        )

        shared_state = SharedState()

        shared_state.user_id = created_user["id"]
        shared_state.username = created_user["username"]
        shared_state.email = created_user["email"]

        self.main_window = MainWindow(
            shared_state
        )

        self.main_window.show()

        self.close()