import pandas as pd
import matplotlib.pyplot as plt
from reportlab.pdfgen import canvas
from typing import List, Dict

class ExportManager:
    @staticmethod
    def export_excel(data: List[Dict], fn: str = "report.xlsx"):
        pd.DataFrame(data).to_excel(fn, index=False)
        return fn

    @staticmethod
    def export_pdf(report: Dict, fn: str = "backtest.pdf"):
        c = canvas.Canvas(fn); y = 800
        c.drawString(50, y, "Backtest Report"); y -= 40
        for k, v in report.items():
            if k != 'equity_curve': c.drawString(50, y, f"{k}: {v}"); y -= 20
        c.save()
        return fn
