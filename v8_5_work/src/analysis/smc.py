import pandas as pd
import numpy as np
from typing import List, Dict, Optional

class SmartMoneyConcepts:
    @staticmethod
    def find_swings(df: pd.DataFrame, length: int = 5) -> pd.DataFrame:
        df['swing_high'] = np.nan; df['swing_low'] = np.nan
        for i in range(length, len(df) - length):
            if df['high'].iloc[i] == df['high'].iloc[i-length:i+length+1].max(): df.loc[df.index[i], 'swing_high'] = df['high'].iloc[i]
            if df['low'].iloc[i] == df['low'].iloc[i-length:i+length+1].min(): df.loc[df.index[i], 'swing_low'] = df['low'].iloc[i]
        return df

    @staticmethod
    def detect_bos_choch(df: pd.DataFrame) -> pd.DataFrame:
        df['bos'] = np.nan; df['choch'] = np.nan; df['mss'] = np.nan
        last_sh = None; last_sl = None; trend = "up"
        for i in range(len(df)):
            if not np.isnan(df['swing_high'].iloc[i]): last_sh = df['swing_high'].iloc[i]
            if not np.isnan(df['swing_low'].iloc[i]): last_sl = df['swing_low'].iloc[i]
            if last_sh and df['close'].iloc[i] > last_sh:
                if trend == "down": df.loc[df.index[i], 'choch'] = last_sh; df.loc[df.index[i], 'mss'] = last_sh
                else: df.loc[df.index[i], 'bos'] = last_sh
                trend = "up"; last_sh = None
            elif last_sl and df['close'].iloc[i] < last_sl:
                if trend == "up": df.loc[df.index[i], 'choch'] = last_sl; df.loc[df.index[i], 'mss'] = last_sl
                else: df.loc[df.index[i], 'bos'] = last_sl
                trend = "down"; last_sl = None
        return df

    @staticmethod
    def find_order_blocks(df: pd.DataFrame, lookback: int = 10) -> List[Dict]:
        obs = []
        for i in range(lookback, len(df)):
            if df['close'].iloc[i] > df['open'].iloc[i] and df['close'].iloc[i-1] < df['open'].iloc[i-1]:
                if (df['close'].iloc[i] - df['open'].iloc[i]) > (df['open'].iloc[i-1] - df['close'].iloc[i-1]) * 1.5:
                    obs.append({'type': 'bullish', 'top': df['high'].iloc[i-1], 'bottom': df['low'].iloc[i-1]})
            elif df['close'].iloc[i] < df['open'].iloc[i] and df['close'].iloc[i-1] > df['open'].iloc[i-1]:
                if (df['open'].iloc[i] - df['close'].iloc[i]) > (df['close'].iloc[i-1] - df['open'].iloc[i-1]) * 1.5:
                    obs.append({'type': 'bearish', 'top': df['high'].iloc[i-1], 'bottom': df['low'].iloc[i-1]})
        return obs[-5:]

    @staticmethod
    def find_fvg(df: pd.DataFrame) -> List[Dict]:
        fvgs = []
        for i in range(2, len(df)):
            if df['low'].iloc[i] > df['high'].iloc[i-2]: fvgs.append({'type': 'bullish', 'top': df['low'].iloc[i], 'bottom': df['high'].iloc[i-2]})
            elif df['high'].iloc[i] < df['low'].iloc[i-2]: fvgs.append({'type': 'bearish', 'top': df['low'].iloc[i-2], 'bottom': df['high'].iloc[i]})
        return fvgs[-5:]


    @staticmethod
    def find_liquidity_sweeps(df: pd.DataFrame, window: int = 20) -> List[Dict]:
        sweeps = []
        for i in range(window, len(df)):
            recent_high = df['high'].iloc[i-window:i].max()
            recent_low = df['low'].iloc[i-window:i].min()
            if df['high'].iloc[i] > recent_high and df['close'].iloc[i] < recent_high:
                sweeps.append({'type':'buy_side_sweep','level':float(recent_high),'index':str(df.index[i])})
            if df['low'].iloc[i] < recent_low and df['close'].iloc[i] > recent_low:
                sweeps.append({'type':'sell_side_sweep','level':float(recent_low),'index':str(df.index[i])})
        return sweeps[-5:]

    @staticmethod
    def get_ote(df: pd.DataFrame) -> Optional[Dict]:
        highest = df['high'].tail(20).max(); lowest = df['low'].tail(20).min(); diff = highest - lowest
        if df['close'].iloc[-1] > (highest + lowest) / 2: return {'zone': 'long', 'top': highest - (diff * 0.62), 'bottom': highest - (diff * 0.79)}
        else: return {'zone': 'short', 'top': lowest + (diff * 0.79), 'bottom': lowest + (diff * 0.62)}

    @staticmethod
    def analyze(df: pd.DataFrame) -> Dict:
        df = SmartMoneyConcepts.find_swings(df)
        df = SmartMoneyConcepts.detect_bos_choch(df)
        return {
            'order_blocks': SmartMoneyConcepts.find_order_blocks(df),
            'fvgs': SmartMoneyConcepts.find_fvg(df),
            'liquidity_sweeps': SmartMoneyConcepts.find_liquidity_sweeps(df),
            'ote': SmartMoneyConcepts.get_ote(df),
            'last_bos': df[df['bos'].notna()].tail(1).to_dict('records'),
            'last_choch': df[df['choch'].notna()].tail(1).to_dict('records')
        }
