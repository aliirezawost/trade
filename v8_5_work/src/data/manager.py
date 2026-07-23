import pandas as pd
from typing import Optional
from src.data.providers import DataProviderFactory, YahooProvider, CoinGeckoProvider
from src.core.config import settings
from src.core.logger import logger
from src.ai.signal_ai import AISignalEngine

class DataManager:
    def __init__(self):
        self.crypto_providers=[DataProviderFactory.get_provider('crypto',x) for x in settings.CRYPTO_EXCHANGES]
        self.forex_providers=[DataProviderFactory.get_provider('forex',x) for x in settings.FOREX_PROVIDERS]
        self.yahoo=YahooProvider()
        self.coingecko=CoinGeckoProvider()
        self.ai=AISignalEngine()

    def get_data(self,symbol,timeframe,market_type,limit=500)->Optional[pd.DataFrame]:
        market_type = 'forex' if ('/' in symbol and symbol.split('/')[1].upper() in ['USD','JPY','GBP','EUR']) or symbol.startswith('XAU') else market_type
        providers=self.forex_providers if market_type=='forex' else self.crypto_providers

        for p in providers:
            try:
                df=p.fetch_ohlcv(symbol,timeframe,limit)
                if df is not None and not df.empty:
                    logger.info(f"Successfully fetched {symbol} data")
                    return df
            except Exception as e:
                logger.warning(f"Provider failed {symbol}: {e}")

        df=self.yahoo.fetch_ohlcv(symbol,timeframe,limit)
        if df is not None and not df.empty:
            logger.info(f"Yahoo fallback successful {symbol}")
            return df

        if market_type == 'crypto':
            df=self.coingecko.fetch_ohlcv(symbol,timeframe,limit)
            if df is not None and not df.empty:
                logger.info(f"CoinGecko fallback successful {symbol}")
                return df

        logger.error(f"All providers failed for {symbol}")
        return None

data_manager=DataManager()
