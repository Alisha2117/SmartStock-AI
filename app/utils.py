from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

def load():
    folder = ROOT / "data" / "raw"
    sales, inv, products = [pd.read_csv(folder / (name + ".csv"))
                            for name in ("sales", "inventory", "products")]
    sales["Sale_Date"] = pd.to_datetime(sales.Sale_Date, errors="raise")
    if sales[["Invoice_ID","Sale_Date","Product_ID","Quantity","Total_Amount"]].isna().any().any():
        raise ValueError("Incomplete sales record")
    if sales.Invoice_ID.duplicated().any() or (sales.Quantity <= 0).any():
        raise ValueError("Expected one positive sale per invoice")
    stock = inv.merge(products[["Product_ID","Cost_Price"]], how="left",
                      on="Product_ID", validate="one_to_one").set_index("Product_ID")
    if stock.isna().any().any() or not sales.Product_ID.isin(stock.index).all():
        raise ValueError("Missing inventory or catalog details")
    if (stock.Current_Stock < 0).any() or (stock.Maximum_Stock < stock.Minimum_Stock).any():
        raise ValueError("Check stock limits")
    month = sales.Sale_Date.dt.to_period("M")
    calendar = pd.period_range(month.min(), month.max(), freq="M")
    if len(calendar) < 20:
        raise ValueError("Supply at least 20 months of sales")
    units = sales.groupby(["Product_ID", month]).Quantity.sum().unstack()
    return stock, units.reindex(index=stock.index, columns=calendar).fillna(0)
