"""
Superstore-style retail data analysis.

Place the raw dataset in data/raw/ and run this script. It cleans the data,
saves the cleaned dataset in data/cleaned/, dumps CSVs/charts, and builds an
interactive Plotly chart at the end.
"""

from pathlib import Path
import re
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import plotly.express as px
import seaborn as sns

warnings.filterwarnings("ignore", category=FutureWarning)
sns.set_theme(style="whitegrid", palette="deep")

PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
CLEANED_DATA_DIR = DATA_DIR / "cleaned"
DATA_PATH = RAW_DATA_DIR / "Sample - Superstore.xls"
SHEET_NAME = "Orders"

FIGURES_DIR = PROJECT_DIR / "figures"
TABLES_DIR = PROJECT_DIR / "tables"
for folder in (DATA_DIR, RAW_DATA_DIR, CLEANED_DATA_DIR, FIGURES_DIR, TABLES_DIR):
    folder.mkdir(parents=True, exist_ok=True)

pd.options.display.float_format = "{:,.2f}".format


def snake_case(text):
    # "Order Date" -> "order_date"
    text = re.sub(r"[^0-9a-zA-Z]+", "_", str(text).strip())
    return re.sub(r"_+", "_", text).strip("_").lower()


def money(value):
    return f"${value:,.0f}"


def save_chart(filename):
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / filename, dpi=300, bbox_inches="tight")
    plt.show()


def load_data(path, sheet_name="Orders"):
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path.resolve()}\n"
            "Grab 'Sample - Superstore' from Tableau Public, put it in data/raw/, "
            "and update DATA_PATH above if the name is different."
        )

    suffix = path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(path, encoding="utf-8-sig")
    if suffix in {".xlsx", ".xls"}:
        try:
            return pd.read_excel(path, sheet_name=sheet_name)
        except ValueError:
            print(f"Couldn't find sheet '{sheet_name}', loading the first sheet instead.")
            return pd.read_excel(path, sheet_name=0)
    raise ValueError("Use a CSV, XLSX, or XLS file.")


def validate_columns(data):
    required = {"sales", "profit", "order_date", "product_name", "category"}
    missing = sorted(required - set(data.columns))
    if missing:
        raise ValueError(
            "Missing required columns: " + ", ".join(missing) + ".\n"
            "Expected something like Sales, Profit, Order Date, Product Name, Category."
        )


def clean_data(raw):
    data = raw.copy()
    data.columns = [snake_case(c) for c in data.columns]
    validate_columns(data)

    quality = {"rows_loaded": len(data)}

    # strip whitespace / normalize blanks on text columns
    text_columns = data.select_dtypes(include="object").columns
    for col in text_columns:
        data[col] = data[col].astype("string").str.strip()
        data[col] = data[col].replace({"": pd.NA, "nan": pd.NA, "None": pd.NA})

    for col in ["order_date", "ship_date"]:
        if col in data.columns:
            data[col] = pd.to_datetime(data[col], errors="coerce")

    for col in ["sales", "profit", "quantity", "discount"]:
        if col in data.columns:
            data[col] = pd.to_numeric(data[col], errors="coerce")

    quality["exact_duplicates_removed"] = int(data.duplicated().sum())
    data = data.drop_duplicates().copy()

    # can't really work with rows missing these, so drop them
    essential = ["order_date", "sales", "profit", "product_name", "category"]
    quality["rows_removed_missing_essential"] = int(data[essential].isna().any(axis=1).sum())
    data = data.dropna(subset=essential).copy()

    for col in ["quantity", "discount"]:
        if col in data.columns:
            data[col] = data[col].fillna(data[col].median())

    for col in ["sub_category", "segment", "region", "state", "customer_name", "customer_id"]:
        if col in data.columns:
            data[col] = data[col].fillna("Unknown")

    quality["rows_after_cleaning"] = len(data)
    quality["remaining_missing_values"] = int(data.isna().sum().sum())
    return data, quality


def add_features(data):
    data = data.copy()
    data["year"] = data["order_date"].dt.year
    data["month"] = data["order_date"].dt.month
    data["month_name"] = data["order_date"].dt.month_name().str[:3]
    data["year_month"] = data["order_date"].dt.to_period("M").astype(str)
    data["quarter"] = "Q" + data["order_date"].dt.quarter.astype(str)

    data["profit_margin_pct"] = np.where(
        data["sales"] != 0, (data["profit"] / data["sales"]) * 100, np.nan
    )
    data["profit_status"] = np.select(
        [data["profit"] > 0, data["profit"] < 0],
        ["Profitable", "Loss-making"],
        default="Break-even",
    )
    return data


