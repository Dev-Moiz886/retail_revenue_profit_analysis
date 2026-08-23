# 📊 Retail Revenue & Profit Analysis

<p align="center">
  <strong>A complete Python-based retail analytics project for understanding revenue, profitability, product performance, and business trends.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/NumPy-Numerical%20Computing-013243?logo=numpy&logoColor=white" alt="NumPy">
  <img src="https://img.shields.io/badge/Matplotlib-Visualization-11557C" alt="Matplotlib">
  <img src="https://img.shields.io/badge/Seaborn-Visualization-4C72B0" alt="Seaborn">
  <img src="https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?logo=plotly&logoColor=white" alt="Plotly">
</p>

<p align="center">
  <em>Data Cleaning • Exploratory Analysis • KPI Analysis • Profitability • Visualization • Business Insights</em>
</p>

---

## 📌 Project Overview

**Retail Revenue & Profit Analysis** is an end-to-end data analytics project built with Python using the **Sample Superstore** retail dataset.

The project transforms raw retail transaction data into a structured analytical dataset and then evaluates business performance from multiple perspectives, including:

- Revenue and profit performance
- Profit margins
- Category performance
- Product performance
- Monthly revenue and profit trends
- Loss-making transactions
- Relationships between sales, profit, quantity, and discount
- Actionable business observations

The project is designed not only to produce charts, but to follow a complete analytics workflow:

**Raw Data → Cleaning → Feature Engineering → KPI Analysis → Business Analysis → Visualization → Insights**

---

## 🎯 Objectives

The main objectives of this project are to:

1. Prepare the raw retail dataset for reliable analysis.
2. Measure the company's overall revenue and profitability.
3. Identify high-performing and low-performing product categories.
4. Identify products generating the highest revenue.
5. Analyze revenue and profit trends over time.
6. Detect loss-making order lines.
7. Examine relationships between key numerical variables.
8. Generate structured outputs that can support business decision-making.

---

## 🔎 Key Business Questions

This analysis focuses on practical questions such as:

- What is the total revenue generated?
- What is the total profit and overall profit margin?
- How many orders and customers are represented in the dataset?
- What is the average order value?
- Which category generates the highest profit?
- Which category has the weakest profitability?
- Which products generate the highest revenue?
- How does revenue and profit change month by month?
- How significant are loss-making order lines?
- What relationship exists between revenue and profit?
- Which areas deserve further investigation before making pricing, marketing, or inventory decisions?

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| **Python** | Core programming and analysis |
| **Pandas** | Data loading, cleaning, transformation, aggregation |
| **NumPy** | Numerical calculations and feature engineering |
| **Matplotlib** | Static data visualization |
| **Seaborn** | Statistical visualization |
| **Plotly Express** | Interactive visualization |
| **Jupyter Notebook** | Exploratory analysis and documentation |

---

## 📂 Project Structure

The repository is organized around the reproducible Python analysis script, generated outputs, data, and final report.

```text
retail_revenue_profit_analysis/
│
├── data/
│   ├── raw/
│   │   └── Sample - Superstore.xls
│   │
│   └── cleaned/
│       └── superstore_cleaned.csv
│
├── figures/
│   ├── revenue/
│   ├── profit/
│   └── relationships/
│
├── tables/
│   ├── category_performance.csv
│   ├── top_20_products.csv
│   ├── monthly_performance.csv
│   ├── kpis.csv
│   └── business_insights.txt
│
├── reports/
│   └── retail_revenue_profit_report.pdf
│
├── retail_revenue_profit_analysis.py
├── README.md
├── requirements.txt
└── .gitignore
```

> **Note:** The Python script creates the generated analysis outputs automatically. The exact output filenames should match the files currently committed to the repository.

---

## 🔄 Analysis Workflow

