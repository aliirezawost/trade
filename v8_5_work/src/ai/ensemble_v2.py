import numpy as np
from joblib import dump,load
from .models.xgb_model import XGBSignalModel
from .models.lgbm_model import LGBMSignalModel
from .models.cat_model import CatSignalModel

class EnsembleAI:
    def __init__(self):
        self.models={'xgb':XGBSignalModel(),'lgbm':LGBMSignalModel(),'cat':CatSignalModel()}
        self.weights={'xgb':.333,'lgbm':.333,'cat':.333}
    def train(self,X,y):
        for m in self.models.values():m.fit(X,y)
        return self
    def predict(self,X):
        vals={}
        for k,m in self.models.items(): vals[k]=float(m.predict_proba(X)[:,1][-1])
        return sum(vals[k]*self.weights[k] for k in vals)
    def update_weights(self,performance):
        s=sum(max(v,0.01) for v in performance.values())
        self.weights={k:max(v,0.01)/s for k,v in performance.items()}
    def save(self,path):dump(self,path)
    @staticmethod
    def load(path):return load(path)
