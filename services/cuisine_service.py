import os
import pickle
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# ==================================================
# Load RAW data (for cuisine strings)
# ==================================================
def load_raw_data(path="data/raw/dataset.csv"):
    return pd.read_csv(path)

# ==================================================
# Load CLEANED data (for numeric features)
# ==================================================
def load_cleaned_data(path="data/processed/cleaned_data.csv"):
    return pd.read_csv(path)

# ==================================================
# Simplify cuisines to STRING labels
# ==================================================
def prepare_cuisine_labels(raw_df, top_n=10):
    raw_df["Primary_Cuisine"] = (
        raw_df["Cuisines"]
        .astype(str)
        .str.split(",")
        .str[0]
    )

    top_cuisines = (
        raw_df["Primary_Cuisine"]
        .value_counts()
        .nlargest(top_n)
        .index
    )

    raw_df["Primary_Cuisine"] = raw_df["Primary_Cuisine"].apply(
        lambda x: x if x in top_cuisines else "Other"
    )

    return raw_df["Primary_Cuisine"]

# ==================================================
# Train Cuisine Classification Model (CORRECT)
# ==================================================
def train_cuisine_model():
    print("Loading raw and cleaned datasets...")

    raw_df = load_raw_data()
    clean_df = load_cleaned_data()

    print("Preparing cuisine labels...")
    y = prepare_cuisine_labels(raw_df)

    X = clean_df[
        [
            "Average Cost for two",
            "Votes",
            "City",
            "Price range",
        ]
    ]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )

    print("Training Logistic Regression...")
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)

    print("Evaluating model...")
    y_pred = model.predict(X_test)

    print("\nCuisine Classification Performance")
    print("---------------------------------")
    print("Accuracy:", accuracy_score(y_test, y_pred))
    print(classification_report(y_test, y_pred))

    return model

# ==================================================
# Save model
# ==================================================
def save_model(model):
    os.makedirs("models", exist_ok=True)

    with open("models/cuisine_model.pkl", "wb") as f:
        pickle.dump(model, f)

    print("Model saved at models/cuisine_model.pkl")

print("Cuisine service file started...")

# ==================================================
# RUN TRAINING
# ==================================================
model = train_cuisine_model()
save_model(model)

print("Cuisine classification training completed successfully!")

