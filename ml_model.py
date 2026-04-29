import pandas as pd
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.linear_model import LogisticRegression

class AIModels:
    def __init__(self):
        data = pd.read_csv("data.csv")

        X = data[['moisture','weight','impurity']]
        y_quality = data['quality']
        y_price = data['price']

        self.q_model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.p_model = RandomForestRegressor(n_estimators=100, random_state=42)

        self.q_model.fit(X, y_quality)
        self.p_model.fit(X, y_price)

        # Wastage model (simple)
        self.w_model = LogisticRegression()
        self.w_model.fit([[12,10],[20,30],[15,20],[25,40]],[0,1,0,1])

    def predict_all(self, m, w, i, days):
        X = [[m, w, i]]

        quality = self.q_model.predict(X)[0]
        price = int(self.p_model.predict(X)[0])
        wastage = self.w_model.predict([[m, days]])[0]

        return quality, price, wastage