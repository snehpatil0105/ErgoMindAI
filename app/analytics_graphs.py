# app/analytics_graphs.py

import pyqtgraph as pg

pg.setConfigOptions(
    antialias=True
)

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def create_base_graph():

    graph = pg.PlotWidget()

    graph.setMinimumHeight(220)

    graph.setBackground("w")

    graph.showGrid(x=False, y=True, alpha=0.15)

    graph.setMouseEnabled(False, False)

    graph.setMenuEnabled(False)

    graph.getAxis("bottom").setPen(pg.mkPen("#CBD5E1"))

    graph.getAxis("left").setPen(pg.mkPen("#CBD5E1"))

    graph.getAxis("bottom").setTextPen(pg.mkPen("#64748B"))

    graph.getAxis("left").setTextPen(pg.mkPen("#64748B"))

    graph.setContentsMargins(
        10,
        10,
        10,
        10
    )

    graph.getPlotItem().layout.setContentsMargins(
        4,
        4,
        8,
        8
    )

    return graph

def productivity_graph():

    graph = create_base_graph()

    x = [0]

    y = [0]

    pen = pg.mkPen("#2563EB", width=2.5)

    curve = graph.plot(
        x,
        y,
        pen=pen
    )
    graph.setYRange(0, 100)

    return graph, curve

def fatigue_graph():

    graph = create_base_graph()

    x = [0]

    y = [0]

    pen = pg.mkPen("#8B5CF6", width=3)

    curve = graph.plot(
        x,
        y,
        pen=pen
    )

    graph.setYRange(0, 10)

    return graph, curve

def screen_time_graph():

    graph = create_base_graph()

    x = list(range(7))

    y = [0, 0, 0, 0, 0, 0, 0]

    bars = pg.BarGraphItem(
        x=x,
        height=y,
        width=0.5,
        brush="#2563EB"
    )

    graph.setXRange(-0.5, 6.5)

    graph.getAxis("bottom").setTicks(
        [list(enumerate(DAYS))]
    )

    graph.addItem(bars)

    return graph, bars
