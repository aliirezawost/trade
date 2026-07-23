import os
from dataclasses import dataclass, field
from typing import List, Dict

@dataclass
class Settings:
    APP_NAME: str = "تحلیل‌گر حرفه‌ای فارکس و کریپتو"
    VERSION: str = "1.0.0"
    DATABASE_URL: str = "sqlite:///trading_analyzer.db"
    CRYPTO_EXCHANGES: List[str] = field(default_factory=lambda: ["binance", "coinbase", "kraken", "kucoin"])
    FOREX_PROVIDERS: List[str] = field(default_factory=lambda: ["oanda", "alpha_vantage", "twelve_data"])
    FOREX_API_KEYS: Dict[str, str] = field(default_factory=lambda: {
        "oanda": os.getenv("OANDA_API_KEY", ""),
        "alpha_vantage": os.getenv("ALPHA_VANTAGE_API_KEY", ""),
        "twelve_data": os.getenv("TWELVE_DATA_API_KEY", "")
    })
    TIMEFRAMES: List[str] = field(default_factory=lambda: ["1m", "3m", "5m", "15m", "30m", "1H", "4H", "1D", "1W", "1M"])
    DEFAULT_RISK_PERCENT: float = 1.0
    MAX_DAILY_RISK_PERCENT: float = 3.0
    MAX_DRAWDOWN_PERCENT: float = 10.0
    SIGNAL_THRESHOLD: float = 70.0
    THEME: str = "dark"
    LANGUAGE: str = "fa"
    RTL: bool = True

settings = Settings()
