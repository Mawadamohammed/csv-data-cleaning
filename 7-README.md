# Messy Sales CSV Cleaning with pandas

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-data%20cleaning-150458?logo=pandas&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-notebook-F37626?logo=jupyter&logoColor=white)
![Data](https://img.shields.io/badge/data-synthetic-lightgrey)

A step-by-step Jupyter notebook that turns a messy sales CSV into a clean, analysis-ready file. Every step prints a check, so you can see what changed and why. All data is **fake** and was created only for this demo.

## Overview
Real-world CSV files arrive with duplicates, inconsistent formats and missing values. This project cleans a 13-row sample file that contains the most common problems, and sets aside rows that cannot be trusted instead of guessing their values.

| Problem in the raw file | Example |
|---|---|
| Duplicate row | order `1002` appears twice |
| Extra spaces and mixed case | `"  ahmed ali "`, `SARA HASSAN` |
| Several date formats | `2026-01-05`, `05/01/2026`, `2026/01/07`, `08-01-2026` |
| Prices stored as text | `EGP 480`, `2,950` |
| Missing values | quantity, price, customer name |
| Invalid value | quantity `-1` |
| Text instead of a date | `not available` |

## Features
- Removes exact duplicate rows
- Standardizes names and cities (spaces, capital letters)
- Converts prices and quantities to numbers
- Parses four date formats into one
- Sends rows with missing or invalid quantity, price or date to a separate review file
- Adds a `total` column (`quantity x price`)
- Ends with a sanity check that no row was lost

## Sample output
Rows accounted for: `13 raw = 1 duplicate + 8 clean + 4 needs review`.

| order_id | customer_name | city | order_date | product | quantity | price | total |
|---|---|---|---|---|---|---|---|
| 1001 | Ahmed Ali | Cairo | 2026-01-05 | Laptop Bag | 2 | 350.0 | 700.0 |
| 1002 | Sara Hassan | Giza | 2026-01-05 | Mouse | 1 | 120.5 | 120.5 |
| 1003 | Omar Khaled | Alexandria | 2026-01-07 | Keyboard | 3 | 480.0 | 1440.0 |
| ... | | | | | | | |

Full results are in [`data/clean_sales.csv`](data/clean_sales.csv) (8 rows) and [`data/needs_review.csv`](data/needs_review.csv) (4 rows).

## Installation
```bash
git clone https://github.com/Mawadamohammed/csv-data-cleaning.git
cd csv-data-cleaning
pip install -r requirements.txt
```

## Usage
```bash
python make_sample_data.py        # recreates data/messy_sales.csv
jupyter notebook data_cleaning.ipynb
```
Run the cells from top to bottom. The notebook writes `data/clean_sales.csv` and `data/needs_review.csv`.

## Tech stack
Python, pandas, Jupyter Notebook.

## Project structure
```
csv-data-cleaning/
├── data/
│   ├── messy_sales.csv      # raw input (fake)
│   ├── clean_sales.csv      # cleaned output
│   └── needs_review.csv     # rows a human should check
├── data_cleaning.ipynb      # the step-by-step notebook
├── make_sample_data.py      # creates the messy sample file
├── requirements.txt
└── README.md
```

## Decisions and limits
- A missing customer name becomes `Unknown`. A missing or invalid quantity, price or date is **not** guessed: the row goes to review. A different client may want different rules.
- Day-first dates (`05/01/2026` means 5 January) are assumed for slash and dash formats.
- This is a small demo, not a production pipeline.
