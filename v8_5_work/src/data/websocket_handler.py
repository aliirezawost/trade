import websocket
import json
import threading
from typing import Callable, Optional
from src.core.logger import logger

class WebSocketManager:
    def __init__(self, on_message_callback: Callable[[dict], None]):
        self.ws: Optional[websocket.WebSocketApp] = None
        self.on_message_callback = on_message_callback
        self.thread: Optional[threading.Thread] = None

    def _on_message(self, ws, message):
        try: self.on_message_callback(json.loads(message))
        except Exception as e: logger.error(f"WS Error: {e}")

    def _on_error(self, ws, error): logger.error(f"WebSocket Error: {error}")
    def _on_close(self, ws, *args): logger.info("WebSocket Closed")
    def _on_open(self, ws): logger.info("WebSocket Connected")

    def connect_binance(self, symbol: str, interval: str):
        symbol = symbol.lower().replace("/", "")
        url = f"wss://stream.binance.com:9443/ws/{symbol}@kline_{interval}"
        self.ws = websocket.WebSocketApp(url, on_open=self._on_open, on_message=self._on_message, on_error=self._on_error, on_close=self._on_close)
        self.thread = threading.Thread(target=self.ws.run_forever, daemon=True)
        self.thread.start()

    def disconnect(self):
        if self.ws: self.ws.close()
