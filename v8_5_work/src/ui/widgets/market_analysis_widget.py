from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QHeaderView, QLabel
from PySide6.QtCore import Qt, QThread, Signal
from src.signals.generator import SignalGenerator
import time


class Worker(QThread):
    sig = Signal(dict)

    def __init__(self, syms): super().__init__(
    ); self.syms = syms; self.gen = SignalGenerator()

    def run(self):
        for s in self.syms:
            try:
                res = self.gen.generate(s, "crypto", "15m")
                if res:
                    self.sig.emit(res)
            except:
                pass
            time.sleep(0.5)


class MarketAnalysisWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setLayoutDirection(Qt.RightToLeft)
        self
        self.layout = QVBoxLayout(self)
        h = QHBoxLayout()
        self.btn = QPushButton("اسکن بازار")
        self.lbl = QLabel("آماده")
        h.addWidget(self.btn)
        h.addWidget(self.lbl)
        self.layout.addLayout(h)
        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["نماد", "جهت", "ورود", "امتیاز"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.layout.addWidget(self.table)
        self.btn.clicked.connect(self.scan)

    def scan(self):
        self.btn.setEnabled(False)
        self.worker = Worker(["BTC/USDT", "ETH/USDT", "SOL/USDT"])
        self.worker.sig.connect(self.add_sig)
        self.worker.start()

    def add_sig(self, s):
        r = self.table.rowCount()
        self.table.insertRow(r)
        self.table.setItem(r, 0, QTableWidgetItem(s['symbol']))
        self.table.setItem(r, 1, QTableWidgetItem(s['direction']))
        self.table.setItem(r, 2, QTableWidgetItem(str(s['entry'])))
        self.table.setItem(r, 3, QTableWidgetItem(f"{s['confidence']:.2f}"))
