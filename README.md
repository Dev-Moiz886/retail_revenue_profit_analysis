# 📊 Retail Revenue & Profit Analysis — Turning Raw Sales Data Into Real Business Decisions

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Cleaning-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557C?style=for-the-badge)
![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

Every retail business sits on top of thousands of transaction rows, and buried inside those rows is the answer to a question every owner keeps asking: **which products are actually making money, and which ones are quietly draining it?**

This project answers exactly that. Feed it a Superstore-style sales dataset, and it cleans the mess, digs through every order, and hands back a full profit story — categories ranked by performance, top-selling products, month-by-month trends, and a plain-English business report that reads like it was written by an analyst, not a machine.

No dashboards to configure, no manual pivot tables. Just run one script and the numbers do the talking.

## 🎯 What This Project Solves

Raw retail exports are almost never analysis-ready. Column names are inconsistent, dates arrive as text, discounts and quantities have gaps, and duplicate rows sneak in. Before anyone can trust a single number, that mess has to be fixed first.

This project handles that entire journey — from a messy `.xls`/`.xlsx`/`.csv` file straight through to a finished, chart-backed report — without a single manual spreadsheet edit.

## 🚀 Key Features

- **🧹 Automated Data Cleaning** — standardizes column names, strips whitespace, fixes blank/None values, parses dates, converts numeric fields, and removes duplicates automatically.
- **🛡️ Data Quality Reporting** — tracks exactly how many rows were loaded, how many duplicates were removed, and how many were dropped for missing essentials, so nothing gets cleaned silently.
- **📈 Feature Engineering on Autopilot** — generates year, month, quarter, and year-month fields, plus a calculated profit margin percentage and a Profitable / Loss-making / Break-even tag for every single order.
- **🏆 Category & Product Breakdown** — ranks every category and product by revenue and profit so the best and worst performers are obvious at a glance.
- **📆 Monthly Trend Tracking** — calculates month-over-month revenue growth to catch seasonal spikes and slow periods.
- **🖼️ Six Ready-to-Use Charts** — revenue by category, profit by category, top 10 products, monthly trend, a correlation heatmap, and a revenue-vs-profit scatter plot to spot loss-making orders instantly.
- **🌐 One Interactive Plotly Chart** — an HTML chart you can open in a browser and hover through, perfect for presentations or a portfolio.
- **🩺 Auto-Generated Business Insights** — the script writes an actual insights report (`business_insights.txt`) in plain language, complete with recommended next actions, not just raw numbers.

## ⚙️ How The Pipeline Works

**1. Load the raw file**
The script reads the dataset from `data/raw/`, works with `.csv`, `.xlsx`, or `.xls`, and falls back to the first sheet if the expected sheet name isn't found.

**2. Clean it properly**
Column names get converted to snake_case, text fields get trimmed and normalized, dates get parsed, numeric columns get coerced, exact duplicates get dropped, and rows missing critical fields (sales, profit, order date, product name, category) get removed. Quantity and discount gaps get filled with the median instead of just being deleted.

**3. Engineer the features that matter**
Once the data is clean, the script adds time-based fields (year, month, quarter) and calculates profit margin percentage plus a profit status label for every order.

**4. Calculate the core KPIs**
Total revenue, total profit, overall profit margin, order count, unique customers, and average order value — the numbers every retail report needs first.

**5. Break it down by category and product**
Groups the data to show exactly which categories and products are pulling their weight and which ones are eating into margins.

**6. Track the trend over time**
Aggregates everything by month and calculates the percentage growth from one month to the next.

**7. Build the visuals**
Six static charts get saved automatically to `figures/`, plus one interactive HTML chart for deeper exploration.

**8. Write the business insights**
The final step reads through all the calculated numbers and writes a short, human-readable report — best category, weakest category, top product, how much revenue is coming from loss-making orders, and a set of recommended actions.

## 🧠 Tech Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Data Handling | Pandas, NumPy |
| Static Visualization | Matplotlib, Seaborn |
| Interactive Visualization | Plotly Express |
| File Handling | pathlib, re |
| Input Formats | CSV, XLSX, XLS |

## 📁 Project Structure

```text
retail-revenue-profit-analysis/
│
├── figures/
│   ├── profit/
│   │   ├── 02_profit_by_category.png
│   │   └── 03_top_products_by_revenue.png
│   ├── relationships/
│   │   ├── 05_correlation_heatmap.png
│   │   └── 06_revenue_vs_profit.png
│   └── revenue/
│       ├── 01_revenue_by_category.png
│       ├── 04_monthly_revenue_profit_trend.png
│       └── interactive_category_performance.html
│
├── reports/
│   └── retail_revenue_profit_report.pdf
│
├── tables/
│   ├── business_insights.txt
│   ├── category_performance.csv
│   ├── kpis.csv
│   ├── monthly_performance.csv
│   └── top_products.csv
│
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
└── retail_revenue_profit_analysis.py
```

## 🖼️ Sample Output

Here's what a run through the pipeline actually produces on a Superstore-style dataset. These numbers come from a sample run, so the exact figures will shift depending on the dataset used, but the structure of the output stays exactly the same.

**Key Performance Indicators**

| KPI | Value |
|---|---|
| Total Revenue | $861,819 |
| Total Profit | $46,736 |
| Profit Margin | 5.42% |
| Orders | 2,608 |
| Customers | 400 |
| Average Order Value | $330 |

**Category Performance**

| Category | Revenue | Profit | Margin |
|---|---|---|---|
| Technology | $485,784 | $55,799 | 11.49% |
| Office Supplies | $93,668 | $14,530 | 15.51% |
| Furniture | $282,367 | -$23,594 | -8.36% |

![Revenue by Category](figures/revenue/01_revenue_by_category.png)

![Profit by Category](figures/profit/02_profit_by_category.png)

![Top 10 Products by Revenue](figures/profit/03_top_products_by_revenue.png)

![Monthly Revenue and Profit Trend](figures/revenue/04_monthly_revenue_profit_trend.png)

![Correlation Heatmap](figures/relationships/05_correlation_heatmap.png)

![Revenue vs Profit Scatter](figures/relationships/06_revenue_vs_profit.png)

## 🩺 Auto-Generated Business Insights

This is the part that makes the project feel less like a script and more like an analyst. Once every number is calculated, the pipeline writes a short report straight into `tables/business_insights.txt`. A sample from a real run looks like this:

- Total revenue is $861,819 and total profit is $46,736 (5.4% overall margin).
- Technology is the highest-profit category, generating $55,799 at an 11.5% margin.
- Furniture has the lowest total profit at -$23,594 — its discounts and product mix need a closer look before more marketing spend goes there.
- Loss-making order lines make up 36.7% of total revenue, which is a big enough chunk to justify auditing discount policy.
- The report closes with five concrete recommended actions, from setting discount guardrails to breaking the analysis down further by region and segment.

## 📦 Installation

**1. Clone the repository**

```bash
git clone https://github.com/Dev-Moiz886/retail-revenue-profit-analysis.git
cd retail-revenue-profit-analysis
```

**2. Create a virtual environment**

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
```

**3. Install the dependencies**

```bash
pip install -r requirements.txt
```

**4. Add the dataset**

Download the "Sample - Superstore" dataset from Tableau Public (or use your own retail dataset with the same core columns) and place it inside `data/raw/`.

**5. Run the analysis**

```bash
python retail_revenue_profit_analysis.py
```

That single command cleans the data, prints the KPIs and category breakdown straight to the terminal, saves every chart to `figures/`, saves every summary table to `tables/`, and writes the business insights report — all in one run.

## 📋 Required Columns

The script needs at least these columns to work (any naming style is fine, they get standardized automatically):

- Sales
- Profit
- Order Date
- Product Name
- Category

Quantity and Discount are optional but recommended, and Order ID / Customer ID make the order and customer counts more accurate.

## 📤 What You Get After Running It

| Output | Location |
|---|---|
| Key performance indicators | `tables/kpis.csv` |
| Category performance table | `tables/category_performance.csv` |
| Top products by revenue | `tables/top_products.csv` |
| Monthly performance table | `tables/monthly_performance.csv` |
| Plain-English business report | `tables/business_insights.txt` |
| PDF business report | `reports/retail_revenue_profit_report.pdf` |
| Profit-related charts | `figures/profit/*.png` |
| Correlation & relationship charts | `figures/relationships/*.png` |
| Revenue & trend charts + interactive chart | `figures/revenue/` |

## 🔮 Future Improvements

- Break the analysis down further by region and customer segment
- Add a forecasting module to project next month's revenue
- Wrap the whole pipeline in a Streamlit dashboard for non-technical users
- Add automated PDF export of the business insights report
- Support multi-year comparison views

## ✍️ Author

**Abdul Moiz**

📧 Email: abdulmmoiz886@gmail.com

🔗 LinkedIn: https://www.linkedin.com/in/abdulmoiz28/

💻 GitHub: https://github.com/Dev-Moiz886
