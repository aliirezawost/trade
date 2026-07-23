import pandas as pd
import numpy as np
from src.ai.models import ModelTrainer
from src.core.logger import logger

class EnsembleModel:
    def __init__(self):
        self.trainer = ModelTrainer()
        self.models = self.trainer.load_models()
        
    def predict_probability(self, X: pd.DataFrame) -> float:
        if not self.models: return 50.0
        probs = []
        for name, model in self.models.items():
            try: probs.append(model.predict_proba(X.iloc[-1:].values.reshape(1, -1))[0][1])
            except: pass
        return float(np.mean(probs) * 100) if probs else 50.0
