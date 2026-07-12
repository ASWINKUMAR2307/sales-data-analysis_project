Sales Data Analysis Project

A small Python/Pandas pipeline that cleans raw e-commerce sales data and turns it into ready-to-read summaries and charts — top customers, category performance, and monthly order trends.


✨ What it does


Cleans messy sales data — removes duplicate orders, strips/standardizes text fields, fills missing values, and parses an order date straight out of the order ID.
Enriches the data — maps each product to a category and estimates a sales amount from its listed "quality" tier.
Analyzes it — computes:

Top 5 customers by number of orders (with their total sales)
Category-wise sales summary (orders + revenue per category)
Monthly order trend



Visualizes it — saves matplotlib charts and CSV summaries for each of the analyses above.



📁 Project structure

sales-data-analysis_project/
├── clean_sales_data.py     # Cleans raw sales_data.csv → sales_data_cleaned.csv
├── analyze_sales.py         # Loads, enriches, analyzes, and charts the sales data
├── sales_data.csv           # Raw sales dataset
└── charts/                  # Output folder: generated charts + summary CSVs


Note: both scripts currently look for the input file at archive (1)/sales_data.csv relative to the script location (INPUT_PATH in each file). If you keep sales_data.csv in the repo root instead, either move it into an archive (1)/ subfolder or update INPUT_PATH in both scripts to point at the root file.




🧹 Data cleaning — clean_sales_data.py

Given a raw sales_data.csv, this script:


Drops fully duplicated rows and duplicate order_ids (keeping the first).
Normalizes blank strings and common "null" spellings (NA, N/A, null, none, etc.) to actual missing values.
Strips whitespace from text columns (order_name, quality, customer_name, city) and drops rows missing required fields (order_id, order_name, customer_name).
Title-cases customer names, city names, and quality tiers; fills missing quality/city with "Unknown".
Extracts an order_date from the order_id (expected format ORD-YYYYMMDD-...), dropping rows where that date can't be parsed.
Writes the cleaned result to sales_data_cleaned.csv.


Run it with:

bashpython clean_sales_data.py


📊 Analysis & charts — analyze_sales.py

This script loads the sales data, applies the same cleaning/date-extraction logic, then enriches each row with:


A category (via a built-in product → category lookup table covering Electronics, Home & Kitchen, Sports & Outdoors, Health & Beauty, Fashion, Office, and more)
An estimated sales amount (via a quality-tier → unit price lookup: Economy, Standard, Premium, New, Refurbished, Grade A/B, Open Box)


It then produces three analyses, each saved as both a CSV and a chart in charts/:

AnalysisCSV outputChart outputTop 5 customers by order counttop_5_customers.csvtop_5_customers.png (horizontal bar, sales $ annotated)Category-wise sales summarycategory_sales_summary.csvcategory_wise_sales.png (bar + line combo: revenue & order count)Monthly order trendmonthly_order_trend.csvmonthly_order_trend.png (filled line chart)

Run it with:

bashpython analyze_sales.py

The script also prints all three summary tables to the console.


🚀 Getting started

Prerequisites

bashpip install pandas matplotlib

Run the pipeline

bash# 1. Clean the raw data
python clean_sales_data.py

# 2. Analyze and generate charts
python analyze_sales.py

Charts and summary CSVs will appear in the charts/ folder.


📄 Expected input format

sales_data.csv should include at least these columns:

ColumnDescriptionorder_idUnique order identifier, formatted ORD-YYYYMMDD-... (date is parsed from this)order_nameProduct name (used to derive category)qualityProduct quality/condition tier (used to estimate sales amount)customer_nameCustomer namecityCustomer city


🛠️ Tech stack


Python 3
pandas — data cleaning & aggregation
matplotlib — chart generation



📌 Ideas for extending this project


 Replace the quality → price lookup table with real unit prices from the dataset, if available
 Add a CLI flag for the input/output paths instead of hardcoded Path values
 Add unit tests for the cleaning functions
 Publish an interactive dashboard (e.g. with Plotly/Streamlit) instead of static PNGs

