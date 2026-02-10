import pandas as pd
from pathlib import Path

# ==================================================
# Base Directory (RESTAURANT-INTELLIGENT-SYSTEM)
# ==================================================
BASE_DIR = Path(__file__).parent.parent

# ==================================================
# Load RAW data (NOT scaled)
# ==================================================
def load_raw_data(path=None):
    if path is None:
        path = BASE_DIR / "data" / "raw" / "dataset.csv"

    return pd.read_csv(path)

# ==================================================
# Recommendation Function
# ==================================================
def recommend_restaurants(
    city: str,
    cuisine: str,
    max_cost: float,
    min_rating: float = 2.5,
    top_n: int = 5,
):
    df = load_raw_data()

    # ----------------------------
    # Basic cleaning
    # ----------------------------
    df["City"] = df["City"].fillna("")
    df["Cuisines"] = df["Cuisines"].fillna("")
    df["Aggregate rating"] = df["Aggregate rating"].fillna(0)
    df["Average Cost for two"] = df["Average Cost for two"].fillna(0)
    df["Votes"] = df["Votes"].fillna(0)

    # ----------------------------
    # Filter
    # ----------------------------
    filtered_df = df[
        (df["City"].str.contains(city, case=False))
        & (df["Cuisines"].str.contains(cuisine, case=False))
        & (df["Average Cost for two"] <= max_cost)
        & (df["Aggregate rating"] >= min_rating)
    ]

    if filtered_df.empty:
        return []

    # ----------------------------
    # Sort by rating + popularity
    # ----------------------------
    filtered_df = filtered_df.sort_values(
        by=["Aggregate rating", "Votes"],
        ascending=False,
    )

    # ----------------------------
    # Final output
    # ----------------------------
    result = (
        filtered_df.head(top_n)[
            [
                "Restaurant Name",
                "City",
                "Cuisines",
                "Aggregate rating",
                "Average Cost for two",
                "Votes",
            ]
        ]
        .to_dict(orient="records")
    )

    return result

# ==================================================
# Local Test
# ==================================================
if __name__ == "__main__":
    output = recommend_restaurants(
        city="Delhi",
        cuisine="North Indian",
        max_cost=1000,
        min_rating=3.0,
        top_n=5,
    )

    print("Recommended Restaurants:")
    for r in output:
        print(r)

