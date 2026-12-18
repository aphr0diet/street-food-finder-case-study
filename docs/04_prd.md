# 4. PRD — Street Food Finder MVP

| | |
|---|---|
| Author | Dhairya Agarwal |
| Status | Case study |
| Scope | Single-city MVP (Hyderabad) |

## Problem
People choose street food through friends and social media (about two-thirds of survey respondents). The two biggest barriers to trying a new stall are hygiene uncertainty and the difficulty of finding good stalls at all. Vendors, for their part, have almost no low-effort way to be discovered.

## Goals
1. Help consumers find a trusted stall near them in under 60 seconds.
2. Make hygiene visible and verifiable.
3. Let a vendor create a listing in under 5 minutes.

## Non-goals (MVP)
In-app payments, the app running its own delivery fleet, table reservations, and multiple cities.

## MVP scope

| # | Feature | Priority | Segment |
|---|---|---|---|
| F1 | Vendor listings (name, photos, menu and prices, timings, location) | Must | All |
| F2 | Location search + map with filters (open now, veg, price, cuisine) | Must | Consumers |
| F3 | Ratings and photo reviews | Must | Consumers |
| F4 | Vendor self-onboarding (OTP, pin drop, photos) | Must | Vendors |
| F5 | Hygiene badge (photo checklist, verified by field team) | Should | Consumers |
| F6 | Curated food trails | Could | Tourists |
| F7 | Hand-off to a delivery partner | Could | Consumers / vendors |

## User stories and acceptance criteria

**US-1 (F2).** *As a food enthusiast, I want to see stalls near me that are open now, so that I can decide where to go tonight.*
- Given location permission, the home screen lists stalls within 2 km, sorted by distance by default.
- The "Open now" filter hides stalls outside their listed timings.
- Results load in under 2 s on 4G for p90 of requests.

**US-2 (F3).** *As a consumer, I want to read recent reviews with photos, so that I can judge quality before going.*
- Reviews are sorted by most recent, and photo reviews are tagged.
- Only users with a verified phone number can post. There is a limit of one review per stall per user per 30 days.

**US-3 (F5).** *As a tourist, I want to know whether a stall has been checked for hygiene, so that I can eat there with confidence.*
- The badge shows the checklist items passed and the date of the last check.
- The badge expires after 90 days unless the stall is re-verified.

**US-4 (F4).** *As a vendor, I want to list my stall from my phone, so that new customers can find me.*
- Onboarding takes 4 steps (phone OTP → stall details → photos → review). The median completion time is under 5 minutes.
- The listing goes live after moderation within 24 h. The vendor gets a WhatsApp confirmation.
- The flow is available in English, Hindi and Telugu.

**US-5 (F1).** *As a vendor, I want to update my menu and timings, so that customers see correct information.*
- Edits are reflected within 5 minutes. A "last updated" date is shown on the listing.

## Prioritisation (RICE)

Reach = monthly users affected; Impact on a 0.25–3 scale; Confidence as a %; Effort in person-weeks.

| Feature | Reach | Impact | Confidence | Effort | RICE |
|---|---|---|---|---|---|
| F2 Location search + map | 8,000 | 3 | 80% | 4 | 4,800 |
| F1 Vendor listings | 8,000 | 2 | 90% | 3 | 4,800 |
| F3 Reviews | 6,000 | 2 | 80% | 3 | 3,200 |
| F5 Hygiene badge | 6,000 | 2 | 60% | 4 | 1,800 |
| F4 Vendor onboarding | 150 vendors (→ supply for all) | 3 | 80% | 3 | 120 (enabler: ship regardless) |
| F6 Food trails | 1,500 | 1 | 50% | 2 | 375 |
| F7 Delivery hand-off | 2,000 | 1 | 40% | 5 | 160 |

The reach and confidence figures are planning assumptions taken from the launch model in `model/assumptions.yaml`.

## Success metrics
* **North star:** stall visits driven per month (direction requests plus delivery hand-offs).
* **Consumer:** weekly active users; search-to-stall-view conversion; share of sessions with at least one direction request.
* **Supply:** live listings; share of listings with a valid hygiene badge; listings updated in the last 30 days.
* **Guardrails:** review spam rate; share of listings reported as closed or wrong.

## Risks
| Risk | Mitigation |
|---|---|
| Cold start (no vendors, so no users) | Seed 150 stalls in 3 food streets with field reps before launch |
| Fake reviews | Phone verification, rate limits, anomaly flags |
| Hygiene badge credibility | Field verification, date stamp, expiry, user reports |
