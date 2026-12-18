# 5. User flows

## Consumer: discover → decide → visit

```mermaid
flowchart TD
    A[Open app] --> B{Location permission?}
    B -- yes --> C[Home: stalls near me]
    B -- no --> C2[Pick area manually] --> C
    C --> D[Search / filter: open now · veg · price · cuisine]
    D --> E[Map or list view]
    E --> F[Stall page: photos · menu · hygiene badge · reviews]
    F --> G{Decide}
    G -- go now --> H[Directions]
    G -- order --> I[Hand-off to delivery partner]
    G -- later --> J[Save to list]
    H --> K[Post-visit prompt: rate & review]
    I --> K
```

## Vendor: onboarding

```mermaid
flowchart TD
    V1[Download / field rep link] --> V2[Phone + OTP]
    V2 --> V3[Stall details: name · timings · cuisine · pin drop]
    V3 --> V4[Upload 3 photos: stall · food · prep area]
    V4 --> V5[Review & submit]
    V5 --> V6{Moderation < 24h}
    V6 -- approved --> V7[Listing live + WhatsApp confirmation]
    V6 -- needs fixes --> V3
    V7 --> V8{Request hygiene check?}
    V8 -- yes --> V9[Field verification visit] --> V10[Badge shown for 90 days]
```

## Tourist: food trail

```mermaid
flowchart LR
    T1[Trails tab] --> T2[Choose: Old City Classics · 2h · 5 stalls]
    T2 --> T3[Trail map with ordered stops]
    T3 --> T4[Check in at each stop]
    T4 --> T5[Trail complete → share card]
```

Low-fidelity wireframes are in [`../wireframes`](../wireframes).
