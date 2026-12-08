"""
ErgoMind AI — Analytics Page (standalone)
=========================================
A single-file PyQt6 + PyQtGraph implementation of the Analytics page
matching the provided reference design.
Run standalone:
    pip install PyQt6 pyqtgraph
    python analytics.py
Integrate later:
    from analytics import AnalyticsPage
    page = AnalyticsPage()
"""
from __future__ import annotations
import sys
from PyQt6.QtCore import Qt, QRectF, QSize
from PyQt6.QtGui import QColor, QPainter, QBrush, QFont, QPen, QPainterPath
from PyQt6.QtWidgets import (
    QApplication,
    QWidget, 
    QFrame, 
    QLabel, QPushButton, QLineEdit,
    QVBoxLayout, QHBoxLayout, QGridLayout, QScrollArea, QSizePolicy,
    QGraphicsDropShadowEffect,
)
import pyqtgraph as pg
# =====================================================================
# THEME TOKENS
# =====================================================================
SIDEBAR_BG          = "#0B1220"
SIDEBAR_PANEL_BG    = "#111A2E"
SIDEBAR_ACTIVE      = "#2563EB"
SIDEBAR_TEXT        = "#E2E8F0"
SIDEBAR_TEXT_MUTED  = "#94A3B8"
APP_BG              = "#F8FAFC"
CARD_BG             = "#FFFFFF"
CARD_BORDER         = "#E2E8F0"
TEXT_PRIMARY        = "#0F172A"
TEXT_SECONDARY      = "#64748B"
BLUE                = "#3B82F6"
BLUE_DARK           = "#2563EB"
PURPLE              = "#8B5CF6"
GREEN               = "#10B981"
MAIN_QSS = f"""
QWidget#AppRoot {{ background: {SIDEBAR_BG}; }}
QFrame#Sidebar {{ background: {SIDEBAR_BG}; }}
QLabel#BrandText {{
    color: {SIDEBAR_TEXT};
    font-size: 18px;
    font-weight: 700;
    letter-spacing: 0.3px;
}}
QPushButton#NavItem, QPushButton#NavItemActive {{
    color: {SIDEBAR_TEXT_MUTED};
    background: transparent;
    border: none;
    text-align: left;
    padding: 11px 14px;
    border-radius: 10px;
    font-size: 14px;
}}
QPushButton#NavItem:hover {{
    background: rgba(255,255,255,0.05);
    color: {SIDEBAR_TEXT};
}}
QPushButton#NavItemActive {{
    background: {SIDEBAR_ACTIVE};
    color: white;
    font-weight: 600;
}}
QLabel#StatusTitle {{
    color: {SIDEBAR_TEXT};
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.6px;
}}
QLabel#StatusValue {{
    color: #34D399;
    font-size: 12px;
}}
QFrame#ContentArea {{
    background: {APP_BG};
    border-top-left-radius: 22px;
    border-bottom-left-radius: 22px;
}}
QLabel#PageTitle {{
    color: {TEXT_PRIMARY};
    font-size: 28px;
    font-weight: 700;
}}
QLabel#PageSubtitle {{
    color: {TEXT_SECONDARY};
    font-size: 13px;
}}
QLineEdit#SearchBox {{
    background: white;
    border: 1px solid {CARD_BORDER};
    border-radius: 19px;
    padding: 0 16px;
    color: {TEXT_PRIMARY};
    font-size: 13px;
}}
QLabel#AiPill {{
    color: #059669;
    background: #ECFDF5;
    border: 1px solid #A7F3D0;
    border-radius: 18px;
    padding: 6px 14px;
    font-size: 13px;
    font-weight: 600;
}}
QPushButton#ExportBtn {{
    background: white;
    border: 1px solid {CARD_BORDER};
    border-radius: 10px;
    padding: 8px 16px;
    color: {TEXT_PRIMARY};
    font-size: 13px;
    font-weight: 500;
}}
QPushButton#ExportBtn:hover {{ background: #F1F5F9; }}
QFrame#Card {{
    background: {CARD_BG};
    border: 1px solid {CARD_BORDER};
    border-radius: 16px;
}}
QLabel#CardTitle {{ color: {TEXT_SECONDARY}; font-size: 14px; font-weight: 500; }}
QLabel#BigValueBlue   {{ color: {BLUE_DARK}; font-size: 44px; font-weight: 700; }}
QLabel#BigValuePurple {{ color: {PURPLE};    font-size: 44px; font-weight: 700; }}
QLabel#DeltaUp   {{ color: {GREEN}; font-size: 12px; font-weight: 600; }}
QLabel#DeltaDown {{ color: {GREEN}; font-size: 12px; font-weight: 600; }}
QLabel#DeltaText {{ color: {TEXT_SECONDARY}; font-size: 12px; }}
QLabel#SectionTitle {{
    color: {TEXT_PRIMARY}; font-size: 16px; font-weight: 700;
}}
QLabel#LegendText {{ color: {TEXT_SECONDARY}; font-size: 12px; }}
QPushButton#FilterBtn {{
    background: white;
    border: 1px solid {CARD_BORDER};
    border-radius: 8px;
    padding: 6px 12px;
    color: {TEXT_PRIMARY};
    font-size: 12px;
}}
QPushButton#FilterBtn:hover {{ background: #F1F5F9; }}
"""
# =====================================================================
# REUSABLE CUSTOM WIDGETS
# =====================================================================
class IconTile(QWidget):
    """Soft rounded square containing a simple painted glyph."""
    def __init__(self, glyph: str, color: str, parent=None):
        super().__init__(parent)
        self._glyph = glyph
        self._color = QColor(color)
        self.setFixedSize(64, 64)
    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        bg = QColor(self._color); bg.setAlphaF(0.12)
        p.setBrush(QBrush(bg)); p.setPen(Qt.PenStyle.NoPen)
        p.drawRoundedRect(0, 0, self.width(), self.height(), 14, 14)
        p.setPen(QColor(self._color))
        f = QFont(); f.setPointSize(22); f.setBold(True)
        p.setFont(f)
        p.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, self._glyph)
        p.end()
