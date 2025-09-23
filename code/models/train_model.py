import pandas as pd
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import root_mean_squared_error, r2_score
import skops.io as sio
import mlflow

TRAIN_DATA_PATH = "data/processed/train.csv"
TEST_DATA_PATH = "data/processed/test.csv"
MODEL_PATH = "models/model.skops"

def train_and_save() -> None:
    train_df = pd.read_csv(TRAIN_DATA_PATH)
    test_df = pd.read_csv(TEST_DATA_PATH)

    X_train = train_df.drop(['charges'], axis=1)
    y_train = train_df['charges']
    X_test = test_df.drop(['charges'], axis=1)
    y_test = test_df['charges']

    model = GradientBoostingRegressor(n_estimators=80)

    mlflow.set_experiment("model_training")
    with mlflow.start_run():
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        rmse = root_mean_squared_error(y_test, preds)
        r2 = r2_score(y_test, preds)
        input_example = X_test.iloc[:5].to_numpy()
        mlflow.log_metrics({
            "rmse": rmse,
            "r2-score": r2
        })
        mlflow.sklearn.log_model(model, name="gradient boosting regressor", input_example=input_example)

    sio.dump(model, MODEL_PATH)
    print(f"Model saved to {MODEL_PATH}, rmse={rmse:.3f}, r2-score={r2:.3f}")

if __name__ == "__main__":
    train_and_save()
