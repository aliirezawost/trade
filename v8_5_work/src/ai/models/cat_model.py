from catboost import CatBoostClassifier

class CatSignalModel:
    def __init__(self):
        self.model = CatBoostClassifier(iterations=300, verbose=False)
    def fit(self,X,y):
        self.model.fit(X,y); return self
    def predict_proba(self,X):
        return self.model.predict_proba(X)
