"""
Generate realistic synthetic processed foods nutritional dataset.
"""
import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)

categories = ["Ultra-Processed Snacks", "Sugary Drinks", "Processed Meats", "Frozen Meals", "Breakfast Cereals", "Fast Food"]
years = list(range(2015, 2027))

rows = []
for year in years:
    for cat in categories:
        base_sugar = {"Ultra-Processed Snacks": 28, "Sugary Drinks": 35, "Processed Meats": 2,
                      "Frozen Meals": 8, "Breakfast Cereals": 18, "Fast Food": 12}[cat]
        base_sodium = {"Ultra-Processed Snacks": 450, "Sugary Drinks": 40, "Processed Meats": 900,
                       "Frozen Meals": 700, "Breakfast Cereals": 280, "Fast Food": 850}[cat]
        base_calories = {"Ultra-Processed Snacks": 480, "Sugary Drinks": 150, "Processed Meats": 280,
                         "Frozen Meals": 350, "Breakfast Cereals": 380, "Fast Food": 650}[cat]
        
        sugar = base_sugar * np.random.uniform(0.85, 1.15)
        sodium = base_sodium * np.random.uniform(0.8, 1.2)
        calories = base_calories * np.random.uniform(0.9, 1.1)
        fiber = max(0.5, 4 - (base_sugar / 15) + np.random.uniform(-1, 1))
        
        rows.append({
            "year": year,
            "category": cat,
            "avg_sugar_g_per_100g": round(sugar, 1),
            "avg_sodium_mg_per_100g": round(sodium, 0),
            "avg_calories_per_100g": round(calories, 0),
            "avg_fiber_g_per_100g": round(fiber, 1),
            "ultra_processed_score": round(np.random.uniform(7.5, 9.8), 1)
        })

df = pd.DataFrame(rows)
out = Path("/workspace/artifacts/processed-foods/data/processed_foods.csv")
df.to_csv(out, index=False)
print(f"Generated {len(df)} rows")
