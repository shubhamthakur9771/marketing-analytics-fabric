# 🧮 DAX Measures — `sm_marketing` (Direct Lake)

> ⏳ **Status: specified, not yet created** in the semantic model at
> documentation time (31 Dec 2026). Create all 20 measures, set formats,
> then verify headline values before building report visuals.
> All DAX is also in [../PROJECT_DOCUMENTATION.md](../PROJECT_DOCUMENTATION.md).

## How to create each measure in Fabric web model

1. Open workspace `ws-marketing` → semantic model `sm_marketing`.
2. Top-right mode dropdown: **Viewing → Editing**.
3. Data pane → click `fact_contact` table name
   (use `dq_summary` for Accepted/Rejected Rows if preferred).
4. Ribbon / `...` menu → **New measure**.
5. Paste **one** formula into the formula bar. Press Enter / tick.
6. Select the new measure → Properties → set format from the table below.
7. Repeat. Never paste all measures into one formula bar.
8. Check for duplicates first: at documentation time, `fact_contact`
   had **no existing measures**, so create all 20 fresh.

## Measure table

| # | Measure | DAX formula | Format | Expected unfiltered |
|---:|---|---|---|---:|
| 1 | Contacts | `COUNTROWS ( fact_contact )` | Whole, comma | 41,188 |
| 2 | Subscriptions | `SUM ( fact_contact[subscribed] )` | Whole, comma | 4,640 |
| 3 | Conversion Rate % | `DIVIDE ( [Subscriptions], [Contacts] )` | Percent, 2 dp | 11.27% |
| 4 | Total Calls | `SUM ( fact_contact[calls_this_campaign] )` | Whole, comma | 105,754 |
| 5 | Calls per Contact | `DIVIDE ( [Total Calls], [Contacts] )` | Decimal, 2 dp | ≈2.57 |
| 6 | Call Cost | `SUM ( fact_contact[call_cost] )` | Whole, comma | 380,139 (assumed) |
| 7 | Subscription Value | `SUM ( fact_contact[subscription_value] )` | Whole, comma | 556,800 (assumed) |
| 8 | Net Value | `[Subscription Value] - [Call Cost]` | Whole, comma | 176,661 (assumed) |
| 9 | ROI % | `DIVIDE ( [Net Value], [Call Cost] )` | Percent, 2 dp | ≈46.47% (assumed) |
| 10 | Cost per Subscription | `DIVIDE ( [Call Cost], [Subscriptions] )` | Decimal, 2 dp | ≈81.93 (assumed) |
| 11 | Overall Conversion % | `CALCULATE ( [Conversion Rate %], REMOVEFILTERS () )` | Percent, 2 dp | 11.27% unfiltered |
| 12 | Conversion Lift | `DIVIDE ( [Conversion Rate %], [Overall Conversion %] )` | Decimal, 2 dp | 1.00 overall |
| 13 | Previously Contacted | `SUM ( fact_contact[previously_contacted] )` | Whole, comma | Verify in model |
| 14 | Avg Previous Contacts | `AVERAGE ( fact_contact[previous_contacts] )` | Decimal, 2 dp | Verify in model |
| 15 | Avg Duration Min | `DIVIDE ( AVERAGE ( fact_contact[duration_sec] ), 60 )` | Decimal, 2 dp | Descriptive only |
| 16 | Target Segment | see below | Text | Call / Review |
| 17 | Priority Contacts | see below | Whole, comma | Verify in model |
| 18 | Share Of Total Contacts % | `DIVIDE ( [Contacts], CALCULATE ( [Contacts], ALLSELECTED () ) )` | Percent, 2 dp | 100% unfiltered |
| 19 | Accepted Rows | `CALCULATE ( SUM ( dq_summary[row_count] ), dq_summary[status] = "Accepted" )` | Whole, comma | 41,188 |
| 20 | Rejected Rows | `CALCULATE ( SUM ( dq_summary[row_count] ), dq_summary[status] = "Rejected" )` | Whole, comma | 0 |

