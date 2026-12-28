from utils import load
from forecast_engine import forecast
from recommendation_engine import plan

def test_plan():
    stock, units = load()
    stock["Forecast"], rf, avg = forecast(units)
    assert rf >= 0 and avg >= 0 and (stock.Forecast >= 0).all()
    result = plan(stock, 1)
    assert (result.Order >= 0).all()
    assert (result.Order <= (result.Maximum_Stock - result.Current_Stock).clip(lower=0)).all()
    assert (plan(stock, 3).Order >= result.Order).all()
