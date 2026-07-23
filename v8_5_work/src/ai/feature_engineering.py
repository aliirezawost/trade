import pandas as pd
import numpy as np
from typing import Tuple

class FeatureEngineer:
    @staticmethod
    def create_features(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series]:
        df = df.copy()
        df['returns'] = df['close'].pct_change()
        df['volatility'] = df['returns'].rolling(14).std()
        df['ema_diff'] = df['EMA_9'] - df['EMA_21']
        df['target'] = np.where(df['close'].shift(-5) > df['close'] * 1.01, 1, 0)
        df.dropna(inplace=True)
        X = df[['returns', 'volatility', 'ema_diff', 'RSI_14', 'MACDh_12_26_9', 'ATRr_14']]
        y = df['target']
        return X, y
