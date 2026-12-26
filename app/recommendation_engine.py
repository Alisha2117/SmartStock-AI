import numpy as np

def plan(stock, months):
    rows = stock.copy()
    target = np.minimum(rows.Maximum_Stock, np.maximum(
        rows.Reorder_Level + 1, rows.Minimum_Stock + np.ceil(months * rows.Forecast)))
    rows["Order"] = (target - rows.Current_Stock).clip(lower=0).astype(int)
    rows["Cost_INR"] = rows.Order * rows.Cost_Price
    rows["Status"] = np.select([rows.Order > 0, rows.Current_Stock > rows.Maximum_Stock],
                               ["Reorder", "Above max"], default="Covered")
    return rows.sort_values("Order", ascending=False)
