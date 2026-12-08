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

from auth.auth_manager import (
    AuthManager
)

from auth.signup_window import (
    SignupWindow
)

from auth.forgot_password_window import (
    ForgotPasswordWindow
)

from auth.session_manager import (
    SessionManager
)

from auth.auth_theme import (
    MAIN_STYLE
)


class LoginWindow(QWidget):

    def __init__(self, shared_state):

        super().__init__()
        self.shared_state = shared_state

        self.setWindowTitle(
            "ErgoMind AI"
        )

        self.resize(1450, 850)

        self.setStyleSheet(
            MAIN_STYLE
        )

        self.auth_manager = (
            AuthManager()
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
            "Welcome back"
        )

        title.setObjectName(
            "mainTitle"
        )

        right_layout.addWidget(
            title
        )

        # SUBTITLE
        sub = QLabel(
            "Login to continue to your account."
        )

        sub.setObjectName(
            "subTitle"
        )

        right_layout.addWidget(
            sub
        )

        right_layout.addSpacing(25)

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

        right_layout.addWidget(
            self.email_input
        )

        # ==========================
        # PASSWORD INPUT
        # ==========================

        self.password_input = QLineEdit()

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

        # ==========================
        # FORGOT PASSWORD
        # ==========================

        forgot_button = QPushButton(
            "Forgot password?"
        )

        forgot_button.clicked.connect(
            self.open_forgot_password
        )

        forgot_button.setObjectName(
            "linkButton"
        )

        forgot_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        right_layout.addWidget(
            forgot_button,
            alignment=Qt.AlignmentFlag.AlignLeft
        )

        # ==========================
        # LOGIN BUTTON
        # ==========================

        login_button = QPushButton(
            "Login"
        )

        login_button.setObjectName(
            "primaryButton"
        )

        login_button.setMinimumHeight(
            58
        )

        login_button.clicked.connect(
            self.login_user
        )

        right_layout.addWidget(
            login_button
        )

        right_layout.addStretch()

        # ==========================
        # SIGNUP LABEL
        # ==========================

        signup_button = QPushButton(
            "Don't have an account? Sign up"
        )

        signup_button.setObjectName(
            "linkButton"
        )

        signup_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        signup_button.clicked.connect(
            self.open_signup
        )

        right_layout.addWidget(
            signup_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        right_panel.setLayout(
            right_layout
        )

        # ==========================
        # PANEL SIZE
        # ==========================

        left_panel.setMinimumWidth(
            620
        )

        right_panel.setMinimumWidth(
            760
        )

        # ==========================
        # ADD PANELS
        # ==========================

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
    # LOGIN USER
    # ==========================

    def login_user(self):

        print("LOGIN BUTTON CLICKED")

        email = self.email_input.text()

        password = self.password_input.text()


        user_data = self.auth_manager.login_user(

            email,
            password
        )

        if user_data:

            self.shared_state.user_id = (
                user_data["id"]
            )

            self.shared_state.username = (
                user_data["username"]
            )

            self.shared_state.email = (
                user_data["email"]
            )

            print("LOGIN SUCCESS")

            print(user_data)

            SessionManager.start_session(
                user_data
            )
            
            try:

                print("IMPORTING DASHBOARD")

                from app.main_window import MainWindow

                print("CREATING DASHBOARD")

                self.main_window = MainWindow(
                    self.shared_state
                )

                print("SHOWING DASHBOARD")

                self.main_window.show()

                print("CLOSING LOGIN")

                self.close()

            except Exception as e:

                print("ERROR FOUND")

                print(type(e).__name__)

                print(e)

        else:

            print("LOGIN FAILED")

            QMessageBox.warning(

                self,

                "Error",

                "Invalid email or password"
            )

    # ==========================
    # OPEN SIGNUP
    # ==========================

    def open_signup(self):

        self.signup_window = (
            SignupWindow()
        )

        self.signup_window.show()

        self.hide()

    # ==========================
    # OPEN FORGOT PASSWORD
    # ==========================

    def open_forgot_password(self):

        self.forgot_window = (
            ForgotPasswordWindow(self.shared_state)
        )

        self.forgot_window.show()

        self.hide()