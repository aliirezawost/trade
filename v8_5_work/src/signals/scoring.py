from typing import Dict, Any

class SignalScorer:
    @staticmethod
    def calculate_score(analysis: Dict[str, Any], ai_prob: float, news_ok: bool) -> float:
        score = 0.0
        if analysis.get('smc', {}).get('last_bos'): score += 20
        trend = analysis.get('mtf_trend', {})
        if trend.get('4H') == trend.get('1D') and trend.get('1D') != "Sideways": score += 20
        if 40 < analysis.get('indicators', {}).get('rsi', 50) < 60: score += 10
        if analysis.get('indicators', {}).get('macd_hist', 0) > 0: score += 10
        if analysis.get('smc', {}).get('order_blocks'): score += 15
        score += (ai_prob / 100) * 15
        if news_ok: score += 10
        return min(score, 100.0)
