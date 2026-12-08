from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QFrame
)

from app.widgets.sidebar import Sidebar
from app.widgets.topbar import Topbar


class SharedLayout(QWidget):

    def __init__(self, page_widget):

        super().__init__()

        self.page_widget = page_widget

        self.setup_ui()

    def setup_ui(self):

        main_layout = QHBoxLayout()

        main_layout.setContentsMargins(
            20,
            20,
            20,
            20
        )

        main_layout.setSpacing(20)

        # =====================================
        # SIDEBAR
        # =====================================

        self.sidebar = Sidebar()

        # =====================================
        # MAIN CONTENT AREA
        # =====================================

        content = QFrame()

        content.setStyleSheet(
            """
            background:white;
            border-radius:20px;
            """
        )

        content_layout = QVBoxLayout()

        content_layout.setContentsMargins(
            24,
            24,
            24,
            24
        )

        content_layout.setSpacing(0)

        # =====================================
        # SHARED TOPBAR
        # =====================================

        self.topbar = Topbar()

        content_layout.addWidget(
            self.topbar
        )

        # =====================================
        # PAGE CONTENT
        # =====================================

        content_layout.addWidget(
            self.page_widget
        )

        content.setLayout(
            content_layout
        )

        # =====================================
        # ADD TO MAIN LAYOUT
        # =====================================

        main_layout.addWidget(
            self.sidebar
        )

        main_layout.addWidget(
            content
        )

        self.setLayout(
            main_layout
        )