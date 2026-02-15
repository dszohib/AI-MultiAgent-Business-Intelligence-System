import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

from preprocess import load_and_preprocess_data


MODEL_PATH = "models/bi_model.pkl"


def train_bi_model():
    df = load_and_preprocess_data("data/company_data.csv")

    X = df[
        [
            "department",
            "region",
            "expenses",
            "employee_satisfaction",
            "attrition_rate",
            "customer_growth",
            "support_tickets",
            "month",
            "year"
        ]
    ]

    y = df["profit"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(
        n_estimators=200,
        random_state=42
    )

    model.fit(X_train, y_train)

    os.makedirs("models", exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    print(f"✅ Model trained successfully and saved at: {MODEL_PATH}")


if __name__ == "__main__":
    train_bi_model()
