from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt


class SettingCard(QFrame):

    def __init__(
        self,
        icon,
        title,
        desc,
        right_widget
    ):
        super().__init__()

        self.setObjectName("settingCard")
        self.setMinimumHeight(120)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(28, 20, 28, 20)

        left = QHBoxLayout()

        icon_label = QLabel(icon)
        icon_label.setStyleSheet("""
            font-size:30px;
        """)
        icon_label.setFixedWidth(50)

        text_layout = QVBoxLayout()

        title_label = QLabel(title)
        title_label.setObjectName("title")

        desc_label = QLabel(desc)
        desc_label.setObjectName("desc")

        text_layout.addWidget(title_label)
        text_layout.addWidget(desc_label)

        left.addWidget(icon_label)
        left.addLayout(text_layout)

        layout.addLayout(left)
        layout.addStretch()
        layout.addWidget(right_widget)