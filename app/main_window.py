print("App started")

from PyQt6.QtCore import (
    QTimer,
    Qt
)
from PyQt6.QtCore import QUrl

import os
from pathlib import Path

from datetime import datetime

from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QStackedWidget,
    QFrame
)

from core.shared_state import (
    SharedState
)

from app.analytics_storage import (
    AnalyticsStorage
)

from auth.session_manager import (
    SessionManager
)

from app.widgets.app_shell import AppShell

from auth.auth_theme import (
    MAIN_STYLE
)

from modules.productivity_module.productivity_manager import (
    ProductivityManager
)

import time

from app.widgets.webcam_widget import (
    WebcamWidget
)

from PyQt6.QtMultimedia import (
    QSoundEffect
)
from plyer import notification

from app.analytics import AnalyticsPage

from app.settings import SettingsPage

class MainWindow(QWidget):

    def __init__(self, shared_state):

        super().__init__()
 
        self.state = shared_state

        self.productivity_manager = (
            ProductivityManager(
                self.state
            )
        )

        self.last_analytics_save = time.time()

        saved_data = AnalyticsStorage.load_data()

        alert_settings = saved_data.get(
            "alert_settings",
            {}
        )

        self.state.close_screen_alert_time = (
            alert_settings.get(
                "close_screen_alert_time",
                5
            )
        )

        self.state.fatigue_alert_time = (
            alert_settings.get(
                "fatigue_alert_time",
                60
            )
        )

        self.state.posture_alert_time = (
            alert_settings.get(
                "posture_alert_time",
                20
            )
        )

        self.state.mobile_alert_time = (
            alert_settings.get(
                "mobile_alert_time",
                15
            )
        )

        self.state.break_reminder_time = (
            alert_settings.get(
                "break_reminder_time",
                1800
            )
        )

        self.state.alert_type = (
            alert_settings.get(
                "alert_type",
                "Popup"
            )
        )

        self.session_seconds = int(

            saved_data.get(
                "total_screen_seconds",
                0
            )
        )
        self.state.weekly_usage = (
            saved_data["weekly_usage"]
        )

        self.state.productivity_history = (
            saved_data["productivity_history"]
        )

        self.setWindowTitle(
            "ErgoMind AI Dashboard"
        )

        self.resize(1600, 900)

        self.setStyleSheet(
            MAIN_STYLE
        )

        self.setup_ui()

        self.last_posture = ""

        self.last_fatigue = ""

        self.last_productivity = ""

        self.ai_status = "Offline"

        self.last_focus = ""

        #code block added
        from PyQt6.QtCore import QTimer

        # UI TIMER
        self.ui_timer = QTimer(self)

        self.ui_timer.timeout.connect(
            self.real_update
        )

        self.ui_timer.start(1000)

        # WEBCAM TIMER
        self.webcam_timer = QTimer(self)

        self.webcam_timer.setTimerType(
            Qt.TimerType.PreciseTimer
        )

        self.webcam_timer.timeout.connect(
            self.update_webcam
        )

        self.webcam_timer.start(40)


    def setup_ui(self):
        
        # ==========================
        # DASHBOARD PAGE
        # ==========================

        self.dashboard_page = QWidget()

        self.dashboard_page.setStyleSheet(
            """
            background:#F8FAFC;
            """
        )

        dashboard_layout = QVBoxLayout()

        dashboard_layout.setContentsMargins(
            0,
            0,
            0,
            0
        )

        dashboard_layout.setSpacing(0)

        self.dashboard_page.setLayout(
            dashboard_layout
        )

        # ==========================
        # PAGE STACK
        # ==========================

        self.page_stack = QStackedWidget()

        self.page_stack.setStyleSheet(
            """
            QStackedWidget{
                background:#F8FAFC;
                border:none;
            }
            """
        )

        self.analytics_page = AnalyticsPage(
            self.state
        )

        self.settings_page = SettingsPage(
            self.state
        )

        # SAFE USER FETCH
        user = SessionManager.get_user()

        if user:

            username = user.get(
                "username",
                "User"
            )

        else:

            username = "User"

        # ==========================
        # MAIN AI PANEL
        # ==========================

        self.ai_panel = QFrame()

        self.ai_panel.setMinimumHeight(180)
        self.ai_panel.setMaximumHeight(520)

        self.ai_panel.setObjectName("AIPanel")

        self.ai_panel.setStyleSheet(
            """
            QFrame#AIPanel{

                background:transparent;

                border:none;
            }
            """
        )

        ai_layout = QVBoxLayout()
        
        # ==========================
        # WEBCAM WIDGET
        # ==========================

        self.webcam_widget = WebcamWidget(
            self.state
        )

        ai_layout.addSpacing(4)

        ai_layout.addWidget(
            self.webcam_widget
        )

        # SET LAYOUT
        self.ai_panel.setLayout(ai_layout)

        # ======================================
        # DASHBOARD CONTENT SECTION
        # ======================================

        content_wrapper = QWidget()

        content_layout = QVBoxLayout(content_wrapper)

        content_layout.setContentsMargins(
            24,
            0,
            24,
            0
        )

        content_layout.setSpacing(10)

        # ======================================
        # WELCOME SECTION
        # ======================================

        welcome_layout = QHBoxLayout()

        welcome_left = QVBoxLayout()

        welcome_title = QLabel(
            f"Welcome back, {username}"
        )

        welcome_title.setStyleSheet(
            """
            font-size:34px;
            font-weight:800;
            letter-spacing:-1px;
            color:#0F172A;
            """
        )

        welcome_subtitle = QLabel(
            "Your AI productivity dashboard is ready."
        )

        welcome_subtitle.setStyleSheet(
            """
            font-size:14px;
            color:#64748B;
            """
        )

        welcome_left.addWidget(welcome_title)

        welcome_left.addWidget(welcome_subtitle)

        welcome_layout.addLayout(
            welcome_left
        )

        # ======================================
        # TOP INFO CARDS
        # ======================================

        cards_layout = QHBoxLayout()

        cards_layout.setSpacing(16)

        cards_container = QWidget()

        cards_container.setMaximumWidth(760)

        cards_container.setLayout(cards_layout)

        def create_info_card(icon, title, value):

            card = QFrame()

            card.setFixedHeight(70)

            card.setMinimumWidth(185)

            card.setStyleSheet(
                """
                QFrame{
                    background:white;
                    border:1px solid #E2E8F0;
                    border-radius:22px;
                }
                """
            )

            layout = QHBoxLayout(card)

            layout.setContentsMargins(
                20,
                10,
                20,
                10
            )

            icon_label = QLabel(icon)

            icon_label.setFixedSize(48, 48)

            icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

            icon_label.setStyleSheet(
                """
                background:transparent;
                border:none;
                font-size:28px;
                """
            )

            text_layout = QVBoxLayout()

            title_label = QLabel(title)

            title_label.setStyleSheet(
                """
                color:#64748B;
                font-size:13px;
                """
            )

            if title == "Session Time":

                value_label = self.session_value_label

            elif title == "AI Status":

                value_label = self.ai_status_label

            else:

                value_label = QLabel(value)
            
            value_label.setStyleSheet(
                """
                color:#0F172A;
                font-size:15px;
                font-weight:700;
                """
            )

            text_layout.addWidget(title_label)

            text_layout.addWidget(value_label)

            layout.addWidget(icon_label)

            layout.addSpacing(6)

            layout.addLayout(text_layout)

            return card

        self.session_value_label = QLabel("00:00:00")

        current_date = datetime.now().strftime(
            "%d %b %Y"
        )

        session_card = create_info_card(
            "⏱",
            "Session Time",
            "00:00:00"
        )
        
        date_card = create_info_card(
            "📅",
            "Date",
            current_date
        )

        self.ai_status_label = QLabel(
            "Monitoring"
        )

        status_card = create_info_card(
            "🧠",
            "AI Status",
            "Monitoring"
        )

        cards_layout.addWidget(session_card)

        cards_layout.addWidget(date_card)

        cards_layout.addWidget(status_card)

        welcome_layout.addWidget(cards_container)

        content_layout.addLayout(welcome_layout)

        dashboard_layout.addWidget(content_wrapper)

        # SPACING
        dashboard_layout.addSpacing(0)

        # ADD PANEL TO DASHBOARD
        dashboard_layout.addWidget(
            self.ai_panel
        )

        dashboard_layout.addStretch()

        # ==========================
        # ADD PAGES TO STACK
        # ==========================

        self.page_stack.addWidget(
            self.dashboard_page
        )

        self.page_stack.addWidget(
            self.analytics_page
        )

        self.page_stack.addWidget(
            self.settings_page
        )

        self.app_shell = AppShell(
            self.page_stack
        )

        # ======================================
        # SIDEBAR CONNECTIONS
        # ======================================

        self.app_shell.sidebar.dashboard_btn.clicked.connect(
            lambda: self.page_stack.setCurrentIndex(0)
        )

        self.app_shell.sidebar.analytics_btn.clicked.connect(
            lambda: self.page_stack.setCurrentIndex(1)
        )

        self.app_shell.sidebar.settings_btn.clicked.connect(
            lambda: self.page_stack.setCurrentIndex(2)
        )

        # ======================================
        # PAGE CHANGE LISTENER
        # ======================================

        self.page_stack.currentChanged.connect(
            self.update_topbar
        )

        # ======================================
        # INITIAL HEADER
        # ======================================

        self.update_topbar(0)

        # ======================================
        # MAIN WINDOW LAYOUT
        # ======================================

        window_layout = QVBoxLayout()

        window_layout.setContentsMargins(
            0,
            0,
            0,
            0
        )

        window_layout.addWidget(
            self.app_shell
        )

        self.setLayout(window_layout)

        self.alert_sound = QSoundEffect()

        alert_path = (
            Path(__file__).resolve().parent.parent
            / "assets"
            / "alert.wav"
        )

        self.alert_sound.setSource(
            QUrl.fromLocalFile(str(alert_path))
        )
        

        self.alert_sound.setVolume(0.8)

    def real_update(self):

        self.ai_status = "Monitoring" if (
            self.state.camera_active and self.state.ai_active
            and self.state.current_frame is not None
        ) else "Offline"
        self.ai_status_label.setText(self.ai_status)
        
        # ==========================
        # SMART NOTIFICATION ENGINE
        # ==========================

        current_time = time.time()

        if self.state.alert_message != "":

            alert_message = (
                self.state.alert_message
            )

            alert_key = None

            # DETECT ALERT TYPE
            if "posture" in alert_message.lower():

                alert_key = "posture"

            elif "fatigue" in alert_message.lower():

                alert_key = "fatigue"

            elif "close" in alert_message.lower():

                alert_key = "distance"

            elif "mobile" in alert_message.lower():

                alert_key = "mobile"

            elif "break" in alert_message.lower():

                alert_key = "break"

            # 10 MIN COOLDOWN
            if alert_key:

                last_time = (

                    self.state
                    .notification_cooldowns
                    .get(alert_key, 0)
                )

                if (
                    current_time - last_time
                ) >= 600:

                    if self.state.alert_type in [

                        "Popup",

                        "Popup + Sound"
                    ]:

                        self.show_system_notification(

                            "ErgoMind AI Alert",

                            alert_message
                        )

                    if self.state.alert_type in [

                        "Sound",

                        "Popup + Sound"
                    ]:

                        self.alert_sound.stop()

                        self.alert_sound.play()

                    # SAVE NEW TIME
                    self.state.notification_cooldowns[
                        alert_key
                    ] = current_time

        current_time = time.time()

       
        self.productivity_manager.update()

        current_minute = datetime.now().minute

        if not hasattr(
            self,
            "last_graph_update"
        ):

            self.last_graph_update = -1

        if current_minute != self.last_graph_update:

            self.last_graph_update = current_minute

            self.state.productivity_history.append(
                self.state.productivity_score
            )

            if len(self.state.productivity_history) > 24:

                self.state.productivity_history.pop(0)

        # ==========================
        # REAL SCREEN TIME ENGINE
        # ==========================

        user_present = (

            self.state.current_frame is not None

            and self.state.face_count > 0

            and not self.state.focus_paused

            and not self.state.unknown_face_detected

            and self.isVisible()
        )

        if user_present:

            self.session_seconds += 1

        hours = self.session_seconds // 3600

        minutes = (self.session_seconds % 3600) // 60

        seconds = self.session_seconds % 60

        session_text = f"{hours:02}:{minutes:02}:{seconds:02}"

        posture = self.state.posture_status

        productivity = str(
            self.state.productivity_score
        ) + "%"

        focus = f"{hours}h {minutes}m"

        self.state.screen_time = (
            f"{hours}h {minutes}m"
        )

        current_category = getattr(
            self.state,
            "current_category",
            "Neutral"
        )

        self.app_shell.topbar.update_productivity_status(
            current_category
        )

        today = datetime.now().weekday()

        hours_today = round(
            self.session_seconds / 3600,
            2
        )

        self.state.weekly_usage[today] = (
            hours_today
        )

        if time.time() - self.last_analytics_save > 15:

            saved_data = AnalyticsStorage.load_data()

            saved_data["productivity_history"] = (
                self.state.productivity_history
            )

            saved_data["weekly_usage"] = (
                self.state.weekly_usage
            )

            saved_data["total_screen_seconds"] = (
                self.session_seconds
            )

            AnalyticsStorage.save_data(saved_data)

            self.last_analytics_save = time.time()

        if hasattr(self, "productivity_card"):

            self.productivity_card.value_label.setText(
                productivity
            )

        if hasattr(self, "focus_card"):

            self.focus_card.value_label.setText(
                focus
            )

        if hasattr(self, "session_value_label"):

            self.session_value_label.setText(
                session_text
            )

    def update_webcam(self):

        self.webcam_widget.update_frame()

    def show_system_notification(

        self,

        title,

        message
    ):

        notification.notify(

            title=title,

            message=message,

            app_name="ErgoMind AI",

            timeout=5
        )
    def update_topbar(self, index):

        if index == 0:

            user = SessionManager.get_user()
            username = (user or {}).get("username", "User")

            self.app_shell.topbar.update_header(
                "Dashboard",
                f"Welcome back, {username}!"
            )

            self.app_shell.sidebar.set_active(
                self.app_shell.sidebar.dashboard_btn
            )

        elif index == 1:

            self.app_shell.topbar.update_header(
                "Analytics",
                "Deep insights into productivity and wellness."
            )

            self.app_shell.sidebar.set_active(
                self.app_shell.sidebar.analytics_btn
            )

        elif index == 2:

            self.app_shell.topbar.update_header(
                "Settings",
                "Customize your ErgoMind AI experience."
            )

            self.app_shell.sidebar.set_active(
                self.app_shell.sidebar.settings_btn
            )

    def closeEvent(self, event):

        # STOP APP LOOP
        self.state.app_running = False

        # STOP TIMERS
        self.ui_timer.stop()

        self.webcam_timer.stop()

        # STOP SOUND
        self.alert_sound.stop()

        print("ErgoMind AI closed properly")

        event.accept()

if __name__ == "__main__":

    import sys

    from PyQt6.QtWidgets import QApplication

    from core.shared_state import SharedState

    app = QApplication(sys.argv)

    shared_state = SharedState()

    window = MainWindow(shared_state)

    window.show()

    sys.exit(app.exec())