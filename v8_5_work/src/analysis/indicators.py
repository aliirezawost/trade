import pandas as pd
import pandas_ta as ta
from typing import Dict, Any

class TechnicalIndicators:
    @staticmethod
    def add_all_indicators(df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()
        df.ta.ema(length=9, append=True); df.ta.ema(length=21, append=True); df.ta.ema(length=50, append=True); df.ta.ema(length=200, append=True)
        df.ta.sma(length=100, append=True); df.ta.wma(length=20, append=True); df.ta.vwap(append=True)
        df.ta.macd(append=True); df.ta.rsi(length=14, append=True); df.ta.cci(length=20, append=True)
        df.ta.mfi(length=14, append=True); df.ta.stoch(append=True); df.ta.atr(length=14, append=True)
        df.ta.bbands(append=True); df.ta.kc(append=True); df.ta.donchian(append=True); df.ta.supertrend(append=True)
        df.ta.adx(length=14, append=True); df.ta.psar(append=True); df.ta.obv(append=True); df.ta.cmf(append=True)
        df.ta.ichimoku(append=True); df.ta.pivots(append=True)
        df.ffill(inplace=True)
        df.bfill(inplace=True)
        df.dropna(inplace=True)
        return df

    @staticmethod
    def get_indicator_summary(df: pd.DataFrame) -> Dict[str, Any]:
        if df is None or df.empty:
            return {}
        last = df.iloc[-1]
        return {
            'rsi': float(last.get('RSI_14', 50) or 50),
            'macd_hist': float(last.get('MACDh_12_26_9', 0) or 0),
            'atr': float(last.get('ATRr_14', 0) or 0),
            'adx': float(last.get('ADX_14', 0) or 0),
            'ema_9': last.get('EMA_9'),
            'ema_21': last.get('EMA_21'),
            'ema_50': last.get('EMA_50'),
            'ema_200': last.get('EMA_200'),
            'vwap': last.get('VWAP_D')
        }
