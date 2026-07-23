import pandas as pd
import numpy as np
from typing import List

class ClassicalPatterns:
    @staticmethod
    def detect_double_top_bottom(df: pd.DataFrame, order: int = 5) -> List[str]:
        patterns = []
        highs = df['high'].rolling(order, center=True).max()
        lows = df['low'].rolling(order, center=True).min()
        peaks = df[df['high'] == highs].dropna()
        if len(peaks) >= 2 and abs(peaks['high'].iloc[-2] - peaks['high'].iloc[-1]) < (peaks['high'].mean() * 0.005): patterns.append('Double Top')
        troughs = df[df['low'] == lows].dropna()
        if len(troughs) >= 2 and abs(troughs['low'].iloc[-2] - troughs['low'].iloc[-1]) < (troughs['low'].mean() * 0.005): patterns.append('Double Bottom')
        return patterns

    @staticmethod
    def analyze_all_patterns(df: pd.DataFrame) -> dict:
        return {'double_patterns': ClassicalPatterns.detect_double_top_bottom(df)}
