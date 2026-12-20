# Exploratory Data Analysis (EDA) on Hotel Booking Demand

An end-to-end data analysis project covering data preparation, exploratory data analysis (EDA), data visualization, and an interactive Streamlit dashboard for the **Hotel Booking Demand** dataset (https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand).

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

## How to Run
1. Clone or download the repo: git clone [https://github.com/Hexxennacht/eda-hotel-booking.git](https://github.com/Hexxennacht/eda-hotel-booking.git) && cd eda-hotel-booking
2. Install dependencies: pip install -r requirements.txt
3. Run notebook: open notebook.ipynb in Colab / Jupyter / VS Code, load hotel_bookings.csv, and run all cells.
4. Run dashboard: streamlit run dashboard.py
5. Open http://localhost:8501 in your browser.

## Key Insights
- Q1: City Hotel cancellation rate is higher (30.04%) than Resort Hotel (23.48%).
- Q2: Booking volume peaks in August (11,257; median ADR 140.00) and is lowest in January (4,693; median ADR 70.00).
