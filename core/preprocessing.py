import os
import pickle
import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler

# ==================================================
# Load Dataset
# ==================================================
def load_data(path):
    df = pd.read_csv(path)
    return df

# ==================================================
# Handle Missing Values
# ==================================================
def handle_missing_values(df):
    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = df[col].fillna(df[col].mode()[0])
        else:
            df[col] = df[col].fillna(df[col].median())
    return df

# ==================================================
# Encode Categorical Features
# ==================================================
def encode_features(df):
    encoders = {}
    categorical_cols = ["City", "Cuisines"]

    for col in categorical_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        encoders[col] = le

    return df, encoders

# ==================================================
# Scale Numerical Features
# ==================================================
def scale_features(df):
    scaler = StandardScaler()

    numerical_cols = [
        "Average Cost for two",
        "Votes",
        "Latitude",
        "Longitude",
    ]

    df[numerical_cols] = scaler.fit_transform(df[numerical_cols])

    return df, scaler

# ==================================================
# Save Encoders and Scaler
# ==================================================
def save_objects(encoders, scaler):
    os.makedirs("models", exist_ok=True)

    with open("models/encoders.pkl", "wb") as f:
        pickle.dump(encoders, f)

    with open("models/scaler.pkl", "wb") as f:
        pickle.dump(scaler, f)

# ==================================================
# Complete Preprocessing Pipeline
# ==================================================
def preprocess_pipeline(input_path, output_path):
    print("Loading dataset...")
    df = load_data(input_path)

    print("Handling missing values...")
    df = handle_missing_values(df)

    print("Encoding categorical features...")
    df, encoders = encode_features(df)

    print("Scaling numerical features...")
    df, scaler = scale_features(df)

    print("Saving cleaned dataset...")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)

    print("Saving encoders and scaler...")
    save_objects(encoders, scaler)

    print("Preprocessing completed successfully!")

    return df

# ==================================================
# Run Once (ONLY ONCE)
# ==================================================
if __name__ == "__main__":
    preprocess_pipeline(
        input_path="data/raw/dataset.csv",
        output_path="data/processed/cleaned_data.csv",
    )