def write_business_insights(data, category_summary, product_summary, monthly):
    total_sales = data["sales"].sum()
    total_profit = data["profit"].sum()
    overall_margin = total_profit / total_sales * 100 if total_sales else np.nan

    best_category = category_summary.iloc[0]
    loss_category = category_summary.sort_values("profit").iloc[0]
    best_product = product_summary.iloc[0]

    loss_rows = data.loc[data["profit"] < 0]
    loss_sales_share = (loss_rows["sales"].sum() / total_sales * 100) if total_sales else 0

    first_month, last_month = monthly.iloc[0], monthly.iloc[-1]
    sales_change = ((last_month.sales / first_month.sales) - 1) * 100 if first_month.sales else np.nan

    lines = [
        "RETAIL REVENUE & PROFIT ANALYSIS - BUSINESS INSIGHTS",
        "=" * 55,
        f"- Total revenue is {money(total_sales)} and total profit is {money(total_profit)} "
        f"({overall_margin:.1f}% overall margin).",
        f"- {best_category.category} is the highest-profit category at {money(best_category.profit)} "
        f"with a {best_category.profit_margin_pct:.1f}% margin.",
        f"- {best_product.product_name} is the top product by revenue at {money(best_product.sales)}; "
        "worth checking whether its margin justifies more promotion.",
        f"- {loss_category.category} has the lowest total profit ({money(loss_category.profit)}). "
        "Look at its discounts, costs, and product mix before pushing more marketing spend there.",
        f"- Loss-making order lines make up {loss_sales_share:.1f}% of revenue. "
        "Worth auditing discounts and fulfilment costs on these.",
        f"- Revenue moved {sales_change:+.1f}% from {first_month.year_month} to {last_month.year_month}. "
        "Check the monthly chart for seasonal spikes/dips before forecasting anything off this.",
        "",
        "RECOMMENDED ACTIONS",
        "1. Put inventory and campaign budget behind the consistently high-profit categories/products.",
        "2. Set discount guardrails for loss-making products and dig into the negative-profit orders.",
        "3. Double check low-margin, high-revenue products - revenue alone doesn't mean they're worth it.",
        "4. Plan inventory/marketing around the recurring monthly and quarterly demand patterns.",
        "5. Break this down further by region, segment, and sub-category before touching pricing.",
    ]
    (TABLES_DIR / "business_insights.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


# ---- load + clean ----

raw_df = load_data(DATA_PATH, SHEET_NAME)
print("Raw dataset shape:", raw_df.shape)
print("\nFirst five rows:")
print(raw_df.head())
print("\nRaw data types:")
print(raw_df.dtypes)
print("\nMissing values (raw):")
print(raw_df.isna().sum().sort_values(ascending=False).head(15))

df, quality_report = clean_data(raw_df)
df = add_features(df)

print("\nData quality report:")
for metric, value in quality_report.items():
    print(f"- {metric.replace('_', ' ').title()}: {value:,}")

CLEANED_DATA_PATH = CLEANED_DATA_DIR / "superstore_cleaned.csv"
df.to_csv(CLEANED_DATA_PATH, index=False)


# ---- top-level KPIs ----

total_revenue = df["sales"].sum()
total_profit = df["profit"].sum()
profit_margin = total_profit / total_revenue * 100
order_count = df["order_id"].nunique() if "order_id" in df.columns else len(df)
customer_count = df["customer_id"].nunique() if "customer_id" in df.columns else np.nan
average_order_value = total_revenue / order_count

kpis = pd.DataFrame({
    "KPI": ["Total Revenue", "Total Profit", "Profit Margin", "Orders", "Customers", "Average Order Value"],
    "Value": [total_revenue, total_profit, profit_margin, order_count, customer_count, average_order_value],
})
kpis.to_csv(TABLES_DIR / "kpis.csv", index=False)

print("\nKEY PERFORMANCE INDICATORS")
print(f"Total revenue: {money(total_revenue)}")
print(f"Total profit: {money(total_profit)}")
print(f"Profit margin: {profit_margin:.2f}%")
print(f"Orders: {order_count:,}")
print(f"Customers: {customer_count:,.0f}" if pd.notna(customer_count) else "Customers: not available")
print(f"Average order value: {money(average_order_value)}")


# ---- category / product breakdowns ----

order_key = "order_id" if "order_id" in df.columns else "product_name"
if order_key == "product_name":
    print("\nNote: no Order ID column, so order-level metrics fall back to row-level counts.")

category_summary = (
    df.groupby("category", as_index=False)
    .agg(sales=("sales", "sum"), profit=("profit", "sum"), orders=(order_key, "nunique"))
)
category_summary["profit_margin_pct"] = category_summary["profit"] / category_summary["sales"] * 100
category_summary = category_summary.sort_values("profit", ascending=False)

product_aggregations = {"sales": ("sales", "sum"), "profit": ("profit", "sum")}
if "quantity" in df.columns:
    product_aggregations["quantity"] = ("quantity", "sum")

product_summary = df.groupby("product_name", as_index=False).agg(**product_aggregations)
product_summary["profit_margin_pct"] = product_summary["profit"] / product_summary["sales"] * 100
product_summary = product_summary.sort_values("sales", ascending=False)

category_summary.to_csv(TABLES_DIR / "category_performance.csv", index=False)
product_summary.head(20).to_csv(TABLES_DIR / "top_20_products.csv", index=False)

print("\nCategory performance:")
print(category_summary.round(2))
print("\nTop 10 products by revenue:")
print(product_summary.head(10).round(2))


# ---- monthly trend ----

monthly = (
    df.groupby("year_month", as_index=False)
    .agg(sales=("sales", "sum"), profit=("profit", "sum"))
    .sort_values("year_month")
)
monthly["revenue_growth_pct"] = monthly["sales"].pct_change() * 100
monthly.to_csv(TABLES_DIR / "monthly_performance.csv", index=False)


# ---- charts ----

plt.figure(figsize=(10, 6))
plot_data = category_summary.sort_values("sales", ascending=True)
sns.barplot(data=plot_data, x="sales", y="category", hue="category", legend=False)
plt.title("Revenue by Category", weight="bold")
plt.xlabel("Revenue ($)")
plt.ylabel("")
save_chart("01_revenue_by_category.png")

plt.figure(figsize=(10, 6))
plot_data = category_summary.sort_values("profit", ascending=True)
colors = ["#c44e52" if v < 0 else "#55a868" for v in plot_data["profit"]]
plt.barh(plot_data["category"], plot_data["profit"], color=colors)
plt.axvline(0, color="black", linewidth=0.8)
plt.title("Profit by Category", weight="bold")
plt.xlabel("Profit ($)")
plt.ylabel("")
save_chart("02_profit_by_category.png")

top_products = product_summary.head(10).sort_values("sales")
plt.figure(figsize=(12, 7))
sns.barplot(data=top_products, x="sales", y="product_name", hue="profit", dodge=False, palette="viridis")
plt.title("Top 10 Products by Revenue (colour = profit)", weight="bold")
plt.xlabel("Revenue ($)")
plt.ylabel("")
save_chart("03_top_products_by_revenue.png")

fig, ax1 = plt.subplots(figsize=(13, 6))
ax1.plot(monthly["year_month"], monthly["sales"], marker="o", color="#4c72b0", label="Revenue")
ax1.set_ylabel("Revenue ($)", color="#4c72b0")
ax1.tick_params(axis="y", labelcolor="#4c72b0")
ax1.tick_params(axis="x", rotation=45)
ax2 = ax1.twinx()
ax2.plot(monthly["year_month"], monthly["profit"], marker="s", color="#dd8452", label="Profit")
ax2.set_ylabel("Profit ($)", color="#dd8452")
ax2.tick_params(axis="y", labelcolor="#dd8452")
plt.title("Monthly Revenue and Profit Trend", weight="bold")
save_chart("04_monthly_revenue_profit_trend.png")

numeric_cols = [c for c in ["sales", "profit", "quantity", "discount"] if c in df.columns]
plt.figure(figsize=(8, 6))
sns.heatmap(df[numeric_cols].corr(), annot=True, cmap="RdYlGn", center=0, fmt=".2f")
plt.title("Correlation Between Numeric Measures", weight="bold")
save_chart("05_correlation_heatmap.png")

plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x="sales", y="profit", hue="category", alpha=0.65)
plt.axhline(0, color="black", linewidth=0.8)
plt.title("Revenue vs. Profit - Spotting Loss-Making Orders", weight="bold")
plt.xlabel("Revenue ($)")
plt.ylabel("Profit ($)")
save_chart("06_revenue_vs_profit.png")


# interactive version for the portfolio / write-up
fig = px.bar(
    category_summary,
    x="category",
    y="sales",
    color="profit",
    text_auto=".2s",
    color_continuous_scale="RdYlGn",
    title="Interactive Category Revenue and Profit",
    labels={"sales": "Revenue ($)", "profit": "Profit ($)", "category": "Category"},
    hover_data={"profit_margin_pct": ":.2f", "orders": ":,.0f"},
)
fig.update_layout(template="plotly_white", title_x=0.5)
fig.write_html(FIGURES_DIR / "interactive_category_performance.html")
fig.show()


write_business_insights(df, category_summary, product_summary, monthly)

print("\nDone. Check the figures/ and tables/ folders for everything to use in the portfolio.")
