"""Fast Food Dataset - Exploratory Data Analysis & 10-Question Answers.

Reads:  ../ORIGINAL-DATASET/fastfood.csv
Output: Prints dataset overview and complete answers to all 10 PDF questions.
"""

from pathlib import Path
import numpy as np
import pandas as pd


# ---------------------------------------------------------------------------
# Paths & display setup
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR.parent / "ORIGINAL-DATASET" / "fastfood.csv"

pd.set_option("display.max_columns", 20)
pd.set_option("display.width", 140)
pd.set_option("display.max_colwidth", 55)


def min_max_norm(series: pd.Series) -> pd.Series:
    """Scale a numeric Series to [0, 1]. Returns 0 if constant."""
    s_min, s_max = series.min(), series.max()
    if pd.isna(s_min) or pd.isna(s_max) or s_max == s_min:
        return pd.Series(0.0, index=series.index)
    return (series - s_min) / (s_max - s_min)


def print_section(title: str) -> None:
    line = "=" * 80
    print(f"\n{line}\n{title}\n{line}")


def run_analysis() -> None:
    df = pd.read_csv(DATA_PATH)

    # -----------------------------------------------------------------------
    # 0. Dataset Overview & Data Quality Check
    # -----------------------------------------------------------------------
    print_section("DATASET OVERVIEW & DATA QUALITY CHECK")
    print(f"Dataset path: {DATA_PATH}")
    print(f"Shape: {df.shape[0]} rows x {df.shape[1]} columns")

    print("\nMissing Values per Column:")
    missing = df.isna().sum()
    missing_pct = (missing / len(df) * 100).round(1)
    missing_df = pd.DataFrame({"missing_count": missing, "missing_pct": missing_pct})
    print(missing_df[missing_df["missing_count"] > 0].to_string())

    dup_count = df.duplicated().sum()
    print(f"\nExact duplicate rows: {dup_count}")
    if dup_count > 0:
        print(df[df.duplicated(keep=False)][["restaurant", "item", "calories"]].to_string())

    print("\nSummary Statistics (Numeric Columns):")
    print(df.describe().round(2).to_string())

    # -----------------------------------------------------------------------
    # Q1. Which restaurant has the highest number of food items?
    # -----------------------------------------------------------------------
    print_section("Q1. Restaurant with the Highest Number of Food Items")
    item_counts = df["restaurant"].value_counts().rename_axis("restaurant").reset_index(name="item_count")
    item_counts["pct_of_dataset"] = (item_counts["item_count"] / len(df) * 100).round(1)
    print(item_counts.to_string(index=False))
    top_rest = item_counts.iloc[0]
    print(
        f"\nAnswer: {top_rest['restaurant']} has the highest number of food items "
        f"({top_rest['item_count']} items, {top_rest['pct_of_dataset']}% of the dataset)."
    )

    # -----------------------------------------------------------------------
    # Q2. Which food items have the highest calories? (Top 10)
    # -----------------------------------------------------------------------
    print_section("Q2. Top 10 Food Items with the Highest Calories")
    top10_cal = (
        df.sort_values("calories", ascending=False)
        [["restaurant", "item", "calories", "total_fat", "sodium", "protein"]]
        .head(10)
        .reset_index(drop=True)
    )
    top10_cal.index += 1
    print(top10_cal.to_string())
    print(
        f"\nAnswer: The highest-calorie item is '{top10_cal.iloc[0]['item']}' from "
        f"{top10_cal.iloc[0]['restaurant']} with {top10_cal.iloc[0]['calories']} calories."
    )

    # -----------------------------------------------------------------------
    # Q3. Average calorie count of food items for each restaurant
    # -----------------------------------------------------------------------
    print_section("Q3. Average Calorie Count by Restaurant")
    avg_cal = (
        df.groupby("restaurant", as_index=False)["calories"]
        .agg(avg_calories="mean", median_calories="median", min_calories="min", max_calories="max")
        .sort_values("avg_calories", ascending=False)
        .reset_index(drop=True)
    )
    avg_cal["avg_calories"] = avg_cal["avg_calories"].round(2)
    print(avg_cal.to_string(index=False))

    # -----------------------------------------------------------------------
    # Q4. Which restaurant offers food items with the highest average protein?
    # -----------------------------------------------------------------------
    print_section("Q4. Restaurant with the Highest Average Protein Content")
    avg_prot = (
        df.groupby("restaurant", as_index=False)["protein"]
        .agg(avg_protein="mean", median_protein="median", max_protein="max", valid_items="count")
        .sort_values("avg_protein", ascending=False)
        .reset_index(drop=True)
    )
    avg_prot["avg_protein"] = avg_prot["avg_protein"].round(2)
    print(avg_prot.to_string(index=False))
    print(
        f"\nAnswer: {avg_prot.iloc[0]['restaurant']} offers the highest average protein content "
        f"({avg_prot.iloc[0]['avg_protein']} g per item)."
    )

    # -----------------------------------------------------------------------
    # Q5. Restaurant with highest and lowest average total fat
    # -----------------------------------------------------------------------
    print_section("Q5. Average Total Fat by Restaurant (Highest & Lowest)")
    avg_fat = (
        df.groupby("restaurant", as_index=False)["total_fat"]
        .agg(avg_total_fat="mean", median_total_fat="median", max_total_fat="max")
        .sort_values("avg_total_fat", ascending=False)
        .reset_index(drop=True)
    )
    avg_fat["avg_total_fat"] = avg_fat["avg_total_fat"].round(2)
    print(avg_fat.to_string(index=False))
    print(
        f"\nAnswer: Highest average total fat = {avg_fat.iloc[0]['restaurant']} "
        f"({avg_fat.iloc[0]['avg_total_fat']} g). "
        f"Lowest average total fat = {avg_fat.iloc[-1]['restaurant']} "
        f"({avg_fat.iloc[-1]['avg_total_fat']} g)."
    )

    # -----------------------------------------------------------------------
    # Q6. Food items with the highest sugar and their calories
    # -----------------------------------------------------------------------
    print_section("Q6. Top 10 Food Items with the Highest Sugar (and Their Calories)")
    top10_sugar = (
        df.sort_values(["sugar", "calories"], ascending=[False, False])
        [["restaurant", "item", "sugar", "calories", "total_carb"]]
        .head(10)
        .reset_index(drop=True)
    )
    top10_sugar.index += 1
    print(top10_sugar.to_string())
    print(
        f"\nAnswer: The highest-sugar item is '{top10_sugar.iloc[0]['item']}' from "
        f"{top10_sugar.iloc[0]['restaurant']} with {top10_sugar.iloc[0]['sugar']} g sugar "
        f"and {top10_sugar.iloc[0]['calories']} calories."
    )

    # -----------------------------------------------------------------------
    # Q7. How food item type (salad or other) affects avg calories, fat, carbs, protein
    # -----------------------------------------------------------------------
    print_section("Q7. Effect of Food Item Type (Salad vs Other)")
    print("Value counts in the dataset's 'salad' column:")
    print(df["salad"].value_counts().to_string())
    print(
        "\nNOTE: Every row (515/515) in the 'salad' column is labeled 'Other'. "
        "Classifying instead by items whose name contains 'salad' (case-insensitive):"
    )

    df["item_type_by_name"] = np.where(
        df["item"].str.contains("salad", case=False, na=False), "Salad (by item name)", "Other"
    )
    type_summary = (
        df.groupby("item_type_by_name", as_index=False)
        .agg(
            item_count=("item", "count"),
            avg_calories=("calories", "mean"),
            avg_total_fat=("total_fat", "mean"),
            avg_total_carb=("total_carb", "mean"),
            avg_protein=("protein", "mean"),
        )
        .round(2)
    )
    print("\n" + type_summary.to_string(index=False))

    salads_row = type_summary[type_summary["item_type_by_name"] == "Salad (by item name)"].iloc[0]
    other_row = type_summary[type_summary["item_type_by_name"] == "Other"].iloc[0]
    print("\nDifference (Salad minus Other):")
    for col in ["avg_calories", "avg_total_fat", "avg_total_carb", "avg_protein"]:
        diff = salads_row[col] - other_row[col]
        pct = (diff / other_row[col] * 100) if other_row[col] else 0
        print(f"  {col}: {diff:+.2f} ({pct:+.1f}%)")

    # -----------------------------------------------------------------------
    # Q8. Best combination of low calories and high protein
    # -----------------------------------------------------------------------
    print_section("Q8. Best Combination of Low Calories and High Protein")
    q8 = (
        df.groupby("restaurant", as_index=False)
        .agg(
            item_count=("item", "count"),
            avg_calories=("calories", "mean"),
            avg_protein=("protein", "mean"),
            avg_total_fat=("total_fat", "mean"),
            avg_sodium=("sodium", "mean"),
        )
    )
    q8["protein_per_100_cal"] = (q8["avg_protein"] / q8["avg_calories"]) * 100
    q8["cal_per_g_protein"] = q8["avg_calories"] / q8["avg_protein"]
    q8 = q8.sort_values("protein_per_100_cal", ascending=False).round(2).reset_index(drop=True)
    print(q8.to_string(index=False))
    print(
        f"\nAnswer: {q8.iloc[0]['restaurant']} offers the best low-calorie, high-protein "
        f"combination with {q8.iloc[0]['protein_per_100_cal']} g protein per 100 calories "
        f"({q8.iloc[0]['cal_per_g_protein']} cal per g protein; avg {q8.iloc[0]['avg_calories']} cal, "
        f"{q8.iloc[0]['avg_protein']} g protein)."
    )

    # -----------------------------------------------------------------------
    # Q9. 10 least healthy food items using a Health Risk Score
    # -----------------------------------------------------------------------
    print_section("Q9. Top 10 Least Healthy Food Items (Health Risk Score)")
    risk_cols = ["calories", "total_fat", "sat_fat", "trans_fat", "cholesterol", "sodium"]
    print(
        "Methodology: Equal-weighted Min-Max normalized score (0-100 scale) across:\n"
        f"  {', '.join(risk_cols)}\n"
        "Higher score = higher health risk (less healthy)."
    )
    df_risk = df.copy()
    norm_risk = pd.DataFrame({c: min_max_norm(df_risk[c]) for c in risk_cols})
    df_risk["health_risk_score"] = (norm_risk.mean(axis=1) * 100).round(2)

    top10_risk = (
        df_risk.sort_values("health_risk_score", ascending=False)
        [["restaurant", "item", "health_risk_score"] + risk_cols]
        .head(10)
        .reset_index(drop=True)
    )
    top10_risk.index += 1
    print("\n" + top10_risk.to_string())

    # -----------------------------------------------------------------------
    # Q10. Nutritional profiles & healthiest overall restaurant menu
    # -----------------------------------------------------------------------
    print_section("Q10. Nutritional Profiles & Healthiest Overall Restaurant Menu")
    bad_cols = ["calories", "total_fat", "sugar", "sodium"]
    good_cols = ["fiber", "protein", "vit_a", "vit_c", "calcium"]

    vit_cov = (
        df.groupby("restaurant")[["vit_a", "vit_c", "calcium"]]
        .apply(lambda g: g.notna().mean() * 100)
        .round(1)
    )
    print("Vitamin & Calcium Data Coverage (% non-null items per restaurant):")
    print(vit_cov.to_string())

    print(
        "\nScoring Methodology (0-100 scale, higher = healthier):\n"
        "  Each restaurant's average value for each nutrient is Min-Max normalized (0 to 1):\n"
        "    - Negative factors (lower is better, score = 1 - norm): calories (15%), total_fat (15%), sugar (10%), sodium (15%)\n"
        "    - Positive factors (higher is better, score = norm):    fiber (15%), protein (15%), vitamins avg* (15%)\n"
        "  *vitamins avg = average of normalized vit_a, vit_c, and calcium across available records.\n"
        "  Because some restaurants (e.g., Burger King at 0%, Taco Bell at 22.6%, Arbys at 45.5%) have missing\n"
        "  vitamin records, we also report a sensitivity score EXCLUDING vitamins so the ranking is fair."
    )

    profile = df.groupby("restaurant", as_index=False)[bad_cols + good_cols].mean().round(2)
    print("\nAverage Nutritional Profile by Restaurant:")
    print(profile.to_string(index=False))

    scores = pd.DataFrame({"restaurant": profile["restaurant"]})
    scores["s_calories"] = 1 - min_max_norm(profile["calories"])
    scores["s_total_fat"] = 1 - min_max_norm(profile["total_fat"])
    scores["s_sugar"] = 1 - min_max_norm(profile["sugar"])
    scores["s_sodium"] = 1 - min_max_norm(profile["sodium"])
    scores["s_fiber"] = min_max_norm(profile["fiber"])
    scores["s_protein"] = min_max_norm(profile["protein"])

    vit_norm = pd.DataFrame({
        c: min_max_norm(profile[c].fillna(profile[c].median()))
        for c in ["vit_a", "vit_c", "calcium"]
    })
    scores["s_vitamins"] = vit_norm.mean(axis=1)

    scores["overall_health_score"] = (
        0.15 * scores["s_calories"]
        + 0.15 * scores["s_total_fat"]
        + 0.10 * scores["s_sugar"]
        + 0.15 * scores["s_sodium"]
        + 0.15 * scores["s_fiber"]
        + 0.15 * scores["s_protein"]
        + 0.15 * scores["s_vitamins"]
    ) * 100

    scores["score_no_vitamins"] = (
        (0.15 / 0.85) * scores["s_calories"]
        + (0.15 / 0.85) * scores["s_total_fat"]
        + (0.10 / 0.85) * scores["s_sugar"]
        + (0.15 / 0.85) * scores["s_sodium"]
        + (0.15 / 0.85) * scores["s_fiber"]
        + (0.15 / 0.85) * scores["s_protein"]
    ) * 100

    scores = scores.sort_values("overall_health_score", ascending=False).round(2).reset_index(drop=True)
    scores.index += 1
    print("\nHealthiness Score Ranking (Full Score vs Sensitivity Score without Vitamins):")
    print(scores[["restaurant", "overall_health_score", "score_no_vitamins"]].to_string())

    print(
        f"\nAnswer: {scores.iloc[0]['restaurant']} ranks #1 for healthiest overall menu "
        f"(Score: {scores.iloc[0]['overall_health_score']:.2f}/100; without vitamins: "
        f"{scores.iloc[0]['score_no_vitamins']:.2f}/100)."
    )


if __name__ == "__main__":
    run_analysis()
