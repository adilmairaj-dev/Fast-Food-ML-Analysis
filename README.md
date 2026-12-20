# Fast Food Nutrition Data Analysis

Complete exploratory data analysis, answers to all 10 assignment questions, Seaborn/Matplotlib visualisations, and Excel-ready CSV outputs for the Fast Food dataset (`fastfood.csv`).

---

## Project Structure

```text
Food-ML-Analysis/
├── ORIGINAL-DATASET/
│   └── fastfood.csv                              # Raw dataset (515 rows x 17 columns)
├── ORIGINAL-QUESTIONS/
│   └── Food 10 Questions.pdf                     # Assignment questions (Section 3: Fast Food Dataset)
├── analysis/
│   └── analysis.py                               # Prints dataset checks & answers to all 10 questions IN PYTHON
├── visualisation/
│   ├── generate_charts.py                        # Generates all 10 charts using Seaborn & Matplotlib
│   ├── q1_food_items_by_restaurant.png
│   ├── q2_top10_highest_calories.png
│   ├── q3_avg_calories_by_restaurant.png
│   ├── q4_avg_protein_by_restaurant.png
│   ├── q5_avg_total_fat_by_restaurant.png
│   ├── q6_top10_highest_sugar_and_calories.png
│   ├── q7_salad_vs_other.png
│   ├── q8_low_calories_high_protein.png
│   ├── q9_top10_health_risk_score.png
│   └── q10_overall_healthiness_score.png
├── OUTPUT OF EACH-10-QUESTIONS IN EXCEL/
│   ├── q1_food_items_by_restaurant.csv
│   ├── q2_top10_highest_calories.csv
│   ├── q3_avg_calories_by_restaurant.csv
│   ├── q4_avg_protein_by_restaurant.csv
│   ├── q5_avg_total_fat_by_restaurant.csv
│   ├── q6_top10_highest_sugar_and_calories.csv
│   ├── q7_salad_vs_other.csv
│   ├── q8_low_calories_high_protein.csv
│   ├── q9_top10_health_risk_score.csv
│   └── q10_overall_healthiness_score.csv
└── README.md
```

---

## Dataset Overview & Data Quality Check

- **Source:** `ORIGINAL-DATASET/fastfood.csv`
- **Size:** `515` rows × `17` columns across **8 restaurants** (`Taco Bell`, `Subway`, `Burger King`, `Mcdonalds`, `Arbys`, `Sonic`, `Dairy Queen`, `Chick Fil-A`)
- **Missing Values:**
  - `vit_a`: 214 missing (41.6%)
  - `vit_c`: 210 missing (40.8%)
  - `calcium`: 210 missing (40.8%)
  - `fiber`: 12 missing (2.3%)
  - `protein`: 1 missing (0.2%)
- **Exact Duplicate Rows:** 2 (both in `Taco Bell`: `Chili Cheese Burrito` — 380 cal, and `Express Taco Salad w/ Chips` — 580 cal)
- **`salad` Column Caveat:** Every row (515/515) in the `salad` column is labeled `"Other"`. For Question 7, items are classified by checking whether `"salad"` appears in the item name (case-insensitive).

---

## Summary of All 10 Questions & Key Findings

| # | Question | Key Answer |
|---|----------|------------|
| **Q1** | Restaurant with the highest number of food items | **Taco Bell** — **115 items** (22.3% of dataset), ahead of Subway (96) and Burger King (70). |
| **Q2** | Top 10 highest-calorie food items | **#1 McDonald's `20 piece Buttermilk Crispy Chicken Tenders`** (**2,430 cal**), followed by `40 piece Chicken McNuggets` (1,770) and `10 piece Sweet N' Spicy Honey BBQ Glazed Tenders` (1,600). |
| **Q3** | Average calorie count for each restaurant | Highest: **McDonald's (640.35)**, Sonic (631.70), Burger King (608.57), Arby's (532.73), Dairy Queen (520.24), Subway (503.02), Taco Bell (443.65), Lowest: **Chick Fil-A (384.44)**. |
| **Q4** | Restaurant with the highest average protein | **McDonald's** — **40.30 g** per item (Chick Fil-A: 31.70 g; Subway: 30.31 g). |
| **Q5** | Highest & lowest average total fat | Highest: **Sonic (37.64 g)** · Lowest: **Chick Fil-A (16.15 g)**. |
| **Q6** | Highest-sugar food items & their calories | **#1 McDonald's `10 piece Sweet N' Spicy Honey BBQ Glazed Tenders`** (**87 g sugar, 1,600 cal**), followed by `6 piece` (52 g, 960 cal) and Burger King `Chicken, Apple & Cranberry Salad w/ Crispy Chicken` (37 g, 700 cal). |
| **Q7** | Effect of item type (salad vs other) | Since the `salad` column is all `"Other"`, grouping by `"salad"` in item name (**64 salads vs 451 other items**) shows salads average **−33.6% calories** (367.81 vs 554.06), **−25.1% fat** (20.55 vs 27.45 g), **−50.8% carbs** (23.97 vs 48.74 g), and **−19.9% protein** (22.91 vs 28.60 g). |
| **Q8** | Best low-calorie, high-protein combination | **Chick Fil-A** — **8.25 g protein per 100 cal** (12.13 cal/g protein; avg 384.44 cal, 31.70 g protein). |
| **Q9** | Top 10 least healthy items (Health Risk Score) | **#1 Burger King `American Brewhouse King` (80.43/100)**, **#2 McDonald's `20 piece Buttermilk Crispy Chicken Tenders` (72.51)**, **#3 Sonic `Super Sonic Bacon Double Cheeseburger (w/mayo)` (50.51)**. |
| **Q10** | Healthiest overall restaurant menu | **#1 Subway (66.34/100)**, #2 Taco Bell (63.57), #3 Chick Fil-A (61.99). *Without vitamins:* Taco Bell (70.83) and Chick Fil-A (70.16) edge out Subway (62.89). |