def apply_shadow(widget: QWidget, blur=24, y=6, alpha=20):
    eff = QGraphicsDropShadowEffect(widget)
    eff.setBlurRadius(blur)
    eff.setOffset(0, y)
    eff.setColor(QColor(15, 23, 42, alpha))
    widget.setGraphicsEffect(eff)
# =====================================================================
# CHART FACTORIES (PyQtGraph)
# =====================================================================
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
def _styled_plot() -> pg.PlotWidget:
    pw = pg.PlotWidget()
    pw.setBackground("w")
    pw.setMouseEnabled(False, False)
    pw.setMenuEnabled(False)
    pw.showGrid(x=False, y=True, alpha=0.12)
    for name in ("bottom", "left"):
        ax = pw.getAxis(name)
        ax.setPen(pg.mkPen("#E2E8F0"))
        ax.setTextPen(pg.mkPen("#94A3B8"))
        ax.setStyle(tickLength=0)
    pw.getAxis("top").setStyle(showValues=False)
    pw.getAxis("right").setStyle(showValues=False)
    return pw
def make_line_chart(values, color: str, *, y_ticks, y_range) -> pg.PlotWidget:
    """Smooth line chart with filled area under curve."""
    pw = _styled_plot()
    pw.getAxis("bottom").setTicks([list(enumerate(DAYS))])
    pw.getAxis("left").setTicks([y_ticks])
    pw.setYRange(*y_range, padding=0.05)
    pw.setXRange(-0.2, len(values) - 0.8, padding=0)
    xs = list(range(len(values)))
    pen = pg.mkPen(color=color, width=2.5)
    fill = QColor(color); fill.setAlphaF(0.15)
    curve = pg.PlotCurveItem(
        xs, values, pen=pen,
        fillLevel=y_range[0], brush=fill,
    )
    pw.addItem(curve)
    pw.plot(
        xs, values, pen=pen,
        symbol="o", symbolSize=8,
        symbolBrush=color,
        symbolPen=pg.mkPen("white", width=2),
    )
    return pw
def make_bar_chart(values, color: str) -> pg.PlotWidget:
    """Vertical bar chart with value labels above each bar."""
    pw = _styled_plot()
    pw.getAxis("bottom").setTicks([list(enumerate(DAYS))])
    max_y = max(values) + 2
    ticks = [(i, f"{i} h") for i in range(0, int(max_y) + 1, 2)]
    pw.getAxis("left").setTicks([ticks])
    pw.setYRange(0, max_y, padding=0)
    pw.setXRange(-0.6, len(values) - 0.4, padding=0)
    xs = list(range(len(values)))
    brush = QColor(color)
    bg = pg.BarGraphItem(x=xs, height=values, width=0.55,
                         brush=brush, pen=pg.mkPen(color))
    pw.addItem(bg)
    # value labels
    for x, v in zip(xs, values):
        t = pg.TextItem(f"{v:.1f} h", color="#0F172A", anchor=(0.5, 1))
        t.setPos(x, v + 0.7)
        f = QFont(); f.setPointSize(9); f.setBold(True)
        t.setFont(f)
        pw.addItem(t)
    return pw
