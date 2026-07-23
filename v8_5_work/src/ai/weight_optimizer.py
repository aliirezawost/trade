import numpy as np

def optimize_weights(results):
    total=sum(results.values()) or 1
    return {k:v/total for k,v in results.items()}
