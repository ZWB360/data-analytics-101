"""
Lesson 3: Pie Charts and Scatter Plots
=======================================
This script creates a pie chart from sales data (revenue share by category)
and a scatter plot from customer data (total orders vs total spent).
"""

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

SCRIPT_DIR = Path(__file__).resolve().parent
DATA_DIR = SCRIPT_DIR.parent / "data"
OUTPUT_DIR = SCRIPT_DIR / "lesson_outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

# ===========================================================================
# Pie chart: Revenue share by category
# ===========================================================================
df = pd.read_csv(DATA_DIR / "sales_data.csv")

# Group by category and sum the revenue
revenue_by_category = df.groupby("category")["revenue"].sum()

plt.figure(figsize=(7, 7))
plt.pie(
    revenue_by_category.values,
    labels=revenue_by_category.index,
    autopct="%1.1f%%",        # Show percentages with one decimal place
    startangle=90,             # Start the first slice at the top
    colors=["steelblue", "coral", "mediumseagreen"],
)
plt.title("Revenue Share by Category")
plt.tight_layout()
output_path = OUTPUT_DIR / "pie_chart_revenue_by_category.png"
plt.savefig(output_path)
plt.show()
print(f"Chart saved to {output_path}")

# ===========================================================================
# Scatter plot: Total orders vs total spent (from customers.csv)
# ===========================================================================
customers = pd.read_csv(DATA_DIR / "customers.csv")

plt.figure(figsize=(8, 5))
plt.scatter(
    customers["total_orders"],
    customers["total_spent"],
    color="steelblue",
    alpha=0.6,                 # Slightly transparent so overlapping dots are visible
    s=60,                      # Dot size
    edgecolors="white",        # White border around each dot
)
plt.title("Customer Orders vs. Total Spent")
plt.xlabel("Total Orders")
plt.ylabel("Total Spent ($)")
plt.tight_layout()
output_path = OUTPUT_DIR / "scatter_orders_vs_spent.png"
plt.savefig(output_path)
plt.show()
print(f"Chart saved to {output_path}")