# =====================================================================
# LAYOUT BUILDERS
# =====================================================================
def make_card() -> QFrame:
    card = QFrame()
    card.setObjectName("Card")
    apply_shadow(card)
    return card
def filter_button(text: str = "This Week") -> QPushButton:
    b = QPushButton(f"{text}   ▾")
    b.setObjectName("FilterBtn")
    b.setCursor(Qt.CursorShape.PointingHandCursor)
    return b
# =====================================================================
# SIDEBAR
# =====================================================================
NAV_ITEMS = [
    ("⌂", "Dashboard"),
    ("📈", "Analytics"),
    ("📄", "Reports"),
    ("🔔", "Alerts"),
    ("⚙", "Settings"),
    ("👤", "Profile"),
]
class Sidebar(QFrame):
    def __init__(self, active="Analytics", parent=None):
        super().__init__(parent)
        self.setObjectName("Sidebar")
        self.setFixedWidth(240)
        root = QVBoxLayout(self)
        root.setContentsMargins(18, 22, 18, 18)
        root.setSpacing(6)
        # Brand
        brand_row = QHBoxLayout()
        brand_row.setSpacing(10)
        logo = QLabel("🧠")
        logo.setStyleSheet("font-size: 22px;")
        name = QLabel("ErgoMind AI")
        name.setObjectName("BrandText")
        brand_row.addWidget(logo)
        brand_row.addWidget(name)
        brand_row.addStretch()
        root.addLayout(brand_row)
        root.addSpacing(24)
        # Navigation
        for icon, label in NAV_ITEMS:
            btn = QPushButton(f"  {icon}    {label}")
            btn.setObjectName("NavItemActive" if label == active else "NavItem")
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            root.addWidget(btn)
        root.addStretch()
        # System status panel
        status = QFrame()
        status.setStyleSheet(
            f"background: {SIDEBAR_PANEL_BG}; border-radius: 12px;"
        )
        sl = QVBoxLayout(status)
        sl.setContentsMargins(14, 12, 14, 12)
        sl.setSpacing(4)
        t = QLabel("System Status"); t.setObjectName("StatusTitle")
        v = QLabel("●  All Systems Operational"); v.setObjectName("StatusValue")
        sl.addWidget(t); sl.addWidget(v)
        root.addWidget(status)