---

## Methodology & Assumptions (Advanced Questions)

### Q7 — Salad vs Other Classification
- The dataset's `salad` column contains only `"Other"` across all 515 rows.
- Assumption: An item is classified as **Salad (by item name)** if its `item` string contains `"salad"` (case-insensitive); all other items are grouped under **Other**.

### Q8 — Low Calories & High Protein Ratio
- Computed two calculated metrics per restaurant:
  - `protein_per_100_cal = (avg_protein / avg_calories) * 100` *(higher is better)*
  - `cal_per_g_protein = avg_calories / avg_protein` *(lower is better)*

### Q9 — Health Risk Score (0–100, higher = less healthy)
- Uses **equal-weighted min-max normalization** scaled to 0–100 across 6 risk nutrients:
  - `calories`, `total_fat`, `sat_fat`, `trans_fat`, `cholesterol`, `sodium`
- Formula per item:
  `health_risk_score = mean(normalized(calories), normalized(total_fat), normalized(sat_fat), normalized(trans_fat), normalized(cholesterol), normalized(sodium)) × 100`

### Q10 — Overall Menu Healthiness Score (0–100, higher = healthier)
- Restaurant-level averages are min-max normalized (0–1):
  - **Penalties (lower is better, `1 − norm`):** `calories` (15%), `total_fat` (15%), `sugar` (10%), `sodium` (15%)
  - **Bonuses (higher is better, `norm`):** `fiber` (15%), `protein` (15%), `vitamins avg` (15% — mean of normalized `vit_a`, `vit_c`, and `calcium`)
- **Missing Vitamin Data Handling:** Because vitamin coverage varies widely (`Burger King`: 0%, `Taco Bell`: 22.6%, `Arbys`: 45.5%, `Mcdonalds`/`Subway`: 100%), missing restaurant-level vitamin averages are median-imputed for the main score, **and** a sensitivity score (`score_no_vitamins`, re-weighted to 100%) is reported alongside it for a fair comparison.

---

## Visualisations

All 10 charts in `visualisation/` were created with **Seaborn** and **Matplotlib** and visually reviewed to avoid clipped or overlapping labels (including leader-line label placement in Q8 and generous padding on long item-name bar charts in Q2, Q6, and Q9).

| Chart File | Question |
|------------|----------|
| `q1_food_items_by_restaurant.png` | Item count per restaurant |
| `q2_top10_highest_calories.png` | Top 10 highest-calorie items |
| `q3_avg_calories_by_restaurant.png` | Average calories by restaurant |
| `q4_avg_protein_by_restaurant.png` | Average protein by restaurant |
| `q5_avg_total_fat_by_restaurant.png` | Average total fat (highest in red, lowest in green) |
| `q6_top10_highest_sugar_and_calories.png` | Side-by-side sugar & calories for top 10 sugary items |
| `q7_salad_vs_other.png` | Salad (by name) vs Other calories & macros |
| `q8_low_calories_high_protein.png` | Calories vs protein scatter plot with labeled ratios |
| `q9_top10_health_risk_score.png` | Top 10 least healthy items by Health Risk Score |
| `q10_overall_healthiness_score.png` | Full vs no-vitamin healthiness score ranking |

---

## Excel-Ready Outputs

The folder `OUTPUT OF EACH-10-QUESTIONS IN EXCEL/` contains 10 separate `.csv` files (`q1`–`q10`) formatted for direct opening in Microsoft Excel, mirroring the exact results printed by `analysis/analysis.py`.

---

## How to Run

### Requirements
- Python 3.x
- Packages: `pandas`, `numpy`, `matplotlib`, `seaborn`

### Run the Analysis (prints all 10 answers)
```bash
python analysis/analysis.py
```

### Regenerate All 10 Charts
```bash
python visualisation/generate_charts.py
```
