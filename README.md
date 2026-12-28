# SmartStock AI

Plan replenishment for 99 products across stores. Open index.html for the offline January 2026 snapshot, or run the local Streamlit app for persistent edits and updated CSVs.

## Run locally with Python 3.12

From this folder in an activated virtual environment run

    python -m pip install -r requirements-app.txt
    python -m pytest app
    python -m streamlit run app/app.py

Select a product, change its on-hand quantity and save. Reload to verify the change, or restore the original quantity. SQLite stores local overrides by product ID in local_stock.sqlite3. The source inventory stays intact. Use this app locally for a single operator. Changes do not sync to suppliers or other users.

## Data and method

The included synthetic data covers January 2023 to December 2025. Use complete months of sales with one positive transaction per invoice. The app reads sales.csv, inventory.csv and products.csv under data/raw. Missing months for a product count as zero demand. Inventory is an undated snapshot. No customer contact details are needed.

The random forest learns from prior sales, rolling averages, the same month one year ago and month of year. A six-month chronological validation compares one-step forecasts against a trailing 12-month mean. Lower mean absolute error selects the model. It is then refit through the final available month. This is a selection score, not an independent estimate of future performance.

Reorder to the larger of reorder level plus one and minimum plus forecast demand for the cover period, capped at maximum. The 2–3 month options assume constant monthly demand. Costs use catalog cost prices. Review orders for pending shipments and lead times.

The offline version uses a separate JavaScript forest and embedded aggregates. Its forecast can differ from scikit-learn. At one month of cover it recommends 571 units across 16 products. Its edits last until reload. The Python app reads the CSVs again on each run.

## Optional generator

In the full repository only, main.py regenerates synthetic data and overwrites CSVs. Use a separate copy and install requirements.txt before running it. It is unnecessary for the dashboard. Existing SQLite overrides and the offline snapshot do not automatically refresh when the generator runs.
