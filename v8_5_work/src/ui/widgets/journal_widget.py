from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QHeaderView, QLabel, QTextEdit, QLineEdit, QMessageBox
from PySide6.QtCore import Qt
from src.core.database import db_manager, TradeJournalModel


class JournalWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setLayoutDirection(Qt.RightToLeft)
        self
        self.layout = QVBoxLayout(self)
        h = QHBoxLayout()
        self.sig_id = QLineEdit()
        self.notes = QTextEdit()
        self.save = QPushButton("ثبت")
        h.addWidget(QLabel("آیدی:"))
        h.addWidget(self.sig_id)
        h.addWidget(self.notes)
        h.addWidget(self.save)
        self.layout.addLayout(h)
        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(
            ["ID", "تاریخ", "نتیجه", "یادداشت"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.layout.addWidget(self.table)
        self.save.clicked.connect(self.save_journal)
        self.load_data()

    def save_journal(self):
        s = db_manager.get_session()
        try:
            s.add(TradeJournalModel(signal_id=int(
                self.sig_id.text()), notes=self.notes.toPlainText()))
            s.commit()
            self.load_data()
        except:
            s.rollback()
        finally:
            s.close()

    def load_data(self):
        s = db_manager.get_session()
        journals = s.query(TradeJournalModel).all()
        s.close()
        self.table.setRowCount(0)
        for r, j in enumerate(journals):
            self.table.insertRow(r)
            self.table.setItem(r, 0, QTableWidgetItem(str(j.id)))
            self.table.setItem(r, 1, QTableWidgetItem(
                j.timestamp.strftime("%Y-%m-%d")))
            self.table.setItem(r, 2, QTableWidgetItem(str(j.result)))
            self.table.setItem(r, 3, QTableWidgetItem(j.notes or ""))