```dax
Target Segment =
IF ( [Contacts] >= 200 && [Conversion Lift] >= 1.2 && [Net Value] > 0, "Call", "Review" )

Priority Contacts =
SUMX ( VALUES ( dim_segment[segment_key] ), IF ( [Conversion Lift] >= 1.2, [Contacts] ) )
```

## Copy-paste block (one measure at a time)

```dax
Contacts = COUNTROWS ( fact_contact )
Subscriptions = SUM ( fact_contact[subscribed] )
Conversion Rate % = DIVIDE ( [Subscriptions], [Contacts] )
Total Calls = SUM ( fact_contact[calls_this_campaign] )
Calls per Contact = DIVIDE ( [Total Calls], [Contacts] )
Call Cost = SUM ( fact_contact[call_cost] )
Subscription Value = SUM ( fact_contact[subscription_value] )
Net Value = [Subscription Value] - [Call Cost]
ROI % = DIVIDE ( [Net Value], [Call Cost] )
Cost per Subscription = DIVIDE ( [Call Cost], [Subscriptions] )
Overall Conversion % = CALCULATE ( [Conversion Rate %], REMOVEFILTERS () )
Conversion Lift = DIVIDE ( [Conversion Rate %], [Overall Conversion %] )
Previously Contacted = SUM ( fact_contact[previously_contacted] )
Avg Previous Contacts = AVERAGE ( fact_contact[previous_contacts] )
Avg Duration Min = DIVIDE ( AVERAGE ( fact_contact[duration_sec] ), 60 )
Target Segment =
IF ( [Contacts] >= 200 && [Conversion Lift] >= 1.2 && [Net Value] > 0, "Call", "Review" )
Priority Contacts = SUMX ( VALUES ( dim_segment[segment_key] ), IF ( [Conversion Lift] >= 1.2, [Contacts] ) )
Share Of Total Contacts % = DIVIDE ( [Contacts], CALCULATE ( [Contacts], ALLSELECTED () ) )
Accepted Rows = CALCULATE ( SUM ( dq_summary[row_count] ), dq_summary[status] = "Accepted" )
Rejected Rows = CALCULATE ( SUM ( dq_summary[row_count] ), dq_summary[status] = "Rejected" )
```

## Explanation notes

- `DIVIDE` is safe division: blank instead of divide-by-zero error.
- `subscribed` is a 0/1 flag, so `SUM` counts subscriptions.
- `Overall Conversion %` removes filters to get the benchmark;
  `Conversion Lift` compares any slice against that benchmark.
  Lift 1.2 means 20% better than overall.
- `Target Segment` needs all three: enough contacts (≥200, stable rate),
  strong lift (≥1.2), positive illustrative net value.
- `Priority Contacts` sums contacts in segments with lift ≥1.2.
  Note it does not apply the 200-contact minimum; the report table
  filter does. Document this difference, do not silently change logic.
- Money measures inherit illustrative assumptions. Label them assumed
  in report text. Never present them as real bank finance.
- `Avg Duration Min` is descriptive only. Duration must never drive
  targeting (post-call leakage).

## Verification checklist after creation

- [ ] All 20 measures exist once, no duplicates, no formula errors
- [ ] Formats set (percent/decimal/whole as table above)
- [ ] Contacts 41,188 · Subscriptions 4,640 · Conversion 11.27%
- [ ] Total Calls 105,754 · Calls per Contact ≈2.57
- [ ] Call Cost 380,139 · Subscription Value 556,800 · Net 176,661 · ROI 46.47%
- [ ] Accepted 41,188 · Rejected 0
- [ ] Cellular 14.74% vs telephone 5.23% (filter contact_type)
- [ ] Previous success 65.11% / failure 14.23% / none 8.83%
- [ ] Update README status table: DAX ⏳ → ✅ with date