```text
                 ┌──────────────────────┐
                 │   Raw Superstore Data │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │    Data Loading      │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │    Data Cleaning     │
                 │  • Missing Values    │
                 │  • Duplicates        │
                 │  • Data Types        │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │ Feature Engineering  │
                 │ • Year / Month       │
                 │ • Quarter            │
                 │ • Profit Margin      │
                 │ • Profit Status      │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │     KPI Analysis     │
                 └──────────┬───────────┘
                            │
                 ┌──────────┴───────────┐
                 ▼                      ▼
       ┌──────────────────┐    ┌──────────────────┐
       │ Category Analysis│    │ Product Analysis │
       └────────┬─────────┘    └────────┬─────────┘
                │                       │
                └───────────┬───────────┘
                            ▼
                 ┌──────────────────────┐
                 │ Monthly Trend &     │
                 │ Relationship Analysis│
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │    Visualization     │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │  Business Insights   │
                 └──────────────────────┘
```

---

## 🧹 Data Preparation

The script performs several data-quality operations before analysis.

### Cleaning steps

- Standardizes column names using `snake_case`.
- Removes leading and trailing whitespace from text fields.
- Normalizes blank values.
- Converts date fields to datetime.
- Converts numerical fields to numeric types.
- Detects and removes exact duplicate rows.
- Removes rows missing essential analytical fields.
- Fills missing `quantity` and `discount` values using their median.
- Fills selected categorical/customer fields with `Unknown`.
- Reports the number of rows before and after cleaning.

The cleaned dataset is saved to:

```text
data/cleaned/superstore_cleaned.csv
```

---

## 🧮 Feature Engineering

Additional analytical features are created from the cleaned dataset.

| Feature | Description |
|---|---|
| `year` | Year extracted from the order date |
| `month` | Numeric month |
| `month_name` | Three-letter month name |
| `year_month` | Year-month period used for trend analysis |
| `quarter` | Quarter derived from the order date |
| `profit_margin_pct` | Profit as a percentage of sales |
| `profit_status` | Profitable, Loss-making, or Break-even |

The `profit_status` classification is based directly on the sign of profit:

- **Profitable** → profit > 0
- **Loss-making** → profit < 0
- **Break-even** → profit = 0

---

## 📈 Key Performance Indicators

The project calculates the following high-level KPIs:

| KPI | Description |
|---|---|
| **Total Revenue** | Sum of all sales |
| **Total Profit** | Sum of all profit |
| **Profit Margin** | Total profit as a percentage of total revenue |
| **Orders** | Unique orders when `order_id` is available |
| **Customers** | Unique customers when `customer_id` is available |
| **Average Order Value** | Total revenue divided by order count |

The results are exported to:

```text
tables/kpis.csv
```

---

## 🏷️ Category Performance

Each category is evaluated using:

- Total sales
- Total profit
- Number of orders
- Profit margin

The results are sorted by total profit to make category-level performance easier to compare.

Output:

```text
tables/category_performance.csv
```

This analysis helps identify categories that are not only strong in revenue, but also financially attractive from a profitability perspective.

---

## 📦 Product Performance

Products are analyzed using:

- Revenue
- Profit
- Quantity, when available
- Profit margin

The project ranks products by revenue and exports the top 20 products:

```text
tables/top_20_products.csv
```

A key principle of this analysis is that **high revenue does not automatically mean high profitability**. Products with strong sales but weak or negative margins should be investigated before increasing promotional or inventory investment.

---

## 📅 Monthly Performance

Monthly analysis evaluates:

- Revenue
- Profit
- Month-over-month revenue growth

Output:

```text
tables/monthly_performance.csv
```

This makes it possible to identify changes in business performance over time and provides a basis for investigating seasonal patterns.

---

## 📊 Visualizations

The project generates six main static visualizations:

### 1. Revenue by Category
Shows the revenue contribution of each product category.

### 2. Profit by Category
Compares category-level profitability and highlights negative-profit categories.

### 3. Top 10 Products by Revenue
Ranks the highest-revenue products while using profit as an additional visual dimension.

### 4. Monthly Revenue & Profit Trend
Shows how revenue and profit change over time.

### 5. Correlation Heatmap
Examines relationships among available numerical variables such as:

- Sales
- Profit
- Quantity
- Discount

### 6. Revenue vs. Profit
Visualizes the relationship between sales and profit and helps identify loss-making transactions.

