from typing import Dict
from src.core.config import settings

class RiskManager:
    @staticmethod
    def calculate_position_size(balance: float, entry: float, sl: float, risk_pct: float = None) -> Dict:
        risk = risk_pct or settings.DEFAULT_RISK_PERCENT
        risk_amount = balance * (risk / 100)
        sl_dist = abs(entry - sl)
        if sl_dist == 0: return {'error': 'SL zero'}
        return {'risk_amount': risk_amount, 'position_size': risk_amount / sl_dist}
