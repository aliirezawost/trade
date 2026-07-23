import pandas as pd
from typing import Dict, Optional
from src.data.manager import data_manager
from src.analysis.indicators import TechnicalIndicators

class MultiTimeframeAnalyzer:
    @staticmethod
    def determine_trend(df: pd.DataFrame) -> str:
        if 'EMA_50' not in df.columns or 'EMA_200' not in df.columns: return "Unknown"
        last = df.iloc[-1]
        if last['EMA_50'] > last['EMA_200']: return "Uptrend"
        elif last['EMA_50'] < last['EMA_200']: return "Downtrend"
        return "Sideways"

    @staticmethod
    def analyze(symbol: str, market_type: str, entry_tf: str) -> Optional[Dict[str, str]]:
        required_tfs = ["4H", "1D"] # Simplified
        trends = {}
        for tf in required_tfs:
            df = data_manager.get_data(symbol, tf, market_type, 300)
            if df is not None and not df.empty:
                df = TechnicalIndicators.add_all_indicators(df)
                trends[tf] = MultiTimeframeAnalyzer.determine_trend(df)
        return trends
