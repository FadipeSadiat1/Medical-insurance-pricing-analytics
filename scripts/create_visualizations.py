
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
from pathlib import Path

# Project folders
project = Path(__file__).resolve().parent.parent
output = project / "visualizations"
output.mkdir(exist_ok=True)

# Load data from SQLite
conn = sqlite3.connect(project / "database" / "insurance.db")
df = pd.read_sql_query("SELECT * FROM insurance", conn)
conn.close()

# Create age groups
df["age_group"] = pd.cut(
    df["Age"],
    bins=[17, 30, 45, 60, 64],
    labels=["18-30", "31-45", "46-60", "61-64"]
)

# Create BMI groups
df["bmi_group"] = pd.cut(
    df["BMI"],
    bins=[0, 25, 30, float("inf")],
    labels=["Below 25", "25-29.9", "30 and above"],
    right=False
)

# CHART 1: Premium-rate distribution
df["premium_rate"] = (
    df["Premium"] / df["Expenses"] * 100
).round(2)

rates = (
    df.groupby("premium_rate")
    .size()
    .sort_index()
)

plt.figure(figsize=(9, 5))
bars = plt.bar(
    ["1%", "2%", "4%"],
    rates.values,
    color=["#2563EB", "#14B8A6", "#F59E0B"]
)

plt.bar_label(bars)
plt.title("Premium Rate Distribution by Age Group")
plt.xlabel("Observed Age-Based Premium Rate")
plt.ylabel("Number of Insurance Records")
plt.tight_layout()
plt.savefig(output / "01_premium_rate_distribution.png", dpi=300)
plt.close()


# CHART 2: Average expenses by age and BMI
age_bmi = df.pivot_table(
    index="age_group",
    columns="bmi_group",
    values="Expenses",
    aggfunc="mean",
    observed=True
)

ax = age_bmi.plot(
    kind="bar",
    figsize=(11, 6),
    color=["#60A5FA", "#14B8A6", "#F59E0B"]
)

for bars in ax.containers:
    ax.bar_label(bars, fmt="%.0f", padding=3, fontsize=8)

plt.title("Average Medical Expenses by Age Group and BMI")
plt.xlabel("Age Group")
plt.ylabel("Average Medical Expenses")
plt.xticks(rotation=0)
plt.legend(title="BMI Group")
plt.ylim(0, age_bmi.max().max() * 1.2)
plt.tight_layout()
plt.savefig(output / "02_age_bmi_expenses.png", dpi=300)
plt.close()


# CHART 3: Expenses by discount eligibility
discount = df.pivot_table(
    index="age_group",
    columns="Discount_eligibility",
    values="Expenses",
    aggfunc="mean",
    observed=True
)

discount = discount[["no", "yes"]]

ax = discount.plot(
    kind="bar",
    figsize=(10, 6),
    color=["#60A5FA", "#F59E0B"]
)

for bars in ax.containers:
    ax.bar_label(bars, fmt="%.0f", padding=3, fontsize=8)

plt.title("Average Expenses by Age and Discount Eligibility")
plt.xlabel("Age Group")
plt.ylabel("Average Medical Expenses")
plt.xticks(rotation=0)
plt.legend(["Not Eligible", "Eligible"])
plt.ylim(0, discount.max().max() * 1.2)
plt.tight_layout()
plt.savefig(output / "03_discount_eligibility_expenses.png", dpi=300)
plt.close()


# CHART 4: Contribution to total expenses
segments = (
    df.groupby(["age_group", "Discount_eligibility"],
               observed=True)["Expenses"]
    .sum()
    .reset_index()
)

segments["percentage"] = (
    segments["Expenses"] / df["Expenses"].sum() * 100
)

segments["segment"] = (
    segments["age_group"].astype(str)
    + " | Discount: "
    + segments["Discount_eligibility"].str.capitalize()
)

segments = segments.sort_values("percentage")

plt.figure(figsize=(11, 6))

bars = plt.barh(
    segments["segment"],
    segments["percentage"],
    color="#2563EB"
)

plt.bar_label(
    bars,
    labels=[f"{v:.2f}%" for v in segments["percentage"]],
    padding=3
)

plt.title("Customer Segment Contribution to Total Expenses")
plt.xlabel("Share of Total Medical Expenses (%)")
plt.xlim(0, segments["percentage"].max() * 1.2)
plt.tight_layout()
plt.savefig(output / "04_customer_expense_contribution.png", dpi=300)
plt.close()

print("All four charts created successfully!")
