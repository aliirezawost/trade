from PySide6.QtWidgets import QWidget, QVBoxLayout, QFormLayout, QGroupBox, QLabel, QTableWidget, QTableWidgetItem, QHeaderView
from PySide6.QtCore import Qt

class SignalPanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setLayoutDirection(Qt.RightToLeft)
        self.layout = QVBoxLayout(self)
        risk_group = QGroupBox("مدیریت ریسک"); risk_layout = QFormLayout(risk_group)
        risk_layout.addRow("بالانس:", QLabel("10000 $")); risk_layout.addRow("ریسک:", QLabel("1.0 %"))
        self.layout.addWidget(risk_group)
        self.table = QTableWidget(0, 6); self.table.setHorizontalHeaderLabels(["نماد","جهت","ورود","حد ضرر","TP1","امتیاز"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.layout.addWidget(self.table)
        
    def add_signal(self, sig: dict):
        r = self.table.rowCount(); self.table.insertRow(r)
        self.table.setItem(r, 0, QTableWidgetItem(sig['symbol'])); self.table.setItem(r, 1, QTableWidgetItem(sig['direction']))
        self.table.setItem(r, 2, QTableWidgetItem(str(sig['entry']))); self.table.setItem(r, 3, QTableWidgetItem(str(sig['stop_loss'])))
        self.table.setItem(r, 4, QTableWidgetItem(str(sig['take_profit_1']))); self.table.setItem(r, 5, QTableWidgetItem(f"{sig['confidence']:.2f}"))
