"""Fast Food Dataset - Visualisations for All 10 Questions.

Uses Seaborn and Matplotlib to generate 10 PNG charts (one per question)
from ../ORIGINAL-DATASET/fastfood.csv and saves them inside this folder.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ---------------------------------------------------------------------------
# Paths & global styling
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR.parent / "ORIGINAL-DATASET" / "fastfood.csv"

sns.set_theme(style="whitegrid", context="notebook", palette="deep")
plt.rcParams["figure.facecolor"] = "white"
plt.rcParams["axes.titleweight"] = "bold"


def min_max_norm(series: pd.Series) -> pd.Series:
    """Scale a numeric Series to [0, 1]. Returns 0 if constant."""
    s_min, s_max = series.min(), series.max()
    if pd.isna(s_min) or pd.isna(s_max) or s_max == s_min:
        return pd.Series(0.0, index=series.index)
    return (series - s_min) / (s_max - s_min)


def generate_all_charts() -> None:
    df = pd.read_csv(DATA_PATH)

    # -----------------------------------------------------------------------
    # Q1. Number of food items per restaurant
    # -----------------------------------------------------------------------
    q1 = (
        df["restaurant"]
        .value_counts()
        .rename_axis("restaurant")
        .reset_index(name="item_count")
    )
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    sns.barplot(data=q1, x="item_count", y="restaurant", hue="restaurant", legend=False, palette="viridis", ax=ax)
    ax.set_title("Q1: Number of Food Items by Restaurant", pad=12)
    ax.set_xlabel("Number of Food Items")
    ax.set_ylabel("Restaurant")
    for i, val in enumerate(q1["item_count"]):
        ax.text(val + 1.5, i, f"{val}", va="center", fontsize=9.5, fontweight="bold")
    ax.set_xlim(0, q1["item_count"].max() * 1.12)
    sns.despine(left=True, bottom=True)
    fig.tight_layout()
    fig.savefig(BASE_DIR / "q1_food_items_by_restaurant.png", dpi=150)
    plt.close(fig)

    # -----------------------------------------------------------------------
    # Q2. Top 10 highest-calorie food items
    # -----------------------------------------------------------------------
    q2 = df.sort_values("calories", ascending=False).head(10).copy()
    q2["label"] = q2["restaurant"] + " - " + q2["item"]
    fig, ax = plt.subplots(figsize=(11, 5.8))
    sns.barplot(data=q2, x="calories", y="label", hue="restaurant", dodge=False, palette="rocket", ax=ax)
    ax.set_title("Q2: Top 10 Food Items with the Highest Calories", pad=12)
    ax.set_xlabel("Calories (kcal)")
    ax.set_ylabel("")
    for i, val in enumerate(q2["calories"]):
        ax.text(val + 25, i, f"{val}", va="center", fontsize=9, fontweight="bold")
    ax.set_xlim(0, q2["calories"].max() * 1.12)
    ax.legend(title="Restaurant", bbox_to_anchor=(1.02, 1), loc="upper left")
    sns.despine(left=True, bottom=True)
    fig.tight_layout()
    fig.savefig(BASE_DIR / "q2_top10_highest_calories.png", dpi=150, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)

    # -----------------------------------------------------------------------
    # Q3. Average calorie count by restaurant
    # -----------------------------------------------------------------------
    q3 = (
        df.groupby("restaurant", as_index=False)["calories"]
        .mean()
        .sort_values("calories", ascending=False)
    )
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    sns.barplot(data=q3, x="calories", y="restaurant", hue="restaurant", legend=False, palette="flare", ax=ax)
    ax.set_title("Q3: Average Calorie Count by Restaurant", pad=12)
    ax.set_xlabel("Average Calories (kcal)")
    ax.set_ylabel("Restaurant")
    for i, val in enumerate(q3["calories"]):
        ax.text(val + 8, i, f"{val:.1f}", va="center", fontsize=9.5, fontweight="bold")
    ax.set_xlim(0, q3["calories"].max() * 1.13)
    sns.despine(left=True, bottom=True)
    fig.tight_layout()
    fig.savefig(BASE_DIR / "q3_avg_calories_by_restaurant.png", dpi=150)
    plt.close(fig)

    # -----------------------------------------------------------------------
    # Q4. Average protein content by restaurant
    # -----------------------------------------------------------------------
    q4 = (
        df.groupby("restaurant", as_index=False)["protein"]
        .mean()
        .sort_values("protein", ascending=False)
    )
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    sns.barplot(data=q4, x="protein", y="restaurant", hue="restaurant", legend=False, palette="mako", ax=ax)
    ax.set_title("Q4: Average Protein Content by Restaurant", pad=12)
    ax.set_xlabel("Average Protein (g)")
    ax.set_ylabel("Restaurant")
    for i, val in enumerate(q4["protein"]):
        ax.text(val + 0.6, i, f"{val:.1f} g", va="center", fontsize=9.5, fontweight="bold")
    ax.set_xlim(0, q4["protein"].max() * 1.15)
    sns.despine(left=True, bottom=True)
    fig.tight_layout()
    fig.savefig(BASE_DIR / "q4_avg_protein_by_restaurant.png", dpi=150)
    plt.close(fig)

    # -----------------------------------------------------------------------
    # Q5. Average total fat by restaurant (highest & lowest)
    # -----------------------------------------------------------------------
    q5 = (
        df.groupby("restaurant", as_index=False)["total_fat"]
        .mean()
        .sort_values("total_fat", ascending=False)
    )
    colors_q5 = [
        "#d62728" if i == 0 else ("#2ca02c" if i == len(q5) - 1 else "#4c72b0")
        for i in range(len(q5))
    ]
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    sns.barplot(data=q5, x="total_fat", y="restaurant", hue="restaurant", legend=False, palette=colors_q5, ax=ax)
    ax.set_title("Q5: Average Total Fat by Restaurant (Red = Highest, Green = Lowest)", pad=12)
    ax.set_xlabel("Average Total Fat (g)")
    ax.set_ylabel("Restaurant")
    for i, val in enumerate(q5["total_fat"]):
        ax.text(val + 0.5, i, f"{val:.1f} g", va="center", fontsize=9.5, fontweight="bold")
    ax.set_xlim(0, q5["total_fat"].max() * 1.15)
    sns.despine(left=True, bottom=True)
    fig.tight_layout()
    fig.savefig(BASE_DIR / "q5_avg_total_fat_by_restaurant.png", dpi=150)
    plt.close(fig)

    # -----------------------------------------------------------------------
    # Q6. Top 10 highest-sugar items and their calories
    # -----------------------------------------------------------------------
    q6 = df.sort_values(["sugar", "calories"], ascending=[False, False]).head(10).copy()
    q6["label"] = q6["restaurant"] + " - " + q6["item"]
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.8), sharey=True)

    sns.barplot(data=q6, x="sugar", y="label", hue="restaurant", dodge=False, palette="magma", ax=axes[0])
    axes[0].set_title("Sugar Content (g)")
    axes[0].set_xlabel("Sugar (g)")
    axes[0].set_ylabel("")
    axes[0].get_legend().remove()
    for i, val in enumerate(q6["sugar"]):
        axes[0].text(val + 1.2, i, f"{val} g", va="center", fontsize=8.5, fontweight="bold")
    axes[0].set_xlim(0, q6["sugar"].max() * 1.15)

    sns.barplot(data=q6, x="calories", y="label", hue="restaurant", dodge=False, palette="magma", ax=axes[1])
    axes[1].set_title("Calories (kcal)")
    axes[1].set_xlabel("Calories (kcal)")
    axes[1].set_ylabel("")
    for i, val in enumerate(q6["calories"]):
        axes[1].text(val + 20, i, f"{val}", va="center", fontsize=8.5, fontweight="bold")
    axes[1].set_xlim(0, q6["calories"].max() * 1.15)
    axes[1].legend(title="Restaurant", bbox_to_anchor=(1.02, 1), loc="upper left")

    fig.suptitle("Q6: Top 10 Food Items with Highest Sugar and Their Calories", fontweight="bold", fontsize=13)
    sns.despine(left=True, bottom=True)
    fig.tight_layout()
    fig.savefig(BASE_DIR / "q6_top10_highest_sugar_and_calories.png", dpi=150, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)

    # -----------------------------------------------------------------------
    # Q7. Salad (by item name) vs Other comparison
    # -----------------------------------------------------------------------
    df_q7 = df.copy()
    df_q7["item_type"] = np.where(
        df_q7["item"].str.contains("salad", case=False, na=False),
        "Salad (by item name)",
        "Other",
    )
    q7 = (
        df_q7.groupby("item_type", as_index=False)[["calories", "total_fat", "total_carb", "protein"]]
        .mean()
        .round(2)
    )
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.9))
    sns.barplot(data=q7, x="item_type", y="calories", hue="item_type", legend=False, palette="Set2", ax=axes[0])
    axes[0].set_title("Average Calories")
    axes[0].set_xlabel("")
    axes[0].set_ylabel("Calories (kcal)")
    for i, val in enumerate(q7["calories"]):
        axes[0].text(i, val + 10, f"{val:.1f}", ha="center", fontsize=9.5, fontweight="bold")
    axes[0].set_ylim(0, q7["calories"].max() * 1.15)

    q7_macros = q7.melt(
        id_vars="item_type",
        value_vars=["total_fat", "total_carb", "protein"],
        var_name="nutrient",
        value_name="grams",
    )
    q7_macros["nutrient"] = q7_macros["nutrient"].replace(
        {"total_fat": "Total Fat", "total_carb": "Total Carbs", "protein": "Protein"}
    )
    sns.barplot(data=q7_macros, x="nutrient", y="grams", hue="item_type", palette="Set2", ax=axes[1])
    axes[1].set_title("Average Macronutrients (g)")
    axes[1].set_xlabel("")
    axes[1].set_ylabel("Grams (g)")
    axes[1].legend(title="Item Type")
    for container in axes[1].containers:
        axes[1].bar_label(container, fmt="%.1f", padding=2, fontsize=8.5)
    axes[1].set_ylim(0, q7_macros["grams"].max() * 1.18)

    fig.suptitle(
        "Q7: Salad vs Other (note: 'salad' column has only 'Other', grouped by item name)",
        fontweight="bold",
        fontsize=12,
    )
    sns.despine(left=True, bottom=True)
    fig.tight_layout()
    fig.savefig(BASE_DIR / "q7_salad_vs_other.png", dpi=150)
    plt.close(fig)

    # -----------------------------------------------------------------------
    # Q8. Best combination of low calories and high protein
    # -----------------------------------------------------------------------
    q8 = (
        df.groupby("restaurant", as_index=False)
        .agg(avg_calories=("calories", "mean"), avg_protein=("protein", "mean"))
    )
    q8["protein_per_100_cal"] = (q8["avg_protein"] / q8["avg_calories"]) * 100
    fig, ax = plt.subplots(figsize=(9.5, 5.8))
    sns.scatterplot(
        data=q8,
        x="avg_calories",
        y="avg_protein",
        size="protein_per_100_cal",
        hue="restaurant",
        sizes=(180, 520),
        legend=False,
        palette="tab10",
        ax=ax,
    )
    # Explicit non-overlapping label offsets (dx, dy) in points for crystal-clear reading
    offsets = {
        "Chick Fil-A": (12, 16),
        "Mcdonalds": (-78, -28),
        "Subway": (-66, 22),
        "Arbys": (12, -26),
        "Dairy Queen": (12, -22),
        "Burger King": (-72, 22),
        "Sonic": (14, -22),
        "Taco Bell": (12, 4),
    }
    for _, row in q8.iterrows():
        dx, dy = offsets.get(row["restaurant"], (10, 6))
        is_best = row["restaurant"] == "Chick Fil-A"
        ax.annotate(
            f"{row['restaurant']}\n({row['protein_per_100_cal']:.2f} g / 100 cal)",
            (row["avg_calories"], row["avg_protein"]),
            textcoords="offset points",
            xytext=(dx, dy),
            fontsize=8.5,
            fontweight="bold" if is_best else "normal",
            arrowprops=dict(arrowstyle="-", color="#777777", lw=0.8),
        )
    ax.set_title("Q8: Low Calories vs High Protein by Restaurant (Best = Top-Left)", pad=12)
    ax.set_xlabel("Average Calories (kcal)")
    ax.set_ylabel("Average Protein (g)")
    ax.set_xlim(q8["avg_calories"].min() - 40, q8["avg_calories"].max() + 95)
    ax.set_ylim(q8["avg_protein"].min() - 4, q8["avg_protein"].max() + 5)
    sns.despine()
    fig.tight_layout()
    fig.savefig(BASE_DIR / "q8_low_calories_high_protein.png", dpi=150, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)

    # -----------------------------------------------------------------------
    # Q9. Top 10 least healthy items (Health Risk Score)
    # -----------------------------------------------------------------------
    risk_cols = ["calories", "total_fat", "sat_fat", "trans_fat", "cholesterol", "sodium"]
    df_risk = df.copy()
    norm_risk = pd.DataFrame({c: min_max_norm(df_risk[c]) for c in risk_cols})
    df_risk["health_risk_score"] = (norm_risk.mean(axis=1) * 100).round(2)
    q9 = df_risk.sort_values("health_risk_score", ascending=False).head(10).copy()
    q9["label"] = q9["restaurant"] + " - " + q9["item"]

    fig, ax = plt.subplots(figsize=(11.2, 5.8))
    sns.barplot(data=q9, x="health_risk_score", y="label", hue="restaurant", dodge=False, palette="Reds_r", ax=ax)
    ax.set_title("Q9: Top 10 Least Healthy Food Items (Health Risk Score, 0-100)", pad=12)
    ax.set_xlabel("Health Risk Score (Higher = Worse)")
    ax.set_ylabel("")
    for i, val in enumerate(q9["health_risk_score"]):
        ax.text(val + 0.9, i, f"{val:.2f}", va="center", fontsize=9, fontweight="bold")
    ax.set_xlim(0, q9["health_risk_score"].max() * 1.13)
    ax.legend(title="Restaurant", bbox_to_anchor=(1.02, 1), loc="upper left")
    sns.despine(left=True, bottom=True)
    fig.tight_layout()
    fig.savefig(BASE_DIR / "q9_top10_health_risk_score.png", dpi=150, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)

    # -----------------------------------------------------------------------
    # Q10. Overall menu healthiness score ranking (Full vs No Vitamins)
    # -----------------------------------------------------------------------
    bad_cols = ["calories", "total_fat", "sugar", "sodium"]
    good_cols = ["fiber", "protein", "vit_a", "vit_c", "calcium"]
    profile = df.groupby("restaurant", as_index=False)[bad_cols + good_cols].mean()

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

    scores["Full Score (with Vitamins)"] = (
        0.15 * scores["s_calories"]
        + 0.15 * scores["s_total_fat"]
        + 0.10 * scores["s_sugar"]
        + 0.15 * scores["s_sodium"]
        + 0.15 * scores["s_fiber"]
        + 0.15 * scores["s_protein"]
        + 0.15 * scores["s_vitamins"]
    ) * 100

    scores["Score Without Vitamins"] = (
        (0.15 / 0.85) * scores["s_calories"]
        + (0.15 / 0.85) * scores["s_total_fat"]
        + (0.10 / 0.85) * scores["s_sugar"]
        + (0.15 / 0.85) * scores["s_sodium"]
        + (0.15 / 0.85) * scores["s_fiber"]
        + (0.15 / 0.85) * scores["s_protein"]
    ) * 100

    scores = scores.sort_values("Full Score (with Vitamins)", ascending=False)
    q10_melt = scores.melt(
        id_vars="restaurant",
        value_vars=["Full Score (with Vitamins)", "Score Without Vitamins"],
        var_name="scoring_method",
        value_name="score",
    )

    fig, ax = plt.subplots(figsize=(10.5, 5.8))
    sns.barplot(data=q10_melt, x="score", y="restaurant", hue="scoring_method", palette="crest", ax=ax)
    ax.set_title("Q10: Overall Menu Healthiness Score by Restaurant (0-100)", pad=12)
    ax.set_xlabel("Healthiness Score (Higher = Healthier)")
    ax.set_ylabel("Restaurant")
    for container in ax.containers:
        ax.bar_label(container, fmt="%.1f", padding=3, fontsize=8.5)
    ax.set_xlim(0, 88)
    ax.legend(title="Scoring Method", loc="lower right")
    sns.despine(left=True, bottom=True)
    fig.tight_layout()
    fig.savefig(BASE_DIR / "q10_overall_healthiness_score.png", dpi=150)
    plt.close(fig)

    print(f"Generated 10 charts successfully in: {BASE_DIR}")


if __name__ == "__main__":
    generate_all_charts()
