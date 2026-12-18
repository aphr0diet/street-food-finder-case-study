"""Revenue metric tree for Street Food Finder.

    Revenue = Consumer subscriptions + Vendor subscriptions + Advertising + Delivery commission

Every leaf is an assumption in model/assumptions.yaml; the tree is evaluated per
month for a single-city launch, then stressed with a Monte Carlo over the most
uncertain leaves.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import yaml

HERE = Path(__file__).parent


def load(path=HERE / "assumptions.yaml"):
    return yaml.safe_load(open(path))


def evaluate(a, month):
    """Evaluate every node of the tree for a given month (1-indexed)."""
    grow = lambda base, g: base * (1 + g) ** (month - 1)  # noqa: E731
    mau = min(grow(a["mau_month1"], a["mau_growth"]), a["mau_cap"])
    vendors = min(grow(a["vendors_month1"], a["vendor_growth"]), a["vendor_cap"])

    consumer_subs = mau * a["premium_conversion"] * a["premium_price"]
    vendor_paid = vendors * a["vendor_paid_share"]
    vendor_subs = vendor_paid * a["vendor_price"]
    impressions = mau * a["sessions_per_user"] * a["ad_slots_per_session"]
    ads = impressions / 1000 * a["cpm"] * a["ad_fill_rate"]
    orders = mau * a["delivery_adoption"] * a["orders_per_delivery_user"]
    gmv = orders * a["avg_order_value"]
    delivery = gmv * a["commission_rate"]

    return {
        "month": month, "mau": mau, "vendors": vendors, "paid_vendors": vendor_paid,
        "consumer_subscriptions": consumer_subs, "vendor_subscriptions": vendor_subs,
        "impressions": impressions, "advertising": ads, "delivery_orders": orders, "gmv": gmv,
        "delivery_commission": delivery,
        "revenue": consumer_subs + vendor_subs + ads + delivery,
    }


def projection(a, months=24):
    return pd.DataFrame([evaluate(a, m) for m in range(1, months + 1)]).set_index("month")


def monte_carlo(a, month=24, n=10_000, seed=0):
    """Vary the most uncertain leaves (triangular around the base case) and record revenue."""
    rng = np.random.default_rng(seed)
    keys = a["uncertain_leaves"]
    rows = []
    for _ in range(n):
        b = dict(a)
        draw = {}
        for k, (lo, hi) in keys.items():
            draw[k] = rng.triangular(lo, a[k], hi)
            b[k] = draw[k]
        rows.append({**draw, "revenue": evaluate(b, month)["revenue"]})
    return pd.DataFrame(rows)


def tornado(a, month=24):
    """One-at-a-time swing of revenue between each leaf's low and high value."""
    base = evaluate(a, month)["revenue"]
    rows = []
    for k, (lo, hi) in a["uncertain_leaves"].items():
        r_lo = evaluate({**a, k: lo}, month)["revenue"]
        r_hi = evaluate({**a, k: hi}, month)["revenue"]
        rows.append({"leaf": k, "low": r_lo - base, "high": r_hi - base, "swing": abs(r_hi - r_lo)})
    return pd.DataFrame(rows).sort_values("swing", ascending=False), base