# =====================================================================
# TOPBAR
# =====================================================================
class Topbar(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(14)
        title_block = QVBoxLayout()
        title_block.setSpacing(2)
        t = QLabel("Analytics"); t.setObjectName("PageTitle")
        s = QLabel("Deep insights into your productivity and well-being.")
        s.setObjectName("PageSubtitle")
        title_block.addWidget(t)
        title_block.addWidget(s)
        root.addLayout(title_block)
        root.addStretch()
        search = QLineEdit()
        search.setObjectName("SearchBox")
        search.setPlaceholderText("🔍   Search anything...")
        search.setFixedSize(360, 38)
        root.addWidget(search)
        ai = QLabel("●  AI Active"); ai.setObjectName("AiPill")
        root.addWidget(ai)
        export = QPushButton("⤓  Export Report")
        export.setObjectName("ExportBtn")
        export.setFixedHeight(38)
        export.setCursor(Qt.CursorShape.PointingHandCursor)
        root.addWidget(export)
# =====================================================================
# METRIC CARDS (top row)
# =====================================================================
def build_metric_card(*, title: str, value: str, value_obj: str,
                      delta_arrow: str, delta_value: str,
                      glyph: str, color: str) -> QFrame:
    card = make_card()
    card.setMinimumHeight(170)
    row = QHBoxLayout(card)
    row.setContentsMargins(24, 22, 24, 22)
    row.setSpacing(20)
    row.addWidget(IconTile(glyph, color), alignment=Qt.AlignmentFlag.AlignTop)
    col = QVBoxLayout()
    col.setSpacing(4)
    t = QLabel(title); t.setObjectName("CardTitle")
    v = QLabel(value); v.setObjectName(value_obj)
    delta_row = QHBoxLayout()
    delta_row.setSpacing(6)
    arrow = QLabel(delta_arrow); arrow.setObjectName("DeltaUp")
    val = QLabel(delta_value); val.setObjectName("DeltaUp")
    txt = QLabel("from last week"); txt.setObjectName("DeltaText")
    delta_row.addWidget(arrow)
    delta_row.addWidget(val)
    delta_row.addWidget(txt)
    delta_row.addStretch()
    col.addWidget(t)
    col.addWidget(v)
    col.addStretch()
    col.addLayout(delta_row)
    row.addLayout(col, 1)
    return card
# =====================================================================
# CHART CARDS
# =====================================================================
def build_chart_card(title: str, legend_text: str, legend_color: str,
                     chart: QWidget, *, min_height: int = 320) -> QFrame:
    card = make_card()
    card.setMinimumHeight(min_height)
    root = QVBoxLayout(card)
    root.setContentsMargins(20, 18, 20, 18)
    root.setSpacing(8)
    head = QHBoxLayout()
    head.setSpacing(8)
    t = QLabel(title); t.setObjectName("SectionTitle")
    head.addWidget(t)
    head.addStretch()
    head.addWidget(filter_button("This Week"))
    root.addLayout(head)
    legend = QHBoxLayout()
    legend.setSpacing(6)
    dot = QLabel("●"); dot.setStyleSheet(f"color:{legend_color}; font-size:14px;")
    lbl = QLabel(legend_text); lbl.setObjectName("LegendText")
    legend.addWidget(dot)
    legend.addWidget(lbl)
    legend.addStretch()
    root.addLayout(legend)
    root.addWidget(chart, 1)
    return card
# =====================================================================
# ANALYTICS PAGE
# =====================================================================
class AnalyticsPage(QWidget):
    """Standalone Analytics page — embeddable in any QStackedWidget."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("AppRoot")
        self.setStyleSheet(MAIN_QSS)
        self._build()
    # ------------------------------------------------------------------
    def _build(self):
        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)
        root.addWidget(Sidebar(active="Analytics"))
        content = QFrame()
        content.setObjectName("ContentArea")
        root.addWidget(content, 1)
        outer = QVBoxLayout(content)
        outer.setContentsMargins(0, 0, 0, 0)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setStyleSheet("background: transparent;")
        outer.addWidget(scroll)
        page = QWidget()
        scroll.setWidget(page)
        layout = QVBoxLayout(page)
        layout.setContentsMargins(28, 26, 28, 28)
        layout.setSpacing(20)
        layout.addWidget(Topbar())
        layout.addLayout(self._metric_row())
        layout.addLayout(self._trend_row())
        layout.addWidget(self._screen_time_card())
        layout.addStretch()
    # ------------------------------------------------------------------
    def _metric_row(self) -> QHBoxLayout:
        row = QHBoxLayout()
        row.setSpacing(20)
        row.addWidget(build_metric_card(
            title="Productivity Score",
            value="92%", value_obj="BigValueBlue",
            delta_arrow="↑", delta_value="12%",
            glyph="📈", color=BLUE,
        ), 1)
        row.addWidget(build_metric_card(
            title="Screen Time",
            value="5h 22m", value_obj="BigValuePurple",
            delta_arrow="↓", delta_value="8%",
            glyph="⏱", color=PURPLE,
        ), 1)
        return row
    # ------------------------------------------------------------------
    def _trend_row(self) -> QHBoxLayout:
        row = QHBoxLayout()
        row.setSpacing(20)
        prod_chart = make_line_chart(
            [70, 80, 86, 94, 100, 90, 98], BLUE,
            y_ticks=[(0, "0"), (20, "20"), (40, "40"),
                     (60, "60"), (80, "80"), (100, "100")],
            y_range=(0, 105),
        )
        prod_chart.setMinimumHeight(260)
        row.addWidget(build_chart_card(
            "Productivity Trend", "Productivity Score (%)", BLUE, prod_chart,
        ), 1)
        fat_chart = make_line_chart(
            [3.8, 3.2, 2.8, 2.3, 1.8, 2.2, 1.5], PURPLE,
            y_ticks=[(i, str(i)) for i in range(0, 11, 2)],
            y_range=(0, 10),
        )
        fat_chart.setMinimumHeight(260)
        row.addWidget(build_chart_card(
            "Fatigue Trend", "Fatigue Level (1-10)", PURPLE, fat_chart,
        ), 1)
        return row
    # ------------------------------------------------------------------
    def _screen_time_card(self) -> QFrame:
        bars = make_bar_chart(
            [5.0, 6.0, 4.0, 7.0, 5.5, 8.0, 3.0], BLUE,
        )
        bars.setMinimumHeight(280)
        card = build_chart_card(
            "Weekly Screen Time", "Screen Time (Hours)", BLUE, bars,
            min_height=360,
        )
        return card
# =====================================================================
# ENTRYPOINT
# =====================================================================
def main():
    pg.setConfigOptions(antialias=True)
    app = QApplication(sys.argv)
    win = AnalyticsPage()
    win.setWindowTitle("ErgoMind AI — Analytics")
    win.resize(1600, 980)
    win.show()
    sys.exit(app.exec())
if __name__ == "__main__":
    main()
