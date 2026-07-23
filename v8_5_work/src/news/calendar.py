import requests
from datetime import datetime
from src.core.logger import logger

class NewsFilter:
    def __init__(self): self.cache = []; self.last_fetch = None
    def fetch_calendar(self):
        try:
            response = requests.get("https://nfs.faireconomy.media/cc/fx_calendar.json", timeout=5)
            if response.status_code == 200: self.cache = response.json(); self.last_fetch = datetime.utcnow()
        except: pass
    def is_safe_to_trade(self, symbol: str) -> bool:
        if not self.cache: self.fetch_calendar()
        now = datetime.utcnow()
        if self.last_fetch and (now - self.last_fetch).total_seconds() > 3600: self.fetch_calendar()
        currency = symbol[:3]
        for event in self.cache:
            if event.get('country') == currency and event.get('impact') == 'High':
                try:
                    event_time = datetime.strptime(event['date'], "%Y-%m-%dT%H:%M:%S%z").replace(tzinfo=None)
                    if abs((event_time - now).total_seconds()) < 1800: return False
                except: continue
        return True
