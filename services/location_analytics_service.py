import pandas as pd
from pathlib import Path

# ==================================================
# Base Directory (RESTAURANT-INTELLIGENT-SYSTEM)
# ==================================================
BASE_DIR = Path(__file__).parent.parent

# ==================================================
# Load raw dataset
# ==================================================
def load_raw_data(path=None):
    if path is None:
        path = BASE_DIR / "data" / "raw" / "dataset.csv"

    return pd.read_csv(path)

# ==================================================
# City-wise Analytics
# ==================================================
def get_city_analytics(top_n=10):
    df = load_raw_data()

    # ----------------------------
    # Basic cleaning
    # ----------------------------
    df["Aggregate rating"] = df["Aggregate rating"].fillna(0)
    df["Average Cost for two"] = df["Average Cost for two"].fillna(0)
    df["Votes"] = df["Votes"].fillna(0)

    # ----------------------------
    # Group by City
    # ----------------------------
    city_stats = (
        df.groupby("City")
        .agg(
            restaurant_count=("Restaurant ID", "count"),
            avg_rating=("Aggregate rating", "mean"),
            avg_cost_for_two=("Average Cost for two", "mean"),
            avg_votes=("Votes", "mean"),
        )
        .reset_index()
    )

    # ----------------------------
    # Sort by number of restaurants
    # ----------------------------
    city_stats = city_stats.sort_values(
        by="restaurant_count",
        ascending=False,
    )

    # ----------------------------
    # Round values for clean output
    # ----------------------------
    city_stats["avg_rating"] = city_stats["avg_rating"].round(2)
    city_stats["avg_cost_for_two"] = city_stats["avg_cost_for_two"].round(2)
    city_stats["avg_votes"] = city_stats["avg_votes"].round(2)

    return city_stats.head(top_n).to_dict(orient="records")

# ==================================================
# Local test
# ==================================================
if __name__ == "__main__":
    results = get_city_analytics(top_n=5)

    print("City-wise Analytics:")
    for r in results:
        print(r)