import pandas as pd
import numpy as np

class PriceAction:
    @staticmethod
    def detect_candle_patterns(df: pd.DataFrame) -> pd.DataFrame:
        df['pattern'] = 'None'
        for i in range(2, len(df)):
            o, h, l, c = df['open'].iloc[i], df['high'].iloc[i], df['low'].iloc[i], df['close'].iloc[i]
            body = abs(o - c); range_ = h - l; upper_wick = h - max(o, c); lower_wick = min(o, c) - l
            if lower_wick > body * 2 and upper_wick < body * 0.5: df.loc[df.index[i], 'pattern'] = 'Bullish Pin Bar'
            elif upper_wick > body * 2 and lower_wick < body * 0.5: df.loc[df.index[i], 'pattern'] = 'Bearish Pin Bar'
            if body <= range_ * 0.1: df.loc[df.index[i], 'pattern'] = 'Doji'
        return df
