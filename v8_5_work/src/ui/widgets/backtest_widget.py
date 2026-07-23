from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QComboBox, QDoubleSpinBox, QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox
from PySide6.QtCore import Qt
from src.data.manager import data_manager
from src.backtesting.engine import BacktestEngine


class BacktestWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setLayoutDirection(Qt.RightToLeft)
        self
        self.layout = QVBoxLayout(self)
        h = QHBoxLayout()
        self.sym = QComboBox()
        self.sym.addItems(["BTC/USDT", "ETH/USDT"])
        self.tf = QComboBox()
        self.tf.addItems(["15m", "1H", "4H"])
        self.run_btn = QPushButton("اجرای بک‌تست")
        h.addWidget(QLabel("نماد:"))
        h.addWidget(self.sym)
        h.addWidget(QLabel("تایم فریم:"))
        h.addWidget(self.tf)
        h.addWidget(self.run_btn)
        self.layout.addLayout(h)
        self.table = QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels(["معیار", "مقدار"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.layout.addWidget(self.table)
        self.run_btn.clicked.connect(self.run)

    def run(self):
        df = data_manager.get_data(
            self.sym.currentText(), self.tf.currentText(), "crypto", 1000)
        if df is None:
            return
        engine = BacktestEngine()
        res = engine.run(df)
        self.table.setRowCount(0)
        for k, v in res.items():
            r = self.table.rowCount()
            self.table.insertRow(r)
            self.table.setItem(r, 0, QTableWidgetItem(k))
            self.table.setItem(r, 1, QTableWidgetItem(str(v)))
