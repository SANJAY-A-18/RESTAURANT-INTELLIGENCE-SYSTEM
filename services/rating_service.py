import os
import pickle
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# ==================================================
# Load cleaned data
# ==================================================
def load_cleaned_data(path):
    return pd.read_csv(path)

# ==================================================
# Train Rating Prediction Model
# ==================================================
def train_rating_model(data_path):
    df = load_cleaned_data(data_path)

    # ----------------------------
    # Select features and target
    # ----------------------------
    X = df[
        [
            "Average Cost for two",
            "Votes",
            "Price range",
            "City",
        ]
    ]
    y = df["Aggregate rating"]

    # ----------------------------
    # Train-test split
    # ----------------------------
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
    )

    # ----------------------------
    # Train model
    # ----------------------------
    model = LinearRegression()
    model.fit(X_train, y_train)

    # ----------------------------
    # Evaluate model
    # ----------------------------
    y_pred = model.predict(X_test)

    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print("Rating Model Performance")
    print("------------------------")
    print(f"Mean Squared Error : {mse:.4f}")
    print(f"R2 Score           : {r2:.4f}")

    return model

# ==================================================
# Save Model
# ==================================================
def save_model(model):
    os.makedirs("models", exist_ok=True)

    with open("models/rating_model.pkl", "wb") as f:
        pickle.dump(model, f)

# ==================================================
# Run Training Once
# ==================================================
if __name__ == "__main__":
    model = train_rating_model(
        data_path="data/processed/cleaned_data.csv",
    )

    save_model(model)

    print("Rating model saved successfully!")

