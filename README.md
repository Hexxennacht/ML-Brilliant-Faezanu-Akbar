# Exploratory Data Analysis (EDA) on Hotel Booking Demand

An end-to-end data analysis project covering data preparation, exploratory data analysis (EDA), data visualization, and an interactive Streamlit dashboard for the **Hotel Booking Demand** dataset.

## Project Overview
This project examines booking behavior across **City Hotel** and **Resort Hotel** properties to support operational and revenue decision-making—focusing on cancellation risk (Q1) and monthly seasonality alongside median pricing (Q2). Machine learning is intentionally not applied so that decisions remain transparent and auditable from `df_clean`.

## Dataset
- **Source:** Hotel Booking Demand (`hotel_bookings.csv`; raw shape: 119,390 rows × 32 columns)
- **Data Wrangling & Cleaning:**
  - Handled missing values (`children`, `agent`, `company` imputed with `0`; `country` filled with `"Unknown"`)
  - Removed 31,994 exact duplicate rows and 1 negative ADR record (`adr < 0`)
  - Engineered helper fields (`total_nights`, `total_guests`, `arrival_date`)
- **Cleaned Dataset (`df_clean`):** **87,395 rows**, **35 columns**, **0 missing values**
- **Logged Anomalies (retained for auditability):** 1 extreme ADR outlier (`5400.0`) and 166 records with `total_guests == 0`

## Repository Structure
- `notebook.ipynb` — End-to-end theoretical notes, data wrangling, EDA, and visualizations
- `dashboard.py` — Streamlit dashboard displaying key KPIs, Q1/Q2 charts, and insights
- `requirements.txt` — Python dependencies required to run the notebook and dashboard
- `README.md` — Project documentation
