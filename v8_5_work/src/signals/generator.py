import pandas as pd
from typing import Dict, Optional
from src.data.manager import data_manager
from src.analysis.indicators import TechnicalIndicators
from src.analysis.smc import SmartMoneyConcepts
from src.analysis.multi_timeframe import MultiTimeframeAnalyzer
from src.ai.feature_engineering import FeatureEngineer
from src.ai.ensemble_v2 import EnsembleAI
from src.ai.signal_bridge import AISignalBridge
from src.signals.scoring import SignalScorer
from src.news.calendar import NewsFilter
from src.core.config import settings
from src.price_action.patterns import PriceAction

class SignalGenerator:
    def __init__(self):
        self.smc=SmartMoneyConcepts(); self.mtf=MultiTimeframeAnalyzer()
        self.ai=EnsembleAI(); self.ai_bridge=AISignalBridge(self.ai)
        self.scorer=SignalScorer(); self.news=NewsFilter(); self.pa=PriceAction()

    def generate(self,symbol,market_type,timeframe)->Optional[Dict]:
        df=data_manager.get_data(symbol,timeframe,market_type,800)
        if df is None or df.empty:return None
        df=TechnicalIndicators.add_all_indicators(df)
        ind=TechnicalIndicators.get_indicator_summary(df)
        smc=self.smc.analyze(df)
        pa=self.pa.analyze(df)
        X,_=FeatureEngineer.create_features(df)
        ai=self.ai_bridge.evaluate(X)
        ai_prob=float(ai.get('probability',50))/100
        mtf=self.mtf.analyze(symbol,market_type,timeframe)
        news=self.news.is_safe_to_trade(symbol)

        smc_score=0
        smc_score += 12 if smc.get('order_blocks') else 0
        smc_score += 10 if smc.get('fvgs') else 0
        smc_score += 12 if smc.get('liquidity_sweeps') else 0
        tech_score=0
        tech_score += 5 if ind.get('macd_hist',0)>0 else 0
        tech_score += 5 if 40<ind.get('rsi',50)<60 else 0
        final=min(100,(ai_prob*40)+(smc_score)+(tech_score)+(20 if news else 0))

        direction=ai.get('direction','WAIT')
        if direction=='WAIT':
            direction='BUY' if ai_prob>0.55 else 'SELL' if ai_prob<0.45 else 'WAIT'
        price=float(df.close.iloc[-1]); atr=float(ind.get('atr',price*0.01))
        if direction=='WAIT':
            return {'symbol':symbol,'direction':'WAIT','entry':price,'confidence':final,'reason':'No high quality setup'}
        ob=smc.get('order_blocks',[])
        entry=float(ob[-1].get('entry',price)) if ob and isinstance(ob[-1],dict) else price
        if direction=='BUY':
            sl=entry-atr*2; tps=[entry+atr*2,entry+atr*4,entry+atr*6]
        else:
            sl=entry+atr*2; tps=[entry-atr*2,entry-atr*4,entry-atr*6]
        return {'symbol':symbol,'direction':direction,'entry':entry,'stop_loss':sl,'take_profit_1':tps[0],'take_profit_2':tps[1],'take_profit_3':tps[2],'confidence':round(final,2),'ai':ai,'smc':smc,'price_action':pa,'trend':mtf,'model_source':'XGB+LightGBM+CatBoost Ensemble'}
