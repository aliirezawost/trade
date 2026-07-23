import unittest
import pandas as pd
import numpy as np
from src.analysis.indicators import TechnicalIndicators

class TestIndicators(unittest.TestCase):
    def setUp(self):
        dates = pd.date_range("2023-01-01", periods=200, freq="D")
        self.df = pd.DataFrame({
            'open': np.random.uniform(100, 110, 200), 'high': np.random.uniform(110, 120, 200),
            'low': np.random.uniform(90, 100, 200), 'close': np.random.uniform(100, 110, 200),
            'volume': np.random.uniform(1000, 5000, 200)
        }, index=dates)

    def test_indicators(self):
        df = TechnicalIndicators.add_all_indicators(self.df)
        self.assertIn('EMA_9', df.columns)
        self.assertIn('RSI_14', df.columns)

if __name__ == '__main__':
    unittest.main()
