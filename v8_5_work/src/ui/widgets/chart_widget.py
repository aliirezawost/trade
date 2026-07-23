import plotly.graph_objects as go
import pandas as pd

from PySide6.QtWidgets import QWidget, QVBoxLayout
from PySide6.QtCore import Qt
from PySide6.QtWebEngineWidgets import QWebEngineView


class ChartWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setLayoutDirection(Qt.RightToLeft)

        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)

        self.browser = QWebEngineView()
        self.layout.addWidget(self.browser)

    def plot_candlestick(self, df: pd.DataFrame, title: str = "Chart"):

        if df is None or df.empty:
            return

        fig = go.Figure(
            data=[
                go.Candlestick(
                    x=df.index,
                    open=df["open"],
                    high=df["high"],
                    low=df["low"],
                    close=df["close"]
                )
            ]
        )

        fig.update_layout(
            title=title,
            template="plotly_dark",
            xaxis_rangeslider_visible=False
        )

        html = fig.to_html(
            include_plotlyjs="cdn"
        )

        self.browser.setHtml(html)
