import lightgbm as lgb

class LGBMSignalModel:
    def __init__(self):
        self.model = lgb.LGBMClassifier(n_estimators=200, learning_rate=0.05)
    def fit(self,X,y):
        self.model.fit(X,y); return self
    def predict_proba(self,X):
        return self.model.predict_proba(X)
