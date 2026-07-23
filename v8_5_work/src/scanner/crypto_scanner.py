from src.data.universe import CRYPTO_UNIVERSE
class CryptoScanner:
    def __init__(self,data_manager,signal_engine):
        self.data_manager=data_manager
        self.signal_engine=signal_engine
    def scan(self,symbols=None):
        symbols=symbols or CRYPTO_UNIVERSE
        results=[]
        for s in symbols:
            try:
                signal=self.signal_engine.generate(s,'crypto','1h')
                if signal and signal.get('direction')!='WAIT':
                    results.append(signal)
            except Exception:
                continue
        return sorted(results,key=lambda x:x.get('confidence',0),reverse=True)