Generated charts are stored in:

```text
figures/
```

The project also generates an interactive Plotly visualization:

```text
figures/interactive_category_performance.html
```

---

## 💡 Automated Business Insights

The analysis script automatically generates a business-insights file based on the calculated results.

It evaluates:

- Total revenue and profit
- Overall profit margin
- Highest-profit category
- Highest-revenue product
- Lowest-profit category
- Revenue associated with loss-making order lines
- Revenue movement between the first and last month

The script also produces recommended areas for further investigation, including:

1. Prioritizing consistently profitable categories and products.
2. Establishing discount guardrails for loss-making products.
3. Reviewing high-revenue but low-margin products.
4. Considering recurring monthly and quarterly demand patterns.
5. Further breaking down results by region, segment, and sub-category.

Output:

```text
tables/business_insights.txt
```

---

## 📋 Data Quality Reporting

The script tracks important data-quality metrics during cleaning, including:

- Rows loaded
- Exact duplicates removed
- Rows removed due to missing essential fields
- Rows remaining after cleaning
- Remaining missing values

This makes the transformation process more transparent and reproducible.

---

## 🚀 Getting Started

### Prerequisites

Make sure Python is installed on your system.

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/retail-revenue-profit-analysis.git
cd retail-revenue-profit-analysis
```

### 2. Create a virtual environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add the raw dataset

Place the Superstore Excel file at:

```text
data/raw/Sample - Superstore.xls
```

The script expects the `Orders` sheet by default. If the sheet is not found, it falls back to the first sheet.

### 5. Run the analysis

```bash
python retail_revenue_profit_analysis.py
```

The script will create/update the cleaned dataset and analysis outputs.

---

## 📤 Generated Outputs

After a successful run, the project produces analytical assets such as:

```text
data/cleaned/
└── superstore_cleaned.csv

tables/
├── kpis.csv
├── category_performance.csv
├── top_20_products.csv
├── monthly_performance.csv
└── business_insights.txt

figures/
├── 01_revenue_by_category.png
├── 02_profit_by_category.png
├── 03_top_products_by_revenue.png
├── 04_monthly_revenue_profit_trend.png
├── 05_correlation_heatmap.png
├── 06_revenue_vs_profit.png
└── interactive_category_performance.html
```

---

## 📁 Supporting Files

### Python Script

The main reproducible analysis pipeline is:

```text
retail_revenue_profit_analysis.py
```

### Report

The final project report is stored at:

```text
reports/retail_revenue_profit_report.pdf
```

### Requirements

Python dependencies are listed in:

```text
requirements.txt
```

---

## 🔁 Reproducibility

The project is designed so that the analysis can be reproduced from the raw dataset.

The main pipeline:

1. Loads the raw dataset.
2. Validates required columns.
3. Cleans and transforms the data.
4. Creates analytical features.
5. Calculates KPIs.
6. Generates category, product, and monthly summaries.
7. Produces visualizations.
8. Generates business insights.
9. Saves the resulting datasets and visualizations to the project directories.

This approach keeps the analysis repeatable instead of relying on manually edited results.

---

## ⚠️ Important Data Note

The numerical results are intentionally **not hard-coded in this README**.

They are calculated directly from the dataset when the analysis script runs. This prevents the documentation from becoming inconsistent with the actual data and makes the repository easier to reproduce with the intended input dataset.

---

## 📌 Project Status

**Status:** Completed

The repository contains the complete analysis workflow, source code, analytical outputs, visualizations, notebook, and project report.

---

## 👨‍💻 Author

**Abdul Moiz**

Computer Science Student | Python | Data Analytics | Machine Learning

---

## ⭐ Why This Project Matters

This project demonstrates more than basic Python plotting. It shows an end-to-end data analytics workflow involving:

**Data Preparation → Analytical Thinking → KPI Development → Business Analysis → Visualization → Insight Generation**

The main focus is to turn raw retail transaction data into information that can support better decisions around **products, categories, profitability, discounts, and business trends**.

---

## 📄 License

This project is intended for **educational, portfolio, and data-analysis purposes**.
