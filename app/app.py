import streamlit as st
from utils import load
from forecast_engine import forecast
from inventory_ai import changes
from recommendation_engine import plan

st.set_page_config(page_title="SmartStock AI", layout="wide")
st.title("SmartStock AI")
try:
    stock, units = load()
except (OSError, ValueError, KeyError) as exc:
    st.error(f"Check data/raw files. {exc}")
    st.stop()
stock["Forecast"], forest, baseline = st.cache_data(show_spinner="Evaluating demand")(forecast)(units)
st.caption(f"Next month {units.columns[-1]+1} · Synthetic data · All stores · "
           f"Six-month MAE in units — forest {forest:.2f}, average {baseline:.2f}. "
           f"Using {'forest' if forest < baseline else 'average'}.")
for sku, qty in changes().items():
    if sku in stock.index:
        stock.loc[sku,"Current_Stock"] = qty
months = st.sidebar.slider("Months of cover",1,3)
rows = plan(stock, months)
cats = st.sidebar.multiselect("Categories", sorted(stock.Category.unique()))
if cats:
    rows = rows[rows.Category.isin(cats)]
if st.sidebar.checkbox("Only show reorders"):
    rows = rows[rows.Order > 0]
a,b,c = st.columns(3)
a.metric("Units in stock", int(rows.Current_Stock.sum()))
b.metric("Units to order", int(rows.Order.sum()))
c.metric("Order cost", f"₹{rows.Cost_INR.sum():,.0f}")
st.dataframe(rows.round(2))
st.download_button("Export plan", rows.to_csv(), "plan.csv", "text/csv")
if rows.empty:
    st.info("No matching items")
    st.stop()
sku = st.selectbox("Inspect product", rows.index.tolist(),
                   format_func=lambda k: k+" · "+stock.loc[k,"Product_Name"])
series = units.loc[sku].copy()
series.index = series.index.to_timestamp()
st.bar_chart(series)
st.caption("Monthly sales in units. Local stock edits persist in SQLite. Source CSV files remain unchanged.")
value = st.number_input("On hand", min_value=0, value=int(stock.loc[sku,"Current_Stock"]), key=f"{sku}_{int(stock.loc[sku, 'Current_Stock'])}")
if st.button("Save stock"):
    changes(sku, value)
    st.rerun()
if st.button("Restore original stock"):
    changes(sku)
    st.rerun()
