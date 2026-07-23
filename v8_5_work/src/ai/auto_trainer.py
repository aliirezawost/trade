import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from xgboost import XGBClassifier

class AutoTrainer:
    def __init__(self, model_path='models/signal_model.pkl'):
        self.model_path=model_path
        os.makedirs(os.path.dirname(model_path), exist_ok=True)

    def build_features(self, df):
        x=df.copy()
        x['ret']=x['close'].pct_change()
        x['ema20']=x['close'].ewm(span=20).mean()
        x['ema50']=x['close'].ewm(span=50).mean()
        x['volatility']=x['ret'].rolling(20).std()
        x['target']=(x['close'].shift(-5)>x['close']).astype(int)
        return x.dropna()

    def train(self, df):
        data=self.build_features(df)
        features=['open','high','low','close','volume','ret','ema20','ema50','volatility']
        X=data[features]; y=data['target']
        X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=.2,shuffle=False)
        model=XGBClassifier(n_estimators=200,max_depth=5,learning_rate=.05)
        model.fit(X_train,y_train)
        joblib.dump(model,self.model_path)
        return {'accuracy':accuracy_score(y_test,model.predict(X_test)),'model':self.model_path}
