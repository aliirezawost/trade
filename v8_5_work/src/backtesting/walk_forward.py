import numpy as np

class WalkForwardOptimizer:
    def __init__(self, train_size=300, test_size=50):
        self.train_size=train_size
        self.test_size=test_size

    def evaluate(self, df, model, feature_builder):
        results=[]
        for start in range(0, len(df)-self.train_size-self.test_size, self.test_size):
            train=df.iloc[start:start+self.train_size]
            test=df.iloc[start+self.train_size:start+self.train_size+self.test_size]
            X_train,y_train=feature_builder(train)
            X_test,y_test=feature_builder(test)
            model.train(X_train,y_train)
            pred=model.predict(X_test)
            results.append(float(pred))
        return {
            'windows':len(results),
            'average_prediction':float(np.mean(results)) if results else 0
        }
