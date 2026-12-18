"""Summarise raw survey responses (schema in data/survey_template.csv).

    python model/survey_analysis.py data/responses.csv
"""
import sys

import pandas as pd


def summarise(df: pd.DataFrame) -> dict:
    n = len(df)
    out = {"n": n}
    for col in ["discovery_channel", "top_concern", "would_use_app", "age_band", "occupation"]:
        if col in df:
            vc = df[col].value_counts()
            out[col] = pd.DataFrame({"count": vc, "share": (vc / n).round(3)})
    if "preferred_features" in df:
        feats = df["preferred_features"].dropna().str.split(";").explode().str.strip()
        out["features"] = feats.value_counts().to_frame("mentions")
    if "willing_to_pay_monthly_inr" in df:
        out["wtp"] = df["willing_to_pay_monthly_inr"].describe()
    return out


if __name__ == "__main__":
    res = summarise(pd.read_csv(sys.argv[1]))
    for k, v in res.items():
        print(f"\n== {k} ==\n{v}")
