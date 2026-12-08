from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout
)
from copy import deepcopy

from PyQt6.QtWidgets import *

from PyQt6.QtCore import (
    Qt
)

from app.settings_styles import (
    SETTINGS_PAGE_STYLE
)

from app.analytics_storage import (
    AnalyticsStorage
)

from PyQt6.QtWidgets import QComboBox

from app.productivity_storage import (
    ProductivityStorage
)

from app.app_detector import (
    InstalledAppDetector
)

class SettingsPage(QWidget):

    def __init__(self, shared_state):

        super().__init__()

        self.state = shared_state

        self.setup_ui()

    def setup_ui(self):

        self.setStyleSheet(
            SETTINGS_PAGE_STYLE
        )

        main_layout = QVBoxLayout(self)

        main_layout.setContentsMargins(
            28,
            20,
            28,
            20
        )

        main_layout.setSpacing(18)

        # =====================================
        # PAGE TITLE
        # =====================================

        title = QLabel("Settings")

        title.setStyleSheet(
            """
            font-size:34px;
            font-weight:700;
            color:#0F172A;
            """
        )

        subtitle = QLabel(
            "Manage your productivity preferences."
        )

        subtitle.setStyleSheet(
            """
            color:#64748B;
            font-size:15px;
            """
        )

        main_layout.addWidget(title)

        main_layout.addWidget(subtitle)

        # =====================================
        # SCROLL AREA
        # =====================================

        scroll = QScrollArea()

        scroll.setWidgetResizable(True)

        scroll.setFrameShape(
            QFrame.Shape.NoFrame
        )

        container = QWidget()

        content = QVBoxLayout(container)

        content.setSpacing(18)

        # =====================================
        # PRODUCTIVITY MANAGER CARD
        # =====================================

        productivity_card = QFrame()

        productivity_card.setObjectName(
            "settingCard"
        )

        productivity_layout = QVBoxLayout(
            productivity_card
        )

        productivity_layout.setContentsMargins(
            24,
            24,
            24,
            24
        )

        productivity_layout.setSpacing(18)

        # HEADER

        header_layout = QHBoxLayout()

        icon = QLabel("🧠")

        icon.setStyleSheet(
            """
            font-size:28px;
            """
        )

        text_layout = QVBoxLayout()

        title = QLabel(
            "Productivity App Manager"
        )

        title.setObjectName("title")

        desc = QLabel(
            "Manage productive and distracting applications."
        )

        desc.setObjectName("desc")

        text_layout.addWidget(title)

        text_layout.addWidget(desc)

        header_layout.addWidget(icon)

        header_layout.addLayout(text_layout)

        header_layout.addStretch()

        productivity_layout.addLayout(
            header_layout
        )

        # =====================================
        # DROPDOWN BUTTON
        # =====================================

        self.dropdown_btn = QPushButton(
            "▶ Open Productivity Manager"
        )

        self.dropdown_btn.setFixedHeight(50)

        self.dropdown_btn.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.dropdown_btn.setStyleSheet(
            """
            QPushButton{
                background:#EFF6FF;
                border:none;
                border-radius:14px;
                text-align:left;
                padding-left:18px;
                font-size:15px;
                font-weight:600;
                color:#2563EB;
            }

            QPushButton:hover{
                background:#DBEAFE;
            }
            """
        )

        productivity_layout.addWidget(
            self.dropdown_btn
        )

        self.dropdown_btn.clicked.connect(
            self.toggle_dropdown
        )

        # =====================================
        # DROPDOWN CONTENT
        # =====================================

        self.dropdown_content = QWidget()

        self.dropdown_content.setStyleSheet(
            """
            QWidget{
                background:#F8FAFC;
                border-radius:18px;
            }
            """
        )

        self.dropdown_content.setVisible(False)

        dropdown_layout = QVBoxLayout(
            self.dropdown_content
        )

        dropdown_layout.setSpacing(18)

        productive_header = QHBoxLayout()

        productive_title = QLabel(
            "✅ Productive Apps"
        )

        productive_title.setStyleSheet(
            """
            font-size:16px;
            font-weight:700;
            color:#0F172A;
            """
        )

        self.modify_productive_btn = QPushButton(
            "Modify"
        )

        self.modify_productive_btn.setFixedWidth(100)

        self.modify_productive_btn.setStyleSheet(
            """
            QPushButton{
                background:#DBEAFE;
                border:none;
                border-radius:10px;
                padding:8px;
                color:#2563EB;
                font-weight:600;
            }

            QPushButton:hover{
                background:#BFDBFE;
            }
            """
        )

        productive_header.addWidget(
            productive_title
        )

        productive_header.addStretch()

        productive_header.addWidget(
            self.modify_productive_btn
        )

        dropdown_layout.addLayout(
            productive_header
        )

        self.productive_list = QListWidget()

        self.productive_list.setStyleSheet(
            """
            QListWidget{
                background:white;
                border:1px solid #E2E8F0;
                border-radius:16px;
                padding:10px;
                font-size:14px;
            }

            QListWidget::item{
                height:34px;
                padding-left:10px;
            }

            QListWidget::item:selected{
                background:#DBEAFE;
                border-radius:8px;
            }
            """
        )

        self.productive_list.setMinimumHeight(140)

        dropdown_layout.addWidget(
            self.productive_list
        )

        distracting_header = QHBoxLayout()

        distracting_title = QLabel(
            "❌ Distracting Apps"
        )

        distracting_title.setStyleSheet(
            """
            font-size:16px;
            font-weight:700;
            color:#0F172A;
            """
        )

        self.modify_distracting_btn = QPushButton(
            "Modify"
        )

        self.modify_distracting_btn.setFixedWidth(100)

        self.modify_distracting_btn.setStyleSheet(
            """
            QPushButton{
                background:#FEE2E2;
                border:none;
                border-radius:10px;
                padding:8px;
                color:#DC2626;
                font-weight:600;
            }

            QPushButton:hover{
                background:#FECACA;
            }
            """
        )

        distracting_header.addWidget(
            distracting_title
        )

        distracting_header.addStretch()

        distracting_header.addWidget(
            self.modify_distracting_btn
        )

        dropdown_layout.addLayout(
            distracting_header
        )

        self.distracting_list = QListWidget()

        self.distracting_list.setStyleSheet(
        """
        QListWidget{
            background:white;
            border:1px solid #E2E8F0;
            border-radius:16px;
            padding:10px;
            font-size:14px;
        }

        QListWidget::item{
            height:34px;
            padding-left:10px;
        }

        QListWidget::item:selected{
            background:#FEE2E2;
            border-radius:8px;
        }
        """
    )

        self.distracting_list.setMinimumHeight(140)

        dropdown_layout.addWidget(
            self.distracting_list
        )

       

        buttons_layout = QHBoxLayout()

        add_productive_btn = QPushButton(
            "+ Add Productive App"
        )

        add_distracting_btn = QPushButton(
            "+ Add Distracting App"
        )

        save_btn = QPushButton(
            "Save Changes"
        )

        save_btn.setEnabled(False)

        restore_btn = QPushButton(
            "Restore Default"
        )

        save_btn.setStyleSheet(
            """
            QPushButton{
                background:#2563EB;
                color:white;
                border:none;
                border-radius:14px;
                padding:12px 18px;
                font-weight:600;
            }

            QPushButton:hover{
                background:#1D4ED8;
            }
            """
        )

        buttons_layout.addWidget(
            add_productive_btn
        )

        buttons_layout.addWidget(
            add_distracting_btn
        )

        buttons_layout.addStretch()

        buttons_layout.addWidget(
            restore_btn
        )

        buttons_layout.addWidget(
            save_btn
        )

        restore_btn.clicked.connect(
            self.restore_defaults
        )

        add_productive_btn.clicked.connect(
            lambda: self.open_custom_app_dialog(
                "productive"
            )
        )

        add_distracting_btn.clicked.connect(
            lambda: self.open_custom_app_dialog(
                "distracting"
            )
        )

        self.modify_productive_btn.clicked.connect(
            lambda: self.open_app_selector(
                "productive"
            )
        )

        self.modify_distracting_btn.clicked.connect(
            lambda: self.open_app_selector(
                "distracting"
            )
        )

        dropdown_layout.addLayout(
            buttons_layout
        )

        productivity_layout.addWidget(
            self.dropdown_content
        )

        self.refresh_lists()

        content.addWidget(
            productivity_card
        )

        # =====================================
        # ALERT MODE CARD
        # =====================================

        alert_card = QFrame()

        alert_card.setObjectName("settingCard")

        alert_layout = QVBoxLayout(alert_card)

        alert_layout.setContentsMargins(
            24,
            24,
            24,
            24
        )

        alert_layout.setSpacing(20)

        # TITLE

        alert_title = QLabel("Alert Mode Settings")

        alert_title.setObjectName("title")

        alert_desc = QLabel(
            "Control when ErgoMind AI should trigger alerts."
        )

        alert_desc.setObjectName("desc")

        alert_layout.addWidget(alert_title)

        alert_layout.addWidget(alert_desc)

        # =====================================
        # SCREEN DISTANCE ALERT
        # =====================================

        distance_row = QHBoxLayout()

        distance_label = QLabel(
            "Too Close To Screen"
        )

        self.distance_combo = QComboBox()

        self.distance_combo.addItems([
            "5 sec",
            "10 sec",
            "15 sec",
            "30 sec"
        ])

        self.distance_combo.currentTextChanged.connect(
            self.update_distance_alert
        )

        distance_row.addWidget(distance_label)

        distance_row.addStretch()

        distance_row.addWidget(self.distance_combo)

        self.distance_combo.setCurrentText(
            f"{self.state.close_screen_alert_time} sec"
        )

        alert_layout.addLayout(distance_row)

        # =====================================
        # FATIGUE ALERT
        # =====================================

        fatigue_row = QHBoxLayout()

        fatigue_label = QLabel(
            "Fatigue Alert"
        )

        self.fatigue_combo = QComboBox()

        self.fatigue_combo.addItems([
            "1 min",
            "2 min",
            "5 min"
        ])

        self.fatigue_combo.currentTextChanged.connect(
            self.update_fatigue_alert
        )

        fatigue_row.addWidget(fatigue_label)

        fatigue_row.addStretch()

        fatigue_row.addWidget(self.fatigue_combo)

        alert_layout.addLayout(fatigue_row)

        fatigue_map = {
            60: "1 min",
            120: "2 min",
            300: "5 min"
        }

        self.fatigue_combo.setCurrentText(

            fatigue_map.get(

                self.state.fatigue_alert_time,

                "1 min"
            )
        )

        # =====================================
        # POSTURE ALERT
        # =====================================

        posture_row = QHBoxLayout()

        posture_label = QLabel(
            "Bad Posture Alert"
        )

        self.posture_combo = QComboBox()

        self.posture_combo.addItems([
            "10 sec",
            "20 sec",
            "30 sec",
            "1 min"
        ])

        self.posture_combo.currentTextChanged.connect(
            self.update_posture_alert
        )

        posture_row.addWidget(posture_label)

        posture_row.addStretch()

        posture_row.addWidget(self.posture_combo)

        alert_layout.addLayout(posture_row)

        posture_map = {
            10: "10 sec",
            20: "20 sec",
            30: "30 sec",
            60: "1 min"
        }

        self.posture_combo.setCurrentText(

            posture_map.get(

                self.state.posture_alert_time,

                "20 sec"
            )
        )

        # =====================================
        # MOBILE ALERT
        # =====================================

        mobile_row = QHBoxLayout()

        mobile_label = QLabel(
            "Mobile Usage Alert"
        )

        self.mobile_combo = QComboBox()

        self.mobile_combo.addItems([
            "10 sec",
            "15 sec",
            "20 sec",
            "30 sec"
        ])

        self.mobile_combo.currentTextChanged.connect(
            self.update_mobile_alert
        )

        mobile_row.addWidget(mobile_label)

        mobile_row.addStretch()

        mobile_row.addWidget(self.mobile_combo)

        alert_layout.addLayout(mobile_row)

        mobile_map = {
            10: "10 sec",
            15: "15 sec",
            20: "20 sec",
            30: "30 sec"
        }

        self.mobile_combo.setCurrentText(

            mobile_map.get(

                self.state.mobile_alert_time,

                "15 sec"
            )
        )

        # =====================================
        # BREAK REMINDER
        # =====================================

        break_row = QHBoxLayout()

        break_label = QLabel(
            "Break Reminder"
        )

        self.break_combo = QComboBox()

        self.break_combo.addItems([
            "15 min",
            "30 min",
            "45 min",
            "1 hour"
        ])

        self.break_combo.currentTextChanged.connect(
            self.update_break_alert
        )

        break_row.addWidget(break_label)

        break_row.addStretch()

        break_row.addWidget(self.break_combo)

        alert_layout.addLayout(break_row)

        content.addWidget(alert_card)

        break_map = {
            900: "15 min",
            1800: "30 min",
            2700: "45 min",
            3600: "1 hour"
        }

        self.break_combo.setCurrentText(

            break_map.get(

                self.state.break_reminder_time,

                "30 min"
            )
        )

        # =====================================
        # ALERT TYPE CARD
        # =====================================

        type_card = QFrame()

        type_card.setObjectName("settingCard")

        type_layout = QVBoxLayout(type_card)

        type_layout.setContentsMargins(
            24,
            24,
            24,
            24
        )

        type_layout.setSpacing(18)

        type_title = QLabel("Alert Type")

        type_title.setObjectName("title")

        type_desc = QLabel(
            "Choose how alerts should appear."
        )

        type_desc.setObjectName("desc")

        type_layout.addWidget(type_title)

        type_layout.addWidget(type_desc)

        self.alert_type_combo = QComboBox()

        self.alert_type_combo.addItems([
            "Popup",
            "Sound",
            "Voice",
            "Popup + Sound"
        ])

        self.alert_type_combo.currentTextChanged.connect(
            self.update_alert_type
        )

        type_layout.addWidget(self.alert_type_combo)

        content.addWidget(type_card)

        self.alert_type_combo.setCurrentText(
            self.state.alert_type
        )

        placeholder = QFrame()

        placeholder.setObjectName(
            "settingCard"
        )

        placeholder.setMinimumHeight(120)

        placeholder_layout = QVBoxLayout(
            placeholder
        )

        placeholder_text = QLabel(
            "More settings coming soon..."
        )

        placeholder_text.setStyleSheet(
            """
            font-size:18px;
            font-weight:600;
            color:#64748B;
            """
        )

        placeholder_layout.addWidget(
            placeholder_text
        )

        content.addWidget(
            placeholder
        )

        content.addStretch()

        scroll.setWidget(container)

        main_layout.addWidget(scroll)

    def toggle_dropdown(self):

        visible = (
            self.dropdown_content.isVisible()
        )

        self.dropdown_content.setVisible(
            not visible
        )

        if visible:

            self.dropdown_btn.setText(
                "▶ Open Productivity Manager"
            )

        else:

            self.dropdown_btn.setText(
                "▼ Close Productivity Manager"
            )

    def open_app_selector(self, mode):

        dialog = QDialog(self)

        dialog.setWindowTitle(
            "Select Applications"
        )

        dialog.resize(500, 600)

        layout = QVBoxLayout(dialog)

        search_bar = QLineEdit()

        search_bar.setPlaceholderText(
            "Search applications..."
        )

        layout.addWidget(search_bar)

        app_list = QListWidget()

        apps = InstalledAppDetector.get_installed_apps()

        data = ProductivityStorage.load_data()

        productive = data["productive"]

        distracting = data["distracting"]

        for app in apps:

            item = QListWidgetItem(app)

            item.setFlags(
                item.flags() |
                Qt.ItemFlag.ItemIsUserCheckable
            )

            item.setCheckState(
                Qt.CheckState.Unchecked
            )

            if mode == "productive":

                if app.lower() in productive:

                    item.setCheckState(
                        Qt.CheckState.Checked
                    )

            else:

                if app.lower() in distracting:

                    item.setCheckState(
                        Qt.CheckState.Checked
                    )

            app_list.addItem(item)

        layout.addWidget(app_list)

        def filter_apps(text):

            for i in range(app_list.count()):

                item = app_list.item(i)

                item.setHidden(
                    text.lower() not in
                    item.text().lower()
                )

        search_bar.textChanged.connect(
            filter_apps
        )

        save_btn = QPushButton(
            "Save Selection"
        )

        layout.addWidget(save_btn)

        def save_selection():

            selected = []

            for i in range(app_list.count()):

                item = app_list.item(i)

                if (
                    item.checkState() ==
                    Qt.CheckState.Checked
                ):

                    selected.append(
                        item.text().lower()
                    )

            if mode == "productive":

                data["productive"] = selected

                data["distracting"] = [

                    app for app in
                    data["distracting"]

                    if app not in selected
                ]

            else:

                data["distracting"] = selected

                data["productive"] = [

                    app for app in
                    data["productive"]

                    if app not in selected
                ]

            ProductivityStorage.save_data(
                data
            )

            self.refresh_lists()

            dialog.accept()

        save_btn.clicked.connect(
            save_selection
        )

        dialog.exec()

    def refresh_lists(self):

        self.productive_list.clear()

        self.distracting_list.clear()

        data = ProductivityStorage.load_data()

        for app in data["productive"]:

            self.productive_list.addItem(
                f"✅ {app}"
            )

        for app in data["distracting"]:

            self.distracting_list.addItem(
                f"❌ {app}"
            )

    def restore_defaults(self):
        ProductivityStorage.save_data(
            deepcopy(ProductivityStorage.DEFAULT_DATA)
        )
        self.refresh_lists()

    def open_custom_app_dialog(self, mode):

        text, ok = QInputDialog.getText(

            self,

            "Add Custom App",

            "Enter application name:"
        )

        if ok and text:

            data = ProductivityStorage.load_data()

            app_name = text.strip().lower()

            if not app_name:
                return

            if mode == "productive":

                if app_name not in data["productive"]:

                    data["productive"].append(
                        app_name
                    )

                if app_name in data["distracting"]:

                    data["distracting"].remove(
                        app_name
                    )

            else:

                if app_name not in data["distracting"]:

                    data["distracting"].append(
                        app_name
                    )

                if app_name in data["productive"]:

                    data["productive"].remove(
                        app_name
                    )

            ProductivityStorage.save_data(
                data
            )

            self.refresh_lists()

    def update_distance_alert(self, text):

        mapping = {
            "5 sec": 5,
            "10 sec": 10,
            "15 sec": 15,
            "30 sec": 30
        }

        self.state.close_screen_alert_time = (
            mapping[text]
        )

        self.save_alert_settings()

    def update_fatigue_alert(self, text):

        mapping = {
            "1 min": 60,
            "2 min": 120,
            "5 min": 300
        }

        self.state.fatigue_alert_time = (
            mapping[text]
        )

        self.save_alert_settings()

    def update_posture_alert(self, text):

        mapping = {
            "10 sec": 10,
            "20 sec": 20,
            "30 sec": 30,
            "1 min": 60
        }

        self.state.posture_alert_time = (
            mapping[text]
        )

        self.save_alert_settings()

    def update_mobile_alert(self, text):

        mapping = {
            "10 sec": 10,
            "15 sec": 15,
            "20 sec": 20,
            "30 sec": 30
        }

        self.state.mobile_alert_time = (
            mapping[text]
        )

        self.save_alert_settings()

    def update_break_alert(self, text):

        mapping = {
            "15 min": 900,
            "30 min": 1800,
            "45 min": 2700,
            "1 hour": 3600
        }

        self.state.break_reminder_time = (
            mapping[text]
        )

        self.save_alert_settings()

    def update_alert_type(self, text):

        self.state.alert_type = text

        self.save_alert_settings()

    def save_alert_settings(self):

        data = AnalyticsStorage.load_data()

        data["alert_settings"] = {

            "close_screen_alert_time":
            self.state.close_screen_alert_time,

            "fatigue_alert_time":
            self.state.fatigue_alert_time,

            "posture_alert_time":
            self.state.posture_alert_time,

            "mobile_alert_time":
            self.state.mobile_alert_time,

            "break_reminder_time":
            self.state.break_reminder_time,

            "alert_type":
            self.state.alert_type
        }

        AnalyticsStorage.save_data(data)