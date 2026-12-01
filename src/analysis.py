"""
Processed Foods Nutritional Analysis
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

DATA_PATH = Path(__file__).parent.parent / "data" / "processed_foods.csv"
OUTPUT_DIR = Path(__file__).parent.parent / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (12, 6)

def load(path):
    return pd.read_csv(path)

def plot_sugar_by_category(df):
    avg = df.groupby("category")["avg_sugar_g_per_100g"].mean().sort_values(ascending=False)
    fig, ax = plt.subplots()
    avg.plot(kind="bar", ax=ax, color=sns.color_palette("Reds", len(avg)))
    ax.set_title("Average Sugar Content by Processed Food Category")
    ax.set_ylabel("Sugar (g per 100g)")
    plt.xticks(rotation=45, ha="right")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "sugar_by_category.png", bbox_inches="tight")
    plt.close()

def plot_sodium_calories(df):
    fig, ax = plt.subplots()
    for cat in df["category"].unique():
        subset = df[df["category"] == cat]
        ax.scatter(subset["avg_sodium_mg_per_100g"], subset["avg_calories_per_100g"], label=cat, alpha=0.7, s=60)
    ax.set_xlabel("Sodium (mg per 100g)")
    ax.set_ylabel("Calories per 100g")
    ax.set_title("Sodium vs Calories by Category")
    ax.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "sodium_vs_calories.png", bbox_inches="tight")
    plt.close()

def plot_trend_sugar(df):
    yearly = df.groupby("year")["avg_sugar_g_per_100g"].mean()
    fig, ax = plt.subplots()
    yearly.plot(marker="o", ax=ax, color="darkred")
    ax.set_title("Average Sugar Content in Processed Foods Over Time")
    ax.set_ylabel("Sugar (g per 100g)")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "sugar_trend.png", bbox_inches="tight")
    plt.close()

def main():
    df = load(DATA_PATH)
    plot_sugar_by_category(df)
    plot_sodium_calories(df)
    plot_trend_sugar(df)
    
    print("=== Average Nutrition by Category ===")
    print(df.groupby("category")[["avg_sugar_g_per_100g", "avg_sodium_mg_per_100g", "avg_calories_per_100g"]].mean().round(1))
    print(f"\nOutputs saved to {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
