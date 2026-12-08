from PyQt6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QFrame
)

from app.widgets.sidebar import Sidebar
from app.widgets.topbar import Topbar


class AppShell(QWidget):

    def __init__(self, page_widget):

        super().__init__()

        self.page_widget = page_widget

        self.setup_ui()

    def setup_ui(self):

        # =====================================
        # MAIN LAYOUT
        # =====================================

        self.main_layout = QHBoxLayout()

        self.main_layout.setContentsMargins(
            20,
            20,
            20,
            20
        )

        self.main_layout.setSpacing(20)

        self.setLayout(self.main_layout)

        # =====================================
        # SIDEBAR
        # =====================================

        self.sidebar = Sidebar()

        # =====================================
        # CONTENT AREA
        # =====================================

        content = QFrame()

        content.setObjectName("ContentArea")

        content.setStyleSheet(
            """
            QFrame#ContentArea{
                background:white;
                border-radius:24px;
            }
            """
        )

        content_layout = QVBoxLayout()

        content_layout.setContentsMargins(
            24,
            24,
            24,
            24
        )

        content_layout.setSpacing(18)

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

        self.page_widget.setStyleSheet(
            """
            QStackedWidget{
                background:transparent;
                border-radius:20px;
            }

            QWidget{
                background:transparent;
                border:none;
            }
            """
        )

        content_layout.addWidget(
            self.page_widget
        )

        content.setLayout(
            content_layout
        )

        # =====================================
        # ADD TO MAIN LAYOUT
        # =====================================

        self.main_layout.addWidget(
            self.sidebar
        )

        self.main_layout.addWidget(
            content
        )