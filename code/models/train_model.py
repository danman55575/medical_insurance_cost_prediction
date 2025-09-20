import pandas as pd
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import root_mean_squared_error, r2_score
import skops.io as sio

TRAIN_DATA_PATH = "data/train.csv"
TEST_DATA_PATH = "data/test.csv"
MODEL_PATH = "models/model.skops"

def train() -> RandomForestRegressor:
    train_df = pd.read_csv(TRAIN_DATA_PATH)

    X_train = train_df.drop(['charges'], axis=1)
    y_train = train_df['charges']

    model = GradientBoostingRegressor(n_estimators=80)

    model.fit(X_train, y_train)

    return model

def test(model: RandomForestRegressor):
    test_df = pd.read_csv(TEST_DATA_PATH)

    X_test = test_df.drop(['charges'], axis=1)
    y_test = test_df['charges']

    y_pred = model.predict(X_test)

    mse = root_mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print(f"Root mean squared error: {mse} | R2 score: {r2}")

if __name__ == "__main__":
    model = train()
    test(model)
    sio.dump(model, MODEL_PATH)
