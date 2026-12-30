<div align="center">

# 📞 Marketing Campaign Analytics
## Microsoft Fabric Lakehouse + Medallion Architecture + Power BI

**From raw bank telemarketing contacts to a governed Fabric lakehouse and a
decision-ready Power BI report — showing which customer groups respond, when
to stop calling, and whom to call next.**

[![Microsoft Fabric](https://img.shields.io/badge/Microsoft_Fabric-Lakehouse-7C3AED?style=for-the-badge&logo=microsoftazure&logoColor=white)](https://learn.microsoft.com/en-us/fabric/)
[![OneLake](https://img.shields.io/badge/OneLake-Single_Storage-312E81?style=for-the-badge&logo=microsoftazure&logoColor=white)](https://learn.microsoft.com/en-us/fabric/onelake/onelake-overview)
[![Data Pipeline](https://img.shields.io/badge/Data_Pipeline-Orchestration-7C3AED?style=for-the-badge&logo=microsoftazure&logoColor=white)](https://learn.microsoft.com/en-us/fabric/data-factory/data-factory-overview)
[![PySpark](https://img.shields.io/badge/PySpark-Notebooks-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)](https://spark.apache.org/docs/latest/api/python/)
[![Delta Lake](https://img.shields.io/badge/Delta_Lake-Medallion_Tables-00ADD8?style=for-the-badge)](https://delta.io/)
[![Import Semantic Model](https://img.shields.io/badge/Import-Semantic_Model-064E3B?style=for-the-badge&logo=powerbi&logoColor=white)](https://learn.microsoft.com/en-us/power-bi/connect-data/service-dataset-modes-understand)
[![SQL Analytics Endpoint](https://img.shields.io/badge/SQL_Analytics_Endpoint-Gold_Tables-059669?style=for-the-badge&logo=microsoftazure&logoColor=white)](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-sql-analytics-endpoint)
[![Power BI](https://img.shields.io/badge/Power_BI-6_Pages-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://learn.microsoft.com/en-us/power-bi/)
[![DAX](https://img.shields.io/badge/DAX-20_Measures-F59E0B?style=for-the-badge&logo=powerbi&logoColor=black)](https://learn.microsoft.com/en-us/dax/)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://docs.python.org/3/)
[![uv](https://img.shields.io/badge/uv-package_manager-DE5FE9?style=for-the-badge&logo=uv&logoColor=white)](https://docs.astral.sh/uv/)
[![UCI Dataset](https://img.shields.io/badge/UCI-Bank_Marketing-059669?style=for-the-badge)](https://archive.ics.uci.edu/dataset/222/bank%2Bmarketing)
[![GitHub](https://img.shields.io/badge/GitHub-shubhamthakur9771-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/shubhamthakur9771?tab=repositories)

[![Python](https://skillicons.dev/icons?i=python)](https://docs.python.org/3/)
[![Git](https://skillicons.dev/icons?i=git)](https://git-scm.com/doc)
[![GitHub](https://skillicons.dev/icons?i=github)](https://docs.github.com/)
[![VS Code](https://skillicons.dev/icons?i=vscode)](https://code.visualstudio.com/docs)
[![Azure](https://skillicons.dev/icons?i=azure)](https://learn.microsoft.com/en-us/azure/)

[💼 My GitHub](https://github.com/shubhamthakur9771?tab=repositories) ·
[📘 Full Rebuild Guide](PROJECT_DOCUMENTATION.md) ·
[🧮 DAX Measures](docs/DAX_MEASURES.md) ·
[📸 Screenshot Checklist](docs/screenshots/README.md) ·
[🧵 Microsoft Fabric Docs](https://learn.microsoft.com/en-us/fabric/) ·
[🏞️ Lakehouse Docs](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-overview) ·
[🔀 Data Factory Docs](https://learn.microsoft.com/en-us/fabric/data-factory/data-factory-overview) ·
[📊 Power BI Docs](https://learn.microsoft.com/en-us/power-bi/)

</div>

---

## 🚦 Project status — read this first

This README is honest about what is **verified done** and what is **still pending**.
GitHub push and report publish have happened; only real screenshots and pipeline Copy rerun proof remain pending.

| Stage | Status | Evidence / next step |
|---|---|---|
| Fabric trial capacity (Central India, ~60 days) | ✅ Done | Activated 30 Dec 2026, runs to about 28 Feb 2027 |
| Workspace `ws-marketing` on trial capacity | ✅ Done | Created 30 Dec 2026 |
| Lakehouse `lh_marketing`, schemas **off** | ✅ Done | `Files/landing`, `Files/reference` created |
| Raw data landed | ✅ Done | `bank-additional-full.csv` in `Files/landing`; `assumptions.csv` first manually uploaded to `Files/reference`, now copied by pipeline Copy activity from GitHub |
| Local repo scaffold (`uv`, Python 3.12) | ✅ Done | Phase 1 commit `e452ed1` |
| Bronze notebook | ✅ Verified | `rows 41188`, `columns 21` → `bronze_bank` |
| Silver notebook + quarantine | ✅ Verified | `accepted 41188`, `rejected 0` → `silver_bank`, `quarantine_bank` |
| Gold star schema | ✅ Verified | `dim_segment 926`, `dim_month 12`, `fact_contact 41188`, `dq_summary 2` |
| Pipeline `pl_marketing` (Copy → Bronze → Silver → Gold) | ✅ Implemented | Notebook pipeline succeeded after high-concurrency session tag `marketing_medallion`; Copy activity added 31 Dec 2026, full rerun screenshot/proof pending |
| Import semantic model `sm_marketing` | ✅ Verified | Final v3 PBIP imports 4 Gold tables from Lakehouse SQL analytics endpoint; relationships active, month sort set |
| DAX measures (20) | ✅ Done | In PBIP semantic model; spec in [docs/DAX_MEASURES.md](docs/DAX_MEASURES.md) |
| Power BI report (6 pages) | ✅ Published | Desktop refresh verified; published to `ws-marketing` and Data Engineering Portfolio P4 |
| Pipeline Copy from GitHub raw URL | ✅ Implemented | HTTP raw `config/assumptions.csv` → Lakehouse `Files/reference/assumptions.csv` → On success → bronze; rerun green screenshot pending |
| Screenshots | ⏳ Real capture pending | Schematic previews included; exact real filenames in [docs/screenshots/README.md](docs/screenshots/README.md) |
| GitHub push `marketing-analytics-fabric` | ✅ Done | Public repo [github.com/shubhamthakur9771/marketing-analytics-fabric](https://github.com/shubhamthakur9771/marketing-analytics-fabric), 4 commits before this final docs commit, HEAD `335cbe1`; raw assumptions verified |
| Local phasewise commits | ✅ Done | Phase 1 `e452ed1`, Phase 2 `b5e55c1`, Phase 3 `4d81442`, Phase 4 `335cbe1`; Phase 5 final docs commit follows this correction |

> ⏰ **Trial clock:** DAX and report are done. Capture real screenshots well before the Fabric
> trial ends (about 28 Feb 2027). Screenshots are the portfolio proof after
> trial capacity is gone.

---

## 📑 Table of contents

- [🎯 The client problem](#-the-client-problem)
- [🏆 Highlights](#-highlights)
- [🧱 Architecture](#-architecture)
- [🔁 Fabric concepts with Azure analogies](#-fabric-concepts-with-azure-analogies)
- [🧰 Tech stack](#-tech-stack)
- [🥉🥈🥇 Medallion design](#-medallion-design)
- [📈 Verified results](#-verified-results)
- [🧮 Semantic model and DAX](#-semantic-model-and-dax)
- [📊 Power BI report design](#-power-bi-report-design)
- [📸 Screenshots](#-screenshots)
- [🚀 Run / refresh it](#-run--refresh-it)
- [🚧 Limitations (honest)](#-limitations-honest)
- [📁 Repository layout](#-repository-layout)
- [💼 Freelancing framing](#-freelancing-framing)
- [👤 Author](#-author)

**📘 Rebuild guide deep links** —
[Prerequisites](PROJECT_DOCUMENTATION.md#stage-0--prerequisites-and-concepts) ·
[uv init + local repo](PROJECT_DOCUMENTATION.md#stage-2--local-repository-with-uv-init) ·
[Fabric trial + workspace](PROJECT_DOCUMENTATION.md#stage-3--fabric-trial-workspace-and-lakehouse) ·
[Notebooks](PROJECT_DOCUMENTATION.md#stage-5--bronze-notebook) ·
[Pipeline](PROJECT_DOCUMENTATION.md#stage-8--data-pipeline-pl_marketing) ·
[Semantic model](PROJECT_DOCUMENTATION.md#stage-9--semantic-model-sm_marketing) ·
[DAX](PROJECT_DOCUMENTATION.md#stage-10--dax-measures) ·
[Report](PROJECT_DOCUMENTATION.md#stage-11--power-bi-report) ·
[GitHub push](PROJECT_DOCUMENTATION.md#stage-13--github-push-and-pipeline-copy-activity) ·
[Troubleshooting](PROJECT_DOCUMENTATION.md#troubleshooting--real-issues-hit-in-this-build)

---

## 🎯 The client problem

A bank runs phone campaigns to sell term deposits. Most calls end in **“no”**.
Every call costs agent time and money, and repeated unwanted calls annoy
customers. Marketing leadership cannot answer three simple questions with
confidence:

| ❓ Business question | 💡 What this project delivers |
|---|---|
| Which customer groups actually respond? | Conversion rate and lift by age group, job, marital status, education, contact type and previous-campaign outcome |
| When should we stop calling? | Conversion by number of calls in this campaign, calls per contact, and cost per subscription |
| Whom should we call next? | A ranked target-segment table: 200+ contacts, conversion lift ≥ 1.2, positive illustrative net value |

**The solution:** one Fabric workspace where raw contacts land in a Lakehouse,
move through Bronze → Silver → Gold medallion layers with quarantine-based
data quality, feed an Import semantic model from the Lakehouse SQL analytics endpoint, and end in a six-page
Power BI report built for decisions — not just charts.

### Key findings from the data (verified checks)

- **41,188 contacts, 4,640 subscriptions, 11.27% conversion.**
- **Cellular converts far better than telephone: 14.74% vs 5.23%.**
  Channel choice matters more than call volume.
- **Previous success is the strongest signal: 65.11% conversion** after a
  previous-campaign success, vs 14.23% after failure and 8.83% with no
  previous contact. Call previous winners first.
- **105,754 total calls** were made for those 41,188 contacts
  (≈2.57 calls per contact) — clear room to cut low-value repeat calls.
- With **illustrative** assumptions (cellular cost 4/call, telephone 3/call,
  value 120/subscription): assumed call cost **380,139**, assumed value
  **556,800**, assumed net **176,661**, assumed ROI **46.47%**.
  These money figures are made up for modelling and are labelled
  illustrative everywhere. They are not real bank finance data.

> ⚠️ **Leakage warning built into the design:** call `duration` is known only
> *after* the call ends. It is kept for descriptive analysis only and is
> **never** used to choose whom to call next. Using it for targeting would
> leak the answer.

---

## 🏆 Highlights

- 🧵 **Pure Microsoft Fabric, end to end** — Lakehouse, Data pipeline,
  PySpark notebooks, SQL analytics endpoint, Import semantic model and Power BI
  workspace. No separate storage account, cluster or linked-service plumbing.
- 🥉🥈🥇 **Complete medallion architecture** — raw Bronze, typed/validated
  Silver with quarantine, business-ready Gold star schema.
- 🛡️ **Data quality you can see** — invalid rows go to `quarantine_bank`,
  never silently dropped; `dq_summary` feeds a Data Quality report page.
- ⭐ **Star schema done properly** — `fact_contact` + `dim_segment` +
  `dim_month`, hashed segment key, month sort dimension, join row-count assert.
- ⚡ **Reliable Import reporting** — final PBIP imports Gold tables from the Lakehouse SQL analytics endpoint with Desktop-configured `Sql.Database` parameters, refreshed in Desktop/Service. Direct Lake was explored first and abandoned after Desktop parameter/query errors; it is not claimed for the final report.
- 🔁 **Orchestrated pipeline** — `pl_marketing` copies assumptions from GitHub, then runs Bronze → Silver → Gold
  on success dependencies, sharing one Spark session via high-concurrency
  session tag after real capacity throttling was diagnosed and fixed.
- 🧮 **20 DAX measures specified with formats and expected values** —
  conversion, lift, priority contacts, target-segment logic, cost/value/ROI.
- 🎯 **Decision page, not vanity charts** — “Whom To Call Next” ranks
  segments with a 200-contact minimum so small-sample noise cannot win.
- 📦 **Reproducible repo** — `uv` + Python 3.12 scaffold, notebook code
  copies, assumptions file, Power BI theme, full rebuild documentation.
- 🙋 **Honest status tracking** — verified vs pending is stated plainly,
  including trial limits and illustrative money assumptions.

---

## 🧱 Architecture

```mermaid
flowchart LR
    A["UCI Bank Marketing<br/>bank-additional-full.csv<br/>41,188 rows x 21 cols, semicolon"] -->|"manual upload<br/>Files/landing"| LH
    B["config/assumptions.csv<br/>illustrative cost/value"] -->|"pipeline Copy activity<br/>GitHub raw URL"| LH
    subgraph WS["Fabric workspace: ws-marketing (trial capacity, Central India)"]
        LH["Lakehouse lh_marketing<br/>OneLake Files + Delta Tables<br/>schemas OFF"]
        LH --> BR["01_bronze<br/>bronze_bank"]
        BR --> SI["02_silver<br/>silver_bank + quarantine_bank"]
        SI --> GO["03_gold<br/>fact_contact, dim_segment<br/>dim_month, dq_summary"]
        PL["Data pipeline pl_marketing<br/>copy -> bronze -> silver -> gold<br/>session tag marketing_medallion"] -.->|"orchestrates"| BR
        PL -.-> SI
        PL -.-> GO
        GO --> SQLEP["SQL analytics endpoint<br/>lh_marketing Gold tables"]
        SQLEP --> SM["Import semantic model<br/>sm_marketing<br/>Sql.Database parameters + 20 DAX measures"]
        SM --> RPT["Power BI report<br/>Marketing Campaign Analytics<br/>6 pages, Emerald/Charcoal theme"]
    end
    GH["GitHub repo<br/>marketing-analytics-fabric<br/>notebooks, config, docs, theme"] -.->|"raw URL Copy activity<br/>implemented"| B
```

```text
CSV upload to landing + GitHub assumptions.csv Copy to reference
  -> Lakehouse Files (landing / reference)
  -> 01_bronze  -> bronze_bank
  -> 02_silver  -> silver_bank + quarantine_bank
  -> 03_gold    -> fact_contact + dim_segment + dim_month + dq_summary
  -> SQL analytics endpoint Gold tables
  -> Import semantic model sm_marketing (Sql.Database parameters)
  -> Power BI report (6 pages)
Pipeline pl_marketing orchestrates Copy + three notebooks.
```

### Data flow in one breath

1. Raw CSV lands in `Files/landing`; assumptions land in `Files/reference`.
2. Bronze stores the file faithfully as a Delta table.
3. Silver types, validates and splits good rows from quarantine.
4. Gold builds the star schema and illustrative cost/value columns.
5. SQL analytics endpoint exposes Gold; final semantic model imports it with `Sql.Database(SqlEndpointServer, LakehouseDatabase)` parameters.
6. The report answers: who responds, what effort costs, whom to call next.

---

## 🔁 Fabric concepts with Azure analogies

If you know Azure Data Engineering, Fabric is mostly new names for familiar
ideas — packaged as one SaaS workspace instead of separate Azure resources.

| Azure / Databricks concept you know | Fabric equivalent here | What it does in this project |
|---|---|---|
| Resource Group + Power BI workspace | **Workspace** `ws-marketing` | Container for lakehouse, notebooks, pipeline, model, report |
| Databricks cluster / Synapse compute pool | **Capacity** (trial) | Shared compute that runs Spark, pipelines and queries |
| ADLS Gen2 storage account | **OneLake** | Single storage for the whole tenant; no account to create |
| ADLS containers/folders + Delta tables | **Lakehouse** `lh_marketing` | `Files` = folders like ADLS; `Tables` = Delta tables |
| Synapse serverless SQL view | **SQL analytics endpoint** | Auto-created read-only SQL view over Lakehouse Tables |
| ADF pipeline | **Data pipeline** `pl_marketing` | Orchestrates notebook activities with success dependencies |
| ADF Copy activity | **Copy data activity** | Copies `assumptions.csv` from GitHub raw URL to `Files/reference` |
| ADF linked service | **Connection** | Fabric name for a saved external connection |
| ADF Databricks Notebook activity | **Notebook activity** | Runs one Fabric notebook from the pipeline |
| ADF trigger / schedule | **Pipeline schedule** | Demo schedule, switched off after proof to save capacity |
| Databricks PySpark notebook | **Fabric notebook** | `spark` ready-made; attached lakehouse is default storage |
| Unity Catalog / Purview catalog | **OneLake catalog** | Browse lakehouses, tables, models across workspaces |
| Power BI dataset (Import) | **Import semantic model** | Final route: imports Gold from SQL analytics endpoint; manual Desktop/Service refresh |
| Power BI dataset (DirectQuery / Direct Lake) | — explored, not final — | Direct Lake original model was explored; parameterized PBIP errors led to reliable Import v3. Direct Lake remains optional future revisit, not final claim |

**Why a separate workspace?** Fabric items need Fabric capacity. Putting this
project in its own trial-capacity workspace keeps earlier portfolio projects
independent from the time-limited trial.

**Why Lakehouse, not Warehouse?** Source is files, transformation is PySpark,
and the medallion pattern needs raw files plus Delta tables in one item.
Warehouse is SQL-first; Lakehouse fits file → Spark → Delta → SQL endpoint → Power BI.

---

## 🧰 Tech stack

| Layer | Technology | Role |
|---|---|---|
| Platform | Microsoft Fabric (trial capacity, Central India) | Single SaaS workspace for data + BI |
| Storage | OneLake + Lakehouse `lh_marketing` | Files landing/reference + Delta Tables |
| Ingestion | Manual CSV upload; pipeline Copy assumptions from GitHub | Raw CSV + assumptions reference file |
| Transformation | Fabric PySpark notebooks | Bronze / Silver / Gold medallion logic |
| Orchestration | Fabric Data pipeline `pl_marketing` | Copy → Bronze → Silver → Gold, high-concurrency session |
| Modelling | Gold star schema (Delta) | Fact + dimensions + DQ summary |
| Semantic layer | Import model `sm_marketing` + DAX | SQL endpoint Gold import, relationships, measures, business logic |
| Reporting | Power BI (6 pages, Emerald/Charcoal theme) | Home + 5 decision pages |
| Local repo | `uv`, Python 3.12, Git | Scaffold, code copies, docs, version control |
| Source data | UCI Bank Marketing (CC BY 4.0) | 41,188 contacts, 21 columns |

---

## 🥉🥈🥇 Medallion design

### 🥉 Bronze — raw and faithful

- Notebook: `01_bronze` → table `bronze_bank`
- Reads `Files/landing/bank-additional-full.csv` with `sep=";"`.
- Renames dotted columns (`emp.var.rate` → `emp_var_rate`).
- Adds `source_row` tracing id (`monotonically_increasing_id`, unique, not sequential).
- No filtering, no business logic. Bronze answers: “what exactly arrived?”
- ✅ Verified: **41,188 rows, 21 columns.**

### 🥈 Silver — typed, validated, quarantined

- Notebook: `02_silver` → tables `silver_bank`, `quarantine_bank`
- Casts ints (`age, duration, campaign, pdays, previous`) and doubles
  (`emp_var_rate, cons_price_idx, cons_conf_idx, euribor3m, nr_employed`).
- Validation rules: age 17–100, `y` in {yes, no}, `campaign >= 1`.
  Null rule results are coalesced to `False` so bad casts quarantine safely.
- Adds `subscribed` (1/0) and `previously_contacted` (`pdays != 999`).
- ✅ Verified: **accepted 41,188, rejected 0.**

### 🥇 Gold — star schema for Power BI

- Notebook: `03_gold` → `fact_contact`, `dim_segment`, `dim_month`, `dq_summary`
- `dim_segment`: age group + job + marital + education, SHA-256 `segment_key`. **926 segments.**
- `dim_month`: month number + name for calendar sorting. **12 rows**
  (source has no January/February contacts).
- `fact_contact`: one row per contact with business-friendly names,
  illustrative `call_cost = campaign × cost_per_call` and
  `subscription_value = subscribed × value_per_subscription`. **41,188 rows.**
- Join safety assert: fact count must equal Silver count.
- `dq_summary`: Accepted/Rejected counts. **2 rows.**

### ⭐ Star schema

```mermaid
erDiagram
    dim_segment ||--o{ fact_contact : "segment_key"
    dim_month ||--o{ fact_contact : "month_no"
    dim_segment {
        string segment_key PK
        string age_group
        string job
        string marital
        string education
    }
    dim_month {
        int month_no PK
        string month_name
    }
    fact_contact {
        long contact_id
        string segment_key FK
        int month_no FK
        string contact_type
        int calls_this_campaign
        int previous_contacts
        string previous_outcome
        int subscribed
        double call_cost
        double subscription_value
    }
    dq_summary {
        string status
        long row_count
    }
```

`dq_summary` is deliberately unconnected in the semantic model. It is a
standalone data-quality summary, not a dimension of contacts.

---

## 📈 Verified results

These values come from notebook outputs and guide check calculations.
DAX/report values must match this table once measures are created.

| Check | Value | Status |
|---|---:|---|
| Bronze rows / columns | 41,188 / 21 | ✅ Notebook verified |
| Silver accepted / rejected | 41,188 / 0 | ✅ Notebook verified |
| `dim_segment` | 926 | ✅ Notebook verified |
| `dim_month` | 12 | ✅ Notebook verified |
| `fact_contact` | 41,188 | ✅ Notebook verified |
| `dq_summary` | 2 | ✅ Notebook verified |
| Subscriptions | 4,640 | 🎯 DAX must match |
| Conversion rate | 11.27% | 🎯 DAX must match |
| Total calls (sum of `campaign`) | 105,754 | 🎯 DAX must match |
| Calls per contact | ≈2.57 | 🎯 DAX must match |
| Assumed call cost | 380,139 | 🎯 Illustrative |
| Assumed subscription value | 556,800 | 🎯 Illustrative |
| Assumed net value | 176,661 | 🎯 Illustrative |
| Assumed ROI | 46.47% | 🎯 Illustrative |
| Cost per subscription (assumed) | ≈81.93 | 🎯 Illustrative |
| Conversion — cellular / telephone | 14.74% / 5.23% | 🎯 DAX must match |
| Conversion — previous success / failure / none | 65.11% / 14.23% / 8.83% | 🎯 DAX must match |
| Segments with 200+ contacts | 45 | 🎯 Report filter check |
| Pipeline full run | Bronze → Silver → Gold succeeded | ✅ Verified |
| Semantic model relationships + month sort | Active, correct | ✅ Verified in Fabric |

---

## 🧮 Semantic model and DAX

**Model:** `sm_marketing` (Import over Gold tables only via SQL analytics endpoint —
`fact_contact`, `dim_segment`, `dim_month`, `dq_summary`).
Bronze/Silver/quarantine are never exposed to report users.

**Relationships (single direction, one-to-many):**

| One side | Many side |
|---|---|
| `dim_segment[segment_key]` | `fact_contact[segment_key]` |
| `dim_month[month_no]` | `fact_contact[month_no]` |

- `dim_month[month_name]` sorts by `month_no` ✅ verified.
- Key columns should be hidden from report view (not deleted).
- `dq_summary` stays unconnected.

**20 DAX measures** are fully specified with formulas, formats and expected
values in [docs/DAX_MEASURES.md](docs/DAX_MEASURES.md), including:
Contacts, Subscriptions, Conversion Rate %, Total Calls, Calls per Contact,
Call Cost, Subscription Value, Net Value, ROI %, Cost per Subscription,
Overall Conversion %, Conversion Lift, Previously Contacted,
Avg Previous Contacts, Avg Duration Min, Target Segment, Priority Contacts,
Share Of Total Contacts %, Accepted Rows, Rejected Rows.

> ✅ Status: 20 measures are created in final PBIP model with formats; Desktop refresh verified headline KPI values.

**Target-segment logic:** `Contacts >= 200 && Conversion Lift >= 1.2 &&
Net Value > 0` → `"Call"`, otherwise `"Review"`. The 200-contact minimum
stops tiny segments with lucky rates from topping the call list.

---

## 📊 Power BI report design

**Report:** `Marketing Campaign Analytics` · **Canvas:** 16:9 (1280 × 720) ·
**Theme:** Emerald/Charcoal (`#064E3B`, `#059669`, `#F59E0B`, `#059669`,
`#E11D48`, `#64748B`, background `#ECFDF5`) in
[`powerbi/theme.json`](powerbi/theme.json) — deliberately different from
earlier navy/teal portfolio reports.

**KPI card standard:** visual title ON as the label, category label OFF,
dominant callout value, white card, light border, rounded corners.
No clipped values, no overlapping visuals, filled pages.

**Design rule requested for this report:** every page gets **different,
relevant KPI cards** at the head and **different, relevant slicers**.
No copy-paste header repeated on all pages.

| Page | KPI cards (head) | Slicers | Main visuals |
|---|---|---|---|
| 1. Home Dashboard | Contacts, Subscriptions, Conversion Rate %, Net Value | Month, Contact Type | Navigation to 5 pages + summary visuals |
| 2. Campaign Overview | Contacts, Subscriptions, Conversion Rate %, Net Value, ROI % | Month, Contact Type | Month column+line (Contacts / Conversion), contact-type donut, day-of-week conversion, previous-outcome conversion |
| 3. Who Responds | Conversion Rate %, Conversion Lift, Priority Contacts, Previously Contacted | Job, Age Group, Education | Job conversion bar, age-group conversion column, education × marital matrix heat map |
| 4. Call Effort | Total Calls, Calls per Contact, Cost per Subscription, Call Cost | Contact Type, Previous Outcome, Calls | Conversion by calls 1–10 line, contacts by calls column, contact-type economics table |
| 5. Whom To Call Next | Priority Contacts, Previously Contacted, Avg Previous Contacts, Net Value | Age Group, Job, Marital | Ranked target-segment table (200+ contacts, sorted by lift) with Target Segment flag |
| 6. Data Quality | Accepted Rows, Rejected Rows, Avg Duration Min, Contacts | Status, Contact Type | Status column, status table, validation-rules and limitations text |

Page notes that must appear in the report:

- Overview / Call Effort: “Costs and values are illustrative assumptions.”
- Whom To Call Next: “Duration is not used for targeting. Past response
  rates are not a guarantee.”
- Data Quality: validation rules, no year/customer ID, contacts are not
  unique customers, no date-trend claim.

> ✅ Status: 6-page report built, Desktop refresh verified unfiltered KPI values (41,188 / 4,640 / 11.27% / 176,661 / 46.47%), published to `ws-marketing` and Data Engineering Portfolio P4. Real screenshots pending.

---

## 📸 Screenshots

Screenshots are **pending capture** — no fabricated portal images are included.
Capture them with the exact filenames below so this README renders correctly
after they are added. Full instructions: [docs/screenshots/README.md](docs/screenshots/README.md).

| Screenshot | File | Status |
|---|---|---|
| Fabric workspace `ws-marketing` | `docs/screenshots/fabric-01-workspace.png` | ⏳ Pending |
| Lakehouse Files + Tables | `docs/screenshots/fabric-02-lakehouse.png` | ⏳ Pending |
| Pipeline canvas + successful run | `docs/screenshots/fabric-03-pipeline.png` | ⏳ Pending |
| Semantic model diagram | `docs/screenshots/fabric-04-semantic-model.png` | ⏳ Pending |
| Report — Home Dashboard | `docs/screenshots/powerbi-00-home-dashboard.png` | ⏳ Real capture pending |
| Report — Campaign Overview | `docs/screenshots/powerbi-01-campaign-overview.png` | ⏳ Real capture pending |
| Report — Who Responds | `docs/screenshots/powerbi-02-who-responds.png` | ⏳ Real capture pending |
| Report — Call Effort | `docs/screenshots/powerbi-03-call-effort.png` | ⏳ Real capture pending |
| Report — Whom To Call Next | `docs/screenshots/powerbi-04-whom-to-call-next.png` | ⏳ Real capture pending |
| Report — Data Quality | `docs/screenshots/powerbi-05-data-quality.png` | ⏳ Real capture pending |

<!-- After capture, uncomment and keep filenames exact:
![Home Dashboard](docs/screenshots/powerbi-00-home-dashboard.png)
![Campaign Overview](docs/screenshots/powerbi-01-campaign-overview.png)
![Who Responds](docs/screenshots/powerbi-02-who-responds.png)
![Call Effort](docs/screenshots/powerbi-03-call-effort.png)
![Whom To Call Next](docs/screenshots/powerbi-04-whom-to-call-next.png)
![Data Quality](docs/screenshots/powerbi-05-data-quality.png)
-->

---

## 🚀 Run / refresh it

### First build (summary)

Full click-by-click rebuild: [PROJECT_DOCUMENTATION.md](PROJECT_DOCUMENTATION.md).

1. Activate Fabric trial capacity; create workspace `ws-marketing` on it.
2. Create Lakehouse `lh_marketing` with **schemas off**.
3. Create `Files/landing` + `Files/reference`; upload
   `bank-additional-full.csv` to landing and `assumptions.csv` to reference.
4. Create notebooks `01_bronze`, `02_silver`, `03_gold`; attach
   `lh_marketing` as default lakehouse; paste code from `notebooks/`.
5. Run each notebook once; verify counts (41,188 / 41,188+0 / 926, 12, 41,188, 2).
6. Build pipeline `pl_marketing`: Copy assumptions from GitHub → bronze → silver → gold, On-success arrows,
   high concurrency ON, session tag `marketing_medallion` on all activities.
7. Run full pipeline; verify Copy + all three notebook activities succeed.
8. Open final PBIP Import model `sm_marketing`; configure SQL endpoint parameters for the four Gold tables;
   add relationships; sort `month_name` by `month_no`.
9. Create the 20 DAX measures; verify headline values.
10. Open/build the 6-page report with `powerbi/theme.json`; verify KPI values.
11. Capture real screenshots; commit phasewise; push to GitHub.
12. Pipeline Copy activity from GitHub raw `config/assumptions.csv` URL → `Files/reference/assumptions.csv` is implemented; rerun full pipeline and confirm Gold counts unchanged for final proof screenshot.

### Refresh after new data

1. Replace/upload the new CSV in `Files/landing` (same filename/schema).
2. Run pipeline `pl_marketing` once (entire pipeline, not from a failed step).
3. Confirm notebook counts and Gold row counts.
4. Refresh Import semantic model in Power BI Service (credentials Organizational) and confirm KPI values moved as expected.
5. Do not run notebooks manually in parallel with the pipeline on trial
   capacity — idle Spark sessions cause `TooManyRequestsForCapacity`.

### Local repo

```bash
uv sync
git status --short
```

Local Python is only for repo scaffolding/docs. Transformation runs in
Fabric Spark notebooks; there is no local pipeline to execute.

---

## 🚧 Limitations (honest)

- **No year, no customer ID** in the source. The report counts **contacts**,
  not unique customers, and must not claim a date trend. Month analysis is
  month-of-year only, pooled across campaign years.
- **No January/February contacts** in the data, although `dim_month`
  contains all 12 months. Empty months are a data fact, not a bug.
- **Money figures are illustrative.** Cost per call and value per
  subscription are made-up assumptions in `config/assumptions.csv`.
  Replace them with real client finance inputs before any real decision.
- **Duration leakage:** call duration is post-call information. It is
  descriptive only and excluded from targeting logic.
- **Association, not causation.** High conversion segments responded more
  in historical campaigns; that does not prove calling them causes the
  same lift next time. Past rates are not a guarantee.
- **Small segments are noisy.** Target logic enforces 200+ contacts;
  do not rank tiny segments by raw conversion rate.
- **Full-refresh notebooks.** Each run overwrites Bronze/Silver/Gold.
  Production incremental loading would need a date/batch key and merge
  logic, which this source file does not provide.
- **Trial capacity limits.** Small-data compute is correct for 41k rows;
  bigger compute consumes capacity faster. Parallel manual notebook
  sessions throttle the pipeline (`HTTP 430`).
- **Single workspace roles only.** Row-level security and workspace Git
  integration are documented extensions, dependent on tenant settings.
- **Notebook naming:** guide/repo names are `01_bronze`, `02_silver`,
  `03_gold`; the Fabric workspace listing may display them with an
  `nb_` prefix. Same notebooks, display-name difference only.

---

## 📁 Repository layout

```text
marketing-analytics-fabric/
├── README.md                      # this file
├── PROJECT_DOCUMENTATION.md       # complete rebuild guide, uv init -> push
├── pyproject.toml                 # uv project, Python 3.12
├── uv.lock
├── .python-version                # 3.12
├── .gitignore
├── config/
│   └── assumptions.csv            # illustrative cost/value (hosted on GitHub, copied by pipeline)
├── notebooks/
│   ├── 01_bronze.py               # Fabric Bronze notebook code copy
│   ├── 02_silver.py               # Fabric Silver + quarantine code copy
│   └── 03_gold.py                 # Fabric Gold star-schema code copy
├── powerbi/
│   └── theme.json                 # Emerald/Charcoal report theme
├── docs/
│   ├── DAX_MEASURES.md            # 20 measures: formula, format, expected value
│   └── screenshots/
│       └── README.md              # screenshot checklist + exact filenames
└── src/
    └── marketing_analytics_fabric/
```

Raw UCI data is **not** committed to Git. Download it from UCI and upload
it to Lakehouse Files. Only the small made-up `assumptions.csv` is versioned.

---

## 💼 Freelancing framing

**Client line:** “I set up Fabric lakehouses, pipelines and reports.”

**30-second pitch:** “Your campaign data lands in a Fabric Lakehouse, moves
through Bronze, Silver and Gold with data-quality quarantine, and feeds a
Power BI report that shows which segments respond, what call
effort costs, and exactly whom to call next — with every number traceable
back to a tested transformation.”

**What a client gets:**

- Lakehouse + medallion layers they own in their Fabric workspace
- Orchestrated pipeline with scheduling option
- Star schema + Import semantic model with documented DAX
- Six-page decision report with target-segment ranking
- Rebuild documentation, assumptions register and limitations in writing

**Honest boundaries:** client owns the Fabric capacity/workspace and data;
cloud capacity charges are separate from implementation fees; illustrative
assumptions must be replaced with client finance figures; historical
response rates guide prioritisation, they do not guarantee future results.

---

## 👤 Author

**Shubham Kumar** — Data Engineer
Azure Data Factory · Azure Databricks · Microsoft Fabric · PySpark · SQL ·
Delta Lake · dbt · Airflow · Power BI

- 💼 GitHub: [github.com/shubhamthakur9771](https://github.com/shubhamthakur9771?tab=repositories)
- 📘 Rebuild guide: [PROJECT_DOCUMENTATION.md](PROJECT_DOCUMENTATION.md)

**Data credit:** UCI Machine Learning Repository — Bank Marketing dataset
(CC BY 4.0), https://archive.ics.uci.edu/dataset/222/bank%2Bmarketing

---

<div align="center">

### Built with ❤️ using Microsoft Fabric, PySpark, Delta Lake and Power BI

**Happy Coding! 🚀**

</div>

---

## ✅ Final verified status (31 Dec 2026)

- Fabric trial Central India, workspace `ws-marketing`, lakehouse `lh_marketing` (schemas off).
- Bronze 41,188 rows / 21 columns; Silver accepted 41,188, rejected 0; Gold `fact_contact` 41,188, `dim_segment` 926, `dim_month` 12, `dq_summary` 2.
- Pipeline `pl_marketing` succeeded Bronze → Silver → Gold after enabling high concurrency for pipelines and using session tag `marketing_medallion` on all notebook activities.
- Power BI v3 PBIP in `powerbi/` refreshed in Desktop: Contacts 41,188 (card may abbreviate 41K), Subscriptions 4,640, Conversion 11.27%, Net Value 176,661 (may abbreviate 177K), Total Calls 105,754, ROI about 46.47%.
- Report published to `ws-marketing` and also to **Data Engineering Portfolio** P4 folder.
- Theme: Emerald/Charcoal (`#064E3B`, `#059669`, `#10B981`, `#1F2937`, background `#ECFDF5`).

### Honest Import tradeoff

Fabric Lakehouse Gold tables are source of truth. Final PBIP semantic model uses **Import mode** from the Lakehouse SQL analytics endpoint via `Sql.Database(SqlEndpointServer, LakehouseDatabase)` parameters, refreshed manually in Desktop/Service. This is not claimed as Direct Lake. Direct Lake was explored first; parameterized PBIP route hit Desktop query/parameter errors and was abandoned for reliable Project 3-style parameter configuration.

### Schematic previews (replace with real screenshots)

Images below are design previews, not live Power BI screenshots. Capture real Service/Fabric screenshots using [docs/screenshots/README.md](docs/screenshots/README.md), then replace preview embeds.

![Home preview](docs/screenshots/preview-0-home-dashboard.png)
![Campaign Overview preview](docs/screenshots/preview-1-campaign-overview.png)
![Who Responds preview](docs/screenshots/preview-2-who-responds.png)
![Call Effort preview](docs/screenshots/preview-3-call-effort.png)
![Whom To Call Next preview](docs/screenshots/preview-4-whom-to-call-next.png)
![Data Quality preview](docs/screenshots/preview-5-data-quality.png)

### Limitations

- Cost/value in `config/assumptions.csv` are illustrative made-up figures, not real bank finance.
- `duration_sec` is known only after a call; never use it to choose whom to call (leakage).
- Source has no year and no customer ID: count contacts, not unique customers; month is calendar month only.
- Small segments are unstable; target logic keeps 200-contact minimum, lift ≥1.2, net value >0.
- GitHub push done and pipeline Copy implemented. Real screenshots and Copy full-rerun green proof screenshot remain pending.
