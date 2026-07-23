
def confidence_score(smc, price, indicators, ai):
    score=ai*100 if ai <=1 else ai
    score += 15 if smc.get("bullish_bias") or smc.get("bearish_bias") else 0
    score += 10 if price.get("bullish_engulfing") or price.get("bearish_engulfing") else 0
    score += 5 if indicators.get("adx",0)>20 else 0
    return max(0,min(100,round(score,2)))
