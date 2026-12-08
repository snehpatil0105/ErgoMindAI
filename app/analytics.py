# app/analytics.py

from PyQt6.QtCore import Qt

from PyQt6.QtCore import QTimer

from PyQt6.QtGui import QColor

import pyqtgraph as pg

from core.shared_state import SharedState

from PyQt6.QtWidgets import (
    QWidget,
    QFrame,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QScrollArea
)

from app.analytics_styles import *

from app.analytics_graphs import (
    productivity_graph,
    screen_time_graph,
)


class AnalyticsPage(QWidget):

    def __init__(self, shared_state=None):

        super().__init__()

        self.state = shared_state or SharedState()

        if not hasattr(
            self.state,
            "productivity_history"
        ):

            self.state.productivity_history = []

        if not hasattr(
            self.state,
            "weekly_usage"
        ):

            self.state.weekly_usage = [
                0,0,0,0,0,0,0
            ]

        self.setStyleSheet(MAIN_QSS)

        self.setAutoFillBackground(True)

        self.build_ui()

        self.start_live_updates()

    def create_card(
        self,
        title,
        value,
        value_object
    ):

        card = QFrame()

        card.setObjectName("AnalyticsCard")

        card.setFixedHeight(160)

        layout = QVBoxLayout(card)

        layout.setContentsMargins(
            24,
            0,
            24,
            20
        )

        title_label = QLabel(title)

        title_label.setObjectName("CardTitle")

        value_label = QLabel(value)

        card.value_label = value_label

        value_label.setObjectName(value_object)

        layout.addWidget(
            title_label,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        layout.addStretch()

        layout.addWidget(
            value_label,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        card.setMinimumWidth(220)

        return card

    def create_graph_card(
        self,
        title,
        graph_widget
    ):

        card = QFrame()

        card.setObjectName("AnalyticsCard")

        card.setMinimumHeight(280)

        card.setMaximumHeight(320)

        layout = QVBoxLayout(card)

        layout.setContentsMargins(
            22,
            20,
            22,
            20
        )

        title_label = QLabel(title)

        title_label.setObjectName("GraphTitle")

        layout.addWidget(title_label)

        layout.addSpacing(12)

        layout.addWidget(graph_widget)

        return card

    def build_ui(self):

        main_layout = QVBoxLayout(self)

        main_layout.setContentsMargins(0, 0, 0, 0)

        scroll = QScrollArea()

        scroll.setFrameShape(QFrame.Shape.NoFrame)

        scroll.setWidgetResizable(True)

        scroll.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        scroll.setStyleSheet(
            """
            QScrollArea{
                border:none;
                background:#F8FAFC;
            }

            QScrollArea > QWidget > QWidget{
                background:#F8FAFC;
            }
            """
        )

        container = QWidget()

        container.setObjectName("AnalyticsContainer")

        container.setStyleSheet(
            """
            QWidget#AnalyticsContainer{
                background:#F8FAFC;
            }
            """
        )

        root = QVBoxLayout(container)

        root.setContentsMargins(
            24,
            0,
            24,
            20
        )

        root.setSpacing(22)

        scroll.setWidget(container)

        main_layout.addWidget(scroll)

        # ===================================
        # TOP CARDS
        # ===================================

        cards_layout = QHBoxLayout()

        cards_layout.setSpacing(20)

        self.productivity_card = self.create_card(
            "Today's Productivity",
            "0%",
            "BlueValue"
        )

        self.screen_time_card = self.create_card(
            "Today's Screen Time",
            "0h 0m",
            "PurpleValue"
        )

        cards_layout.addWidget(
            self.productivity_card
        )

        cards_layout.addWidget(
            self.screen_time_card
        )

        root.addLayout(cards_layout)

        # ===================================
        # GRAPH SECTION
        # ===================================

        graph_layout = QHBoxLayout()

        graph_layout.setSpacing(20)

        (
            self.productivity_graph,
            self.productivity_curve
        ) = productivity_graph()

        productivity_graph_card = (
            self.create_graph_card(
                "Productivity Trend",
                self.productivity_graph
            )
        )

        self.distribution_graph = pg.PlotWidget()

        self.distribution_graph.setBackground(
            "#FFFFFF"
        )

        self.distribution_graph.hideAxis("left")

        self.distribution_graph.getAxis(
            "bottom"
        ).setTicks([[
            (1, "Productive"),
            (2, "Distracting"),
            (3, "Neutral")
        ]])

        self.distribution_graph.setMenuEnabled(False)

        self.distribution_graph.setMouseEnabled(
            False,
            False
        )

        self.distribution_graph.setYRange(
            0,
            100
        )

        self.productive_bar = pg.BarGraphItem(
            x=[1],
            height=[0],
            width=0.5,
            brush=QColor("#22C55E")
        )

        self.distracting_bar = pg.BarGraphItem(
            x=[2],
            height=[0],
            width=0.5,
            brush=QColor("#EF4444")
        )

        self.neutral_bar = pg.BarGraphItem(
            x=[3],
            height=[0],
            width=0.5,
            brush=QColor("#94A3B8")
        )

        self.distribution_graph.addItem(
            self.productive_bar
        )

        self.distribution_graph.addItem(
            self.distracting_bar
        )

        self.distribution_graph.addItem(
            self.neutral_bar
        )

        distribution_graph_card = (
            self.create_graph_card(
                "Usage Distribution",
                self.distribution_graph
            )
        )

        graph_layout.addWidget(
            productivity_graph_card,
            1
        )

        graph_layout.addWidget(
            distribution_graph_card,
            1
        )

        root.addLayout(graph_layout)

        # ===================================
        # WEEKLY SCREEN TIME
        # ===================================

        (
            self.screen_time_graph,
            self.screen_time_bars
        ) = screen_time_graph()

        weekly_graph = self.create_graph_card(
            "Weekly Laptop Usage",
            self.screen_time_graph
        )

        weekly_graph.setMinimumHeight(260)

        weekly_graph.setMaximumHeight(300)

        root.addWidget(weekly_graph)

        root.addStretch()

        
    def start_live_updates(self):

        self.analytics_timer = QTimer(self)

        self.analytics_timer.timeout.connect(
            self.update_live_data
        )

        self.analytics_timer.start(1000)

    def update_live_data(self):

        if not self.state:
            return

        # ==========================
        # PRODUCTIVITY CARD
        # ==========================

        productivity = getattr(
            self.state,
            "productivity_score",
            0
        )

        self.productivity_card.value_label.setText(
            f"{productivity}%"
        )

        # ==========================
        # SCREEN TIME CARD
        # ==========================

        self.screen_time_card.value_label.setText(
            self.state.screen_time
        )

        # ==========================
        # PRODUCTIVITY GRAPH
        # ==========================

        productivity_data = (
            self.state.productivity_history[-24:]
        )

        if len(productivity_data) >= 1:

            x = list(range(len(productivity_data)))

            self.productivity_curve.setData(
                x,
                productivity_data
            )

            self.productivity_graph.setXRange(
                0,
                24
            )
        total = (

            self.state.productive_minutes +

            self.state.distracting_minutes +

            self.state.neutral_minutes
        )

        if total > 0:

            productive_percent = (
                self.state.productive_minutes /
                total
            ) * 100

            distracting_percent = (
                self.state.distracting_minutes /
                total
            ) * 100

            neutral_percent = (
                self.state.neutral_minutes /
                total
            ) * 100

            self.productive_bar.setOpts(
                height=[productive_percent]
            )

            self.distracting_bar.setOpts(
                height=[distracting_percent]
            )

            self.neutral_bar.setOpts(
                height=[neutral_percent]
            )

        else:
            self.productive_bar.setOpts(height=[0])
            self.distracting_bar.setOpts(height=[0])
            self.neutral_bar.setOpts(height=[0])
        # ==========================
        # WEEKLY SCREEN TIME GRAPH
        # ==========================

        weekly_data = self.state.weekly_usage

        self.screen_time_bars.setOpts(
            height=weekly_data
        )