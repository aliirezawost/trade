import pandas as pd
from typing import Dict, List

class BacktestEngine:
    @staticmethod
    def run(df: pd.DataFrame, initial_balance: float = 10000, risk_percent: float = 1.0) -> Dict:
        balance = initial_balance; position = None; trades = []
        for i in range(100, len(df)):
            row = df.iloc[i]; prev = df.iloc[i-1]
            buy = prev['EMA_9'] < prev['EMA_21'] and row['EMA_9'] > row['EMA_21']
            sell = prev['EMA_9'] > prev['EMA_21'] and row['EMA_9'] < row['EMA_21']
            if not position and buy:
                entry = row['close']; sl = entry - row['ATRr_14'] * 1.5; tp = entry + row['ATRr_14'] * 3.0
                size = (balance * (risk_percent/100)) / (entry - sl)
                position = {'type': 'long', 'entry': entry, 'sl': sl, 'tp': tp, 'size': size}
            elif not position and sell:
                entry = row['close']; sl = entry + row['ATRr_14'] * 1.5; tp = entry - row['ATRr_14'] * 3.0
                size = (balance * (risk_percent/100)) / (sl - entry)
                position = {'type': 'short', 'entry': entry, 'sl': sl, 'tp': tp, 'size': size}
            if position:
                if position['type'] == 'long':
                    if row['low'] <= position['sl']: balance -= (position['entry'] - position['sl']) * position['size']; trades.append(balance); position = None
                    elif row['high'] >= position['tp']: balance += (position['tp'] - position['entry']) * position['size']; trades.append(balance); position = None
                else:
                    if row['high'] >= position['sl']: balance -= (position['sl'] - position['entry']) * position['size']; trades.append(balance); position = None
                    elif row['low'] <= position['tp']: balance += (position['entry'] - position['tp']) * position['size']; trades.append(balance); position = None
        wins = len([t for t in trades if t > initial_balance])
        return {'final_balance': balance, 'total_trades': len(trades), 'win_rate': (wins/len(trades)*100) if trades else 0}
