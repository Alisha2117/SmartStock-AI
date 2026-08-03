from pathlib import Path

# -----------------------------
# Project Information
# -----------------------------
PROJECT_NAME = "SmartStock AI"
COMPANY_NAME = "NovaMart"

# -----------------------------
# Dataset Size
# -----------------------------
TOTAL_PRODUCTS = 5000
TOTAL_STORES = 500
TOTAL_SUPPLIERS = 200
TOTAL_CUSTOMERS = 200000

# -----------------------------
# Date Range
# -----------------------------
START_DATE = "2023-01-01"
END_DATE = "2025-12-31"

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DATA = BASE_DIR / "data" / "raw"
CLEAN_DATA = BASE_DIR / "data" / "cleaned"
PROCESSED_DATA = BASE_DIR / "data" / "processed"

RAW_DATA.mkdir(parents=True, exist_ok=True)
CLEAN_DATA.mkdir(parents=True, exist_ok=True)
PROCESSED_DATA.mkdir(parents=True, exist_ok=True)