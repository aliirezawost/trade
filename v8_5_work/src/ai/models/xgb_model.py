import xgboost as xgb

class XGBSignalModel:
    def __init__(self):
        self.model = xgb.XGBClassifier(n_estimators=200, max_depth=5, learning_rate=0.05)
    def fit(self,X,y):
        self.model.fit(X,y); return self
    def predict_proba(self,X):
        return self.model.predict_proba(X)
