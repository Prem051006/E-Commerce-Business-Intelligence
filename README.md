# E-Commerce Business Intelligence

An end-to-end analytics portfolio project built with Python, SQLite, SQL, and Streamlit. It explores the Brazilian E-Commerce Public Dataset by Olist, covering sales, customer behavior, product mix, delivery performance, and customer reviews.

## Dashboard preview

The images below are static previews generated from the included dataset. Run the interactive dashboard locally with `streamlit run app.py`; it uses the cleaned CSV files in `data/cleaned/`.

![Dashboard overview](screenshots/dashboard_overview.png)

![Top product categories](screenshots/product_categories.png)

![Delivery and review comparison](screenshots/delivery_reviews.png)

## Findings from the dataset

The following results are calculated from the included Olist records. Product sales are item prices before freight; the dataset covers orders placed from **4 September 2016 to 17 October 2018**.

- **Product sales total R$13.59 million** across 99,441 orders. Freight adds R$2.25 million and is reported separately.
- **Repeat purchasing is limited in this dataset:** 2,997 of 96,096 unique customers placed more than one order (3.1%).
- **Health & Beauty is the largest category**, with R$1.26 million in product sales (9.3% of total). No category accounts for more than one tenth of sales.
- **91.9% of delivered orders with both delivery dates available arrived by the estimated date.** Among rated delivered orders with delivery dates, on-time orders averaged 4.29/5 (88,163 orders) and late orders averaged 2.57/5 (7,661 orders). This is an association in the historical data, not evidence that delay alone caused lower scores.

The final months have incomplete item-level coverage, so the tail of the monthly sales trend should not be read as a full-period drop in demand. These historical findings describe this dataset, not the current Olist marketplace.

## What this project includes

- Data profiling and relationship analysis scripts
- Reproducible cleaning pipeline for the nine source tables
- SQLite database build and schema checks
- SQL sales queries
- Interactive Streamlit dashboard with date filters and sales, product, delivery, review, and customer views
- Dataset data dictionary in [`docs/data_dictionary.md`](docs/data_dictionary.md)

## Dataset

Download the **Brazilian E-Commerce Public Dataset by Olist** from [Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). It contains anonymized marketplace orders from 2016–2018. The prepared CSV files in `data/cleaned/` are derived from this dataset and are covered by its **CC BY-NC-SA 4.0** license; see [`DATA_LICENSE.md`](DATA_LICENSE.md). The project code is separately licensed under MIT. Check the source terms before reuse, redistribution, or commercial use.

Extract the source CSVs into `data/raw/` using their original filenames:

- `olist_customers_dataset.csv`
- `olist_geolocation_dataset.csv`
- `olist_order_items_dataset.csv`
- `olist_order_payments_dataset.csv`
- `olist_order_reviews_dataset.csv`
- `olist_orders_dataset.csv`
- `olist_products_dataset.csv`
- `olist_sellers_dataset.csv`
- `product_category_name_translation.csv`

The cleaned files required by the dashboard are included in `data/cleaned/`. The larger derived `geolocation.csv` is omitted because the dashboard does not use it; the cleaning script can regenerate it from the source geolocation table if needed. Raw source files and the generated SQLite database are excluded from Git to keep the repository lean. For a fresh data build, run the steps below.

## Setup

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
```

Activate the environment, then install dependencies:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# macOS / Linux
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the dashboard

```bash
streamlit run app.py
```

## Rebuild the data and SQLite database

After placing the source CSVs in `data/raw/`, run from the project root:

```bash
python python/04_data_cleaning.py
python python/05_load_sqlite.py
python python/06_run_sql_validation.py
python python/07_run_sql_analysis.py
```

Optional exploration scripts:

```bash
python python/01_data_profiling.py
python python/02_relationship_analysis.py
python python/03_customer_analysis.py
```

## Hosting

The dashboard is designed for Streamlit Community Cloud:

1. Push this repository to GitHub.
2. In Streamlit Community Cloud, create an app from the repository and select `app.py` as the entry point.
3. Use `requirements.txt` for dependencies.
4. Confirm the app loads with the included cleaned data before sharing the public app URL.

The cleaned CSVs are committed so the hosted dashboard has its inputs. Their non-commercial ShareAlike license also applies to the hosted data and derivatives. Avoid committing raw source files, credentials, or the generated SQLite database. The repository includes a `.gitignore` for those items.

## Metrics and definitions

- **Product sales:** sum of item `price`; excludes freight.
- **Freight:** sum of item `freight_value`.
- **Gross item value:** product price plus freight.
- **Average order value:** product sales divided by distinct orders in the selected period.
- **Repeat customer:** a `customer_unique_id` with more than one order in the selected date and state filters.
- **On-time delivery:** delivered orders with actual delivery on or before the estimated date. Undelivered/cancelled orders are not included in that rate.

Amounts are in Brazilian reais (R$). Values represent this historical dataset and should not be interpreted as current marketplace performance.

## Project structure

```text
.
├── app.py
├── data/
│   ├── cleaned/          # dashboard inputs; included under the dataset license
│   └── raw/              # downloaded source files; ignored by Git
├── docs/
│   └── data_dictionary.md
├── python/               # profiling, cleaning, SQLite, and analysis scripts
├── sql/                  # validation and sales analysis queries
├── requirements.txt
└── .streamlit/config.toml
```

## Licenses and attribution

Original project code is provided under the MIT License in [`LICENSE`](LICENSE). The Olist source data and its prepared derivatives have a separate license and attribution requirement described in [`DATA_LICENSE.md`](DATA_LICENSE.md).
