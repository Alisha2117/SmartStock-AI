import inventory_ai
from utils import load
from recommendation_engine import plan
from streamlit.testing.v1 import AppTest
from pathlib import Path

def test_local_edit(tmp_path, monkeypatch):
    monkeypatch.setattr(inventory_ai, "ROOT", tmp_path)
    assert inventory_ai.changes("P00001", 0) == {"P00001": 0}
    assert inventory_ai.changes() == {"P00001": 0}
    assert inventory_ai.changes("P00001") == {}

def test_stock_limits():
    stock, _ = load()
    stock["Forecast"] = 10000
    rows = plan(stock, 3)
    assert (rows.Order == (rows.Maximum_Stock - rows.Current_Stock).clip(lower=0)).all()

def test_app(tmp_path, monkeypatch):
    monkeypatch.setattr(inventory_ai, "ROOT", tmp_path)
    page = AppTest.from_file(str(Path(__file__).with_name("app.py")), default_timeout=90).run()
    assert not page.exception
    assert len(page.dataframe[0].value) == 99
    sku = page.selectbox[0].value
    original = page.number_input[0].value
    page.number_input[0].set_value(0)
    page.button[0].click().run()
    assert inventory_ai.changes()[sku] == 0
    page.button[1].click().run()
    assert page.number_input[0].value == original
    assert inventory_ai.changes() == {}
    page.checkbox[0].check().run()
    assert (page.dataframe[0].value.Order > 0).all()
    assert not page.exception

def test_no_future_data():
    from forecast_engine import features
    import numpy as np
    _, units = load()
    a = units.to_numpy().copy()
    first = features(a, 30, 7)
    a[:, 30:] = 100000
    np.testing.assert_array_equal(first, features(a, 30, 7))
