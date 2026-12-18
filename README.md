# Street Food Finder — Product Case Study

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/street-food-finder-case-study/blob/main/notebooks/metric_tree_model.ipynb)
[![tests](https://github.com/YOUR_USERNAME/street-food-finder-case-study/actions/workflows/tests.yml/badge.svg)](https://github.com/YOUR_USERNAME/street-food-finder-case-study/actions/workflows/tests.yml)

A product case study for an app that helps people find **trusted street-food stalls** and helps vendors get discovered. It goes from user research to segments, an MVP scope, user flows and wireframes, and finally a revenue metric tree with a sensitivity model.

## TL;DR

| | |
|---|---|
| **Problem** | People pick street food through friends and family (**36%**) and social media (**32%**). The top barriers are **hygiene** and **hard-to-find stalls** (survey, n = 22, plus 1:1 interviews). |
| **Segments** | Tourists · urban food enthusiasts · vendors |
| **MVP** | Vendor listings · location search and map · reviews · vendor self-onboarding (hygiene badge next) |
| **North star** | Stall visits driven per month |
| **Monetisation** | Consumer subscription (Foodie Pass) + vendor subscription (Featured Stall) + ads + delivery commissions |
| **Key sensitivity** | Month-24 revenue depends mainly on MAU growth and delivery adoption, so growth loops and the delivery partnership come before ad sales |

<p align="center"><img src="wireframes/overview.png" width="100%"/></p>

## Contents

| # | Document | What's inside |
|---|---|---|
| 1 | [Research plan](docs/01_research_plan.md) | Objectives, survey instrument, interview guides |
| 2 | [Research findings](docs/02_research_findings.md) | Survey results, synthesis, implications |
| 3 | [Segments & personas](docs/03_segments_and_personas.md) | 3 segments, jobs to be done, personas |
| 4 | [PRD](docs/04_prd.md) | Goals and non-goals, MVP scope, user stories with acceptance criteria, RICE, metrics, risks |
| 5 | [User flows](docs/05_user_flows.md) | Consumer, vendor-onboarding and tourist-trail flows (Mermaid) |
| 6 | [Metric tree](docs/06_metric_tree.md) | Revenue tree, launch scenario, tornado sensitivity |
| 7 | [Roadmap](docs/07_roadmap.md) | Phases with exit criteria |
| – | [Wireframes](wireframes/) | Low-fi SVGs: explore, map, stall page, vendor onboarding |
| – | [Model](model/) | `metric_tree.py` + `assumptions.yaml`; `survey_analysis.py` for raw responses |

## Metric tree

```mermaid
flowchart LR
    R[Monthly revenue] --> S[Consumer subscriptions<br/>MAU × conversion × price]
    R --> V[Vendor subscriptions<br/>vendors × paid share × price]
    R --> AD[Advertising<br/>impressions ÷ 1000 × CPM × fill]
    R --> D[Delivery commission<br/>orders × AOV × take rate]
```

## Run the model

```bash
pip install -r requirements.txt
python -c "import sys; sys.path.insert(0,'model'); from metric_tree import *; print(projection(load()).revenue.round(0).tail())"
pytest -q
python wireframes/make_wireframes.py      # regenerate the SVG wireframes
```

## Notes on data
* The survey aggregates (n = 22) are reported as recorded. Respondent-level data was not retained, so none is included or reconstructed.
* All launch-model numbers (MAU, prices, conversion, CPM and so on) are **planning assumptions** for one city. They are there to show which levers matter, not to forecast actual revenue.

---
Rebuilt in December 2026 from my original case study, whose files were lost.
