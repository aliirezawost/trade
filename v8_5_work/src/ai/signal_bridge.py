from typing import Dict
class AISignalBridge:
    def __init__(self, ensemble):
        self.ensemble=ensemble
    def evaluate(self,X):
        try:
            prob=float(self.ensemble.predict(X))
        except Exception:
            prob=0.5
        direction='BUY' if prob>=0.55 else 'SELL' if prob<=0.45 else 'WAIT'
        return {'probability':round(prob*100,2),'direction':direction}
