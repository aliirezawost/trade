import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import xgboost as xgb
import lightgbm as lgb
from catboost import CatBoostClassifier
import joblib
import os
from src.core.logger import logger

class ModelTrainer:
    def __init__(self):
        self.models = {
            'rf': RandomForestClassifier(n_estimators=50, random_state=42),
            'xgb': xgb.XGBClassifier(use_label_encoder=False, eval_metric='logloss'),
            'lgb': lgb.LGBMClassifier(),
            'cat': CatBoostClassifier(verbose=0)
        }
        self.dir = "models"
        if not os.path.exists(self.dir): os.makedirs(self.dir)

    def train_all(self, X: pd.DataFrame, y: pd.Series):
        for name, model in self.models.items():
            try: model.fit(X, y); joblib.dump(model, os.path.join(self.dir, f"{name}.joblib"))
            except Exception as e: logger.error(f"Train error {name}: {e}")

    def load_models(self):
        loaded = {}
        for name in self.models.keys():
            path = os.path.join(self.dir, f"{name}.joblib")
            if os.path.exists(path): loaded[name] = joblib.load(path)
        return loaded
