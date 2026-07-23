
import os, joblib, numpy as np, pandas as pd
from sklearn.ensemble import VotingClassifier
import xgboost as xgb
import lightgbm as lgb
from src.core.logger import logger

class AISignalEngine:
    def __init__(self):
        self.models={}
        self.path="models"
        os.makedirs(self.path,exist_ok=True)
        self._load()

    def _load(self):
        for n in ["xgb","lgb"]:
            p=f"{self.path}/{n}.joblib"
            if os.path.exists(p):
                try:self.models[n]=joblib.load(p)
                except:pass

    def features(self,df):
        x=pd.DataFrame(index=df.index)
        for c in ["open","high","low","close","volume"]:
            x[c]=df[c]
        x["ret"]=df.close.pct_change()
        x["ema20"]=df.close.ewm(span=20).mean()
        x["ema50"]=df.close.ewm(span=50).mean()
        x["vol"]=df.close.rolling(20).std()
        x["range"]=(df.high-df.low)/df.close
        return x.replace([np.inf,-np.inf],np.nan).fillna(0)

    def predict(self,df):
        X=self.features(df)
        row=X.iloc[-1:].values
        probs=[]
        for m in self.models.values():
            try: probs.append(m.predict_proba(row)[0][1])
            except: pass
        if probs:
            p=float(np.mean(probs))
        else:
            # fallback deterministic until trained
            p=float(0.5 + np.tanh(df.close.iloc[-1]-df.close.iloc[-20])/2/10)
        return {
            "buy_probability":round(p*100,2),
            "sell_probability":round((1-p)*100,2),
            "signal":"BUY" if p>.58 else ("SELL" if p<.42 else "WAIT")
        }

    def train(self,df):
        X=self.features(df)
        y=(df.close.shift(-5)>df.close).astype(int)
        X,y=X.iloc[:-5],y.iloc[:-5]
        for name,m in {
            "xgb":xgb.XGBClassifier(n_estimators=200,max_depth=5),
            "lgb":lgb.LGBMClassifier(n_estimators=200)
        }.items():
            m.fit(X,y)
            joblib.dump(m,f"{self.path}/{name}.joblib")
        self._load()
