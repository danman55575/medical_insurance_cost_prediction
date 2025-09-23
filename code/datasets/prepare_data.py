import pandas as pd
from sklearn.model_selection import train_test_split

RAW_DATA_PATH = "data/raw/raw.csv"
TRAIN_DATA_PATH = "data/processed/train.csv"
TEST_DATA_PATH = "data/processed/test.csv"

def preprocess_and_split():
    df = pd.read_csv(RAW_DATA_PATH)

    df = df.dropna()
    df = pd.get_dummies(df, drop_first=True, dtype='uint8')

    X = df.drop(['charges'], axis=1)
    y = df['charges']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    pd.concat([X_train, y_train], axis=1).to_csv(TRAIN_DATA_PATH, index=False)
    pd.concat([X_test, y_test], axis=1).to_csv(TEST_DATA_PATH, index=False)

if __name__ == "__main__":
    preprocess_and_split()
