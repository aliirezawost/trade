import sys
from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QComboBox, QTabWidget, QMessageBox, QStatusBar
from PySide6.QtCore import Qt, QThread, Signal
from src.ui.styles import DARK_QSS, LIGHT_QSS
from src.ui.widgets.chart_widget import ChartWidget
from src.ui.widgets.signal_panel import SignalPanel
from src.ui.widgets.journal_widget import JournalWidget
from src.ui.widgets.backtest_widget import BacktestWidget
from src.ui.widgets.market_analysis_widget import MarketAnalysisWidget
from src.signals.generator import SignalGenerator
from src.data.manager import data_manager
from src.core.config import settings

class ScanWorker(QThread):
    signal_ready = Signal(dict)
    def __init__(self, sym, mkt, tf): super().__init__(); self.sym=sym; self.mkt=mkt; self.tf=tf; self.gen=SignalGenerator()
    def run(self):
        sig = self.gen.generate(self.sym, self.mkt, self.tf)
        if sig: self.signal_ready.emit(sig)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__(); self.setWindowTitle(settings.APP_NAME); self.resize(1200, 800); self.setStyleSheet(DARK_QSS)
        cw = QWidget(); cw; self.setCentralWidget(cw); ml = QVBoxLayout(cw)
        hl = QHBoxLayout()
        self.sym_in = QComboBox(); self.sym_in.addItems(["BTC/USDT", "ETH/USDT", "EUR/USD"]); self.sym_in.setEditable(True)
        self.mkt_in = QComboBox(); self.mkt_in.addItems(["crypto", "forex"])
        self.tf_in = QComboBox(); self.tf_in.addItems(settings.TIMEFRAMES); self.tf_in.setCurrentText("15m")
        self.scan_btn = QPushButton("اسکن و تحلیل"); self.theme_btn = QPushButton("تم")
        hl.addWidget(QLabel("نماد:")); hl.addWidget(self.sym_in); hl.addWidget(QLabel("بازار:")); hl.addWidget(self.mkt_in)
        hl.addWidget(QLabel("تایم‌فریم:")); hl.addWidget(self.tf_in); hl.addStretch(); hl.addWidget(self.theme_btn); hl.addWidget(self.scan_btn)
        ml.addLayout(hl)
        self.tabs = QTabWidget(); self.tabs
        dash = QWidget(); dl = QHBoxLayout(dash)
        self.chart = ChartWidget(); self.panel = SignalPanel()
        dl.addWidget(self.chart, 65); dl.addWidget(self.panel, 35)
        self.tabs.addTab(dash, "داشبورد"); self.tabs.addTab(MarketAnalysisWidget(), "تحلیل بازار")
        self.tabs.addTab(JournalWidget(), "ژورنال"); self.tabs.addTab(BacktestWidget(), "بک‌تست")
        ml.addWidget(self.tabs)
        self.setStatusBar(QStatusBar())
        self.scan_btn.clicked.connect(self.start_scan); self.theme_btn.clicked.connect(self.toggle_theme)
        
    def start_scan(self):
        df = data_manager.get_data(self.sym_in.currentText(), self.tf_in.currentText(), self.mkt_in.currentText(), 200)
        self.chart.plot_candlestick(df, self.sym_in.currentText())
        self.worker = ScanWorker(self.sym_in.currentText(), self.mkt_in.currentText(), self.tf_in.currentText())
        self.worker.signal_ready.connect(self.on_sig); self.worker.start()
        
    def on_sig(self, sig): self.panel.add_signal(sig)
    def toggle_theme(self): self.setStyleSheet(LIGHT_QSS if self.styleSheet() == DARK_QSS else DARK_QSS)
