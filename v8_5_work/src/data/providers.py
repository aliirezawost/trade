
import ccxt
import pandas as pd
import requests
from src.core.logger import logger
from src.core.config import settings

def normalize_timeframe(tf):
    return {"1M":"1M","1W":"1w","1D":"1d","D":"1d","H":"1h","1H":"1h","4H":"4h"}.get(tf, tf.lower())

def normalize_symbol(symbol):
    return symbol.replace("-","/")

class BaseProvider:
    def fetch_ohlcv(self, symbol, timeframe, limit=500):
        raise NotImplementedError

class CryptoProvider(BaseProvider):
    def __init__(self, exchange_name="binance"):
        self.name=exchange_name
        try:
            cls=getattr(ccxt, exchange_name)
            self.exchange=cls({"enableRateLimit":True,"timeout":15000})
            # avoid long startup failures on blocked exchanges
            self.exchange.load_markets()
            logger.info(f"Crypto provider initialized: {exchange_name}")
        except Exception as e:
            logger.warning(f"{exchange_name} init failed: {e}")
            self.exchange=None

    def fetch_ohlcv(self,symbol,timeframe,limit=500):
        if not self.exchange:return None
        try:
            symbol=normalize_symbol(symbol)
            if symbol not in self.exchange.symbols:
                return None
            rows=self.exchange.fetch_ohlcv(symbol,normalize_timeframe(timeframe),limit=limit)
            if not rows:return None
            df=pd.DataFrame(rows,columns=["timestamp","open","high","low","close","volume"])
            df["timestamp"]=pd.to_datetime(df.timestamp,unit="ms")
            return df.set_index("timestamp")
        except Exception as e:
            logger.warning(f"Crypto provider error {self.name} {symbol}: {e}")
            return None

class YahooProvider(BaseProvider):
    def fetch_ohlcv(self,symbol,timeframe,limit=500):
        try:
            import yfinance as yf
            s=symbol.replace("/","-")
            if s.endswith("-USDT"): s=s.replace("-USDT","-USD")
            data=yf.download(s,period="2y",interval=normalize_timeframe(timeframe),progress=False,auto_adjust=False)
            if data is None or data.empty:return None
            if isinstance(data.columns,pd.MultiIndex): data.columns=data.columns.get_level_values(0)
            data.columns=[x.lower() for x in data.columns]
            if "volume" not in data:data["volume"]=0
            return data[["open","high","low","close","volume"]].tail(limit)
        except Exception as e:
            logger.warning(f"Yahoo fallback failed {symbol}: {e}")
            return None

class CoinGeckoProvider(BaseProvider):
    def fetch_ohlcv(self,symbol,timeframe,limit=500):
        try:
            coin=symbol.split("/")[0].lower()
            r=requests.get(f"https://api.coingecko.com/api/v3/coins/{coin}/ohlc",
              params={"vs_currency":"usd","days":"30"},timeout=10)
            data=r.json()
            if not isinstance(data,list): return None
            df=pd.DataFrame(data,columns=["timestamp","open","high","low","close"])
            df["volume"]=0
            df.timestamp=pd.to_datetime(df.timestamp,unit="ms")
            return df.set_index("timestamp").tail(limit)
        except Exception as e:
            return None

class ForexProvider(YahooProvider):
    pass

class DataProviderFactory:
    @staticmethod
    def get_provider(market_type,provider_name=None):
        return CryptoProvider(provider_name or "binance") if market_type=="crypto" else ForexProvider()
