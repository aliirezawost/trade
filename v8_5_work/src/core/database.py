from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Boolean, Text
from sqlalchemy.orm import declarative_base, sessionmaker
from src.core.config import settings
from src.core.logger import logger
from datetime import datetime

Base = declarative_base()

class SignalModel(Base):
    __tablename__ = 'signals'
    id = Column(Integer, primary_key=True)
    symbol = Column(String, nullable=False)
    direction = Column(String, nullable=False)
    entry = Column(Float, nullable=False)
    stop_loss = Column(Float, nullable=False)
    take_profit_1 = Column(Float)
    take_profit_2 = Column(Float)
    take_profit_3 = Column(Float)
    confidence = Column(Float, nullable=False)
    trend = Column(String)
    risk_level = Column(String)
    reasons = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)

class TradeJournalModel(Base):
    __tablename__ = 'trade_journal'
    id = Column(Integer, primary_key=True)
    signal_id = Column(Integer)
    entry_reason = Column(Text)
    exit_reason = Column(Text)
    result = Column(Float)
    screenshot_path = Column(String)
    notes = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)

class DatabaseManager:
    def __init__(self):
        self.engine = create_engine(settings.DATABASE_URL, echo=False)
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)
        logger.info("Database initialized successfully.")

    def get_session(self):
        return self.Session()

db_manager = DatabaseManager()
