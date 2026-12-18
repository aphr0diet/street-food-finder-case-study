# 6. Revenue metric tree

```mermaid
flowchart LR
    R[Monthly revenue] --> S[Consumer subscriptions]
    R --> V[Vendor subscriptions]
    R --> AD[Advertising]
    R --> D[Delivery commission]

    S --> S1[MAU] & S2[Premium conversion %] & S3[Foodie Pass price]
    V --> V1[Listed vendors] & V2[Paid share %] & V3[Featured Stall price]
    AD --> A1[MAU] & A2[Sessions / user] & A3[Ad slots / session] & A4[CPM] & A5[Fill rate]
    D --> D1[MAU] & D2[Delivery adoption %] & D3[Orders / delivery user] & D4[Avg order value] & D5[Commission %]
```

$$
\text{Revenue} = \underbrace{MAU\cdot c\cdot p}_{\text{consumer subs}} + \underbrace{N_v\cdot s\cdot p_v}_{\text{vendor subs}} + \underbrace{\tfrac{MAU\cdot k\cdot a}{1000}\cdot CPM\cdot f}_{\text{ads}} + \underbrace{MAU\cdot d\cdot o\cdot AOV\cdot \tau}_{\text{delivery}}
$$

## Launch scenario (single city, illustrative assumptions)

`model/metric_tree.py` evaluates the tree month by month using `model/assumptions.yaml`. These are planning assumptions, not observed data.

| Month | MAU | Vendors | Revenue (Rs) |
|---|---|---|---|
| 1 | 8,000 | 150 | ~40k |
| 12 | ~34k | ~520 | ~1.6 L |
| 24 | ~1.6 L | ~2,000 | ~7.6 L |

Sensitivity at month 24 (tornado, one leaf at a time): **MAU growth** and **delivery adoption** dominate, followed by commission rate and premium conversion. Ad CPM matters least. This is why the roadmap puts growth loops (trails, sharing) and the delivery partnership ahead of ad sales.

Use `notebooks/metric_tree_model.ipynb` to run the scenario, the tornado and a Monte Carlo over the uncertain leaves.
