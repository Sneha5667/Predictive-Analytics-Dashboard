
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
import numpy as np

def train_linear_regression(df, target):
    X = np.arange(len(df)).reshape(-1, 1)
    y = df[target].values

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = LinearRegression()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    score = r2_score(y_test, predictions)

    return model, X_test, y_test, predictions, score

def forecast_future(model, current_length, future_steps):
    future_X = np.arange(current_length, current_length + future_steps).reshape(-1, 1)
    return model.predict(future_X)
