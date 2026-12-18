import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "model"))
from metric_tree import evaluate, load, projection, tornado  # noqa: E402


def test_revenue_is_sum_of_streams():
    a = load()
    r = evaluate(a, 6)
    assert r["revenue"] == pytest.approx(r["consumer_subscriptions"] + r["vendor_subscriptions"]
                                         + r["advertising"] + r["delivery_commission"])


def test_caps_respected():
    a = load()
    p = projection(a, 60)
    assert p.mau.max() <= a["mau_cap"] and p.vendors.max() <= a["vendor_cap"]


def test_tornado_signs():
    t, base = tornado(load(), 24)
    assert (t.low <= 0).all() and (t.high >= 0).all() and base > 0
