
import pandas as pd

class PriceAction:
    def analyze(self, df):
        if df is None or len(df)<3:
            return {}
        c=df.iloc[-1]; p=df.iloc[-2]
        body=abs(c.close-c.open)
        rng=max(c.high-c.low,1e-9)
        return {
            "bullish_engulfing": bool(c.close>c.open and p.close<p.open and c.close>=p.open),
            "bearish_engulfing": bool(c.close<c.open and p.close>p.open and c.close<=p.open),
            "pinbar_bull": bool((min(c.open,c.close)-c.low)>body*2),
            "pinbar_bear": bool((c.high-max(c.open,c.close))>body*2),
            "strength": round(min(body/rng,1)*100,2)
        }
