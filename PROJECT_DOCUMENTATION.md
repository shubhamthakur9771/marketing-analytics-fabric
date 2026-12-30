<div align="center">

# 📘 Project Documentation
## Marketing Campaign Analytics — Microsoft Fabric
### Complete rebuild guide: `uv init` → Lakehouse medallion → Pipeline → Semantic model → Power BI → GitHub push

[![Microsoft Fabric](https://img.shields.io/badge/Microsoft_Fabric-Lakehouse-7C3AED?style=for-the-badge&logo=microsoftazure&logoColor=white)](https://learn.microsoft.com/en-us/fabric/)
[![PySpark](https://img.shields.io/badge/PySpark-Notebooks-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)](https://spark.apache.org/docs/latest/api/python/)
[![Delta Lake](https://img.shields.io/badge/Delta_Lake-Medallion-00ADD8?style=for-the-badge)](https://delta.io/)
[![Import Semantic Model](https://img.shields.io/badge/Import-Semantic_Model-064E3B?style=for-the-badge&logo=powerbi&logoColor=white)](https://learn.microsoft.com/en-us/power-bi/connect-data/service-dataset-modes-understand)
[![SQL Analytics Endpoint](https://img.shields.io/badge/SQL_Analytics_Endpoint-Gold_Tables-059669?style=for-the-badge&logo=microsoftazure&logoColor=white)](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-sql-analytics-endpoint)
[![Power BI](https://img.shields.io/badge/Power_BI-6_Pages-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://learn.microsoft.com/en-us/power-bi/)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://docs.python.org/3/)
[![uv](https://img.shields.io/badge/uv-package_manager-DE5FE9?style=for-the-badge&logo=uv&logoColor=white)](https://docs.astral.sh/uv/)
[![GitHub](https://img.shields.io/badge/GitHub-shubhamthakur9771-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/shubhamthakur9771?tab=repositories)

[🏠 README](README.md) · [🧮 DAX Measures](docs/DAX_MEASURES.md) ·
[📸 Screenshot Checklist](docs/screenshots/README.md) ·
[💼 My GitHub](https://github.com/shubhamthakur9771?tab=repositories)

</div>

---

> **How to use this guide.** Follow stages in order. Every stage has:
> **Concept** (with Azure analogy), **Exact steps/clicks or code**,
> **Expected result** (verify before moving on), and **Commit** where relevant.
> Code is simple and readable, one operation per line, with explanations.
> Status labels are honest: ✅ verified/implemented in the real build, ⏳ pending proof/capture. Do not mark a stage done until its
> expected result is seen on screen.

## 🚦 Build status at documentation time (31 Dec 2026)

| Stage | Status |
|---|---|
| 0–4 Concepts, data, local `uv` repo, trial/workspace/lakehouse, raw files | ✅ Done |
| 5–7 Bronze / Silver / Gold notebooks | ✅ Verified counts |
| 8 Pipeline `pl_marketing` Copy + notebooks | ✅ Copy implemented; notebook run succeeded, Copy rerun proof pending |
| 9 Semantic model + relationships + month sort | ✅ Final Import v3 verified; Direct Lake was original exploration only |
| 10 DAX measures (20) | ✅ Done in PBIP model |
| 11 Power BI report (6 pages) | ✅ Refreshed in Desktop, published |
| 12 Screenshots | ⏳ Checklist ready, pending capture |
| 13 GitHub push + pipeline Copy from GitHub | ✅ Push done public repo, raw verified; Copy implemented, rerun proof pending |
| 14 Final verification, cleanup, interview prep | ⏳ Real screenshots + Copy rerun proof pending |

## 📑 Contents

- [Stage 0 — Prerequisites and concepts](#stage-0--prerequisites-and-concepts)
- [Stage 1 — Data understanding](#stage-1--data-understanding)
- [Stage 2 — Local repository with `uv init`](#stage-2--local-repository-with-uv-init)
- [Stage 3 — Fabric trial, workspace and lakehouse](#stage-3--fabric-trial-workspace-and-lakehouse)
- [Stage 4 — Land raw files](#stage-4--land-raw-files)
- [Stage 5 — Bronze notebook](#stage-5--bronze-notebook)
- [Stage 6 — Silver notebook](#stage-6--silver-notebook)
- [Stage 7 — Gold notebook](#stage-7--gold-notebook)
- [Stage 8 — Data pipeline `pl_marketing`](#stage-8--data-pipeline-pl_marketing)
- [Stage 9 — Semantic model `sm_marketing`](#stage-9--semantic-model-sm_marketing)
- [Stage 10 — DAX measures (20, done)](#stage-10--dax-measures-20-done)
- [Stage 11 — Power BI report (6 pages, published)](#stage-11--power-bi-report-6-pages-published)
- [Stage 12 — Screenshots](#stage-12--screenshots)
- [Stage 13 — GitHub push and pipeline Copy activity](#stage-13--github-push-and-pipeline-copy-activity)
- [Stage 14 — Final verification and cleanup](#stage-14--final-verification-and-cleanup)
- [Verification queries and expected counts](#verification-queries-and-expected-counts)
- [Troubleshooting — real issues hit in this build](#troubleshooting--real-issues-hit-in-this-build)
- [Interview questions and answers](#interview-questions-and-answers)
- [Freelancing client framing](#freelancing-client-framing)
- [Done list](#done-list)

---

## Stage 0 — Prerequisites and concepts

### 0.1 What you need

| Requirement | Notes |
|---|---|
| Microsoft work/school account with Fabric access | Personal Gmail is rejected by Fabric sign-up. Use your college/work account. Never share its password in chat, code or Git. |
| Fabric trial capacity | 60-day trial. Start it only when ready to build; capture screenshots well before expiry; report already published in this build. |
| Browser | Everything Fabric-side runs in the browser. A Mac is enough. |
| Local machine with `uv`, Git, VS Code | For repo scaffold, code copies and documentation. |
| GitHub account | For final push. In this build: `shubhamthakur9771`. |
| UCI Bank Marketing dataset | Download link in Stage 1. CC BY 4.0, credit it. |

### 0.2 Fabric in Azure language

Read this table first if you come from ADF/ADLS/Databricks. Every later
stage uses these analogies.

| You know (Azure) | Fabric name | Meaning |
|---|---|---|
| Resource Group + Power BI workspace | Workspace | Container for all project items |
| Cluster / compute pool | Capacity | Shared compute for Spark, pipelines, queries |
| ADLS Gen2 account | OneLake | One storage for the tenant, nothing to provision |
| ADLS folders + Delta tables | Lakehouse Files + Tables | Files = raw folders, Tables = Delta |
| Synapse serverless SQL | SQL analytics endpoint | Read-only SQL view over Tables, auto-created |
| ADF pipeline | Data pipeline | Orchestration with activities + dependencies |
| ADF Copy activity | Copy data activity | Source → sink copy, e.g. HTTP → Lakehouse Files |
| ADF linked service | Connection | Saved external connection definition |
| ADF Databricks notebook activity | Notebook activity | Run a notebook from a pipeline |
| ADF trigger | Pipeline schedule | Time-based pipeline start |
| Databricks notebook | Fabric notebook | PySpark, `spark` pre-created, lakehouse attached |
| Power BI Import dataset | Import semantic model | Final route: imports Gold from SQL analytics endpoint, manual refresh |
| Power BI DirectQuery / Direct Lake | Explored, not final | Direct Lake original model explored; Desktop PBIP parameter/query errors led to Import v3 |

### 0.3 Architecture and flow

```mermaid
flowchart TD
    A["bank-additional-full.csv<br/>41,188 x 21, semicolon"] --> L["Lakehouse Files/landing"]
    GH["GitHub public repo<br/>config/assumptions.csv"] -->|"pipeline Copy activity"| R["Lakehouse Files/reference"]
    L --> BR["01_bronze -> bronze_bank"]
    BR --> SI["02_silver -> silver_bank + quarantine_bank"]
    R --> GO["03_gold -> fact + dims + dq"]
    SI --> GO
    GO --> SQLEP["SQL analytics endpoint<br/>Gold tables"]
    SQLEP --> SM["sm_marketing Import<br/>Sql.Database parameters + DAX"]
    SM --> PBI["Power BI 6-page report"]
    PL["pl_marketing pipeline<br/>Copy + notebooks"] -.-> R
    PL -.-> BR
    PL -.-> SI
    PL -.-> GO
```

Business flow: **land → clean → model → measure → decide.**
Technical flow: **GitHub Copy + Files → Bronze → Silver (+quarantine) → Gold star →
SQL analytics endpoint → Import semantic model → Power BI**, orchestrated by one pipeline.

### 0.4 Naming contract

Use these names exactly. Renaming mid-build breaks notebook paths,
pipeline activities and DAX references.

| Item | Name |
|---|---|
| Workspace | `ws-marketing` |
| Lakehouse | `lh_marketing` (schemas OFF) |
| Files folders | `landing`, `reference` |
| Notebooks | `01_bronze`, `02_silver`, `03_gold` (listing may show `nb_` prefix) |
| Pipeline | `pl_marketing` |
| Semantic model | `sm_marketing` |
| Report | `Marketing Campaign Analytics` |
| Local folder | `19_marketing-analytics-fabric` |
| GitHub repo | `marketing-analytics-fabric` |
| Tables | `bronze_bank`, `silver_bank`, `quarantine_bank`, `fact_contact`, `dim_segment`, `dim_month`, `dq_summary` |

### 0.5 Cost and safety rules

- Trial capacity is time-limited, not a reason to waste it. Small-data
  compute is correct for 41k rows. Bigger compute burns capacity faster.
- Confirm before creating any billable resource outside trial scope.
- No secrets in chat, code, screenshots, logs or Git. Ever.
- Raw UCI data is not committed to Git. Only small reference/config files are.
- Verify visible state before claiming done. Screenshot or exact output wins.

---

## Stage 1 — Data understanding

### 1.1 Source data

| Source | Records | Link |
|---|---|---|
| UCI Bank Marketing, `bank-additional-full.csv` | 41,188 rows, 21 columns | https://archive.ics.uci.edu/dataset/222/bank%2Bmarketing |
| `assumptions.csv` (made-up cost/value) | 2 rows | Created in Stage 2 |

Download steps:

1. Open the UCI Bank Marketing page and download the dataset zip.
2. Unzip the outer zip. Inside is a nested `bank-additional.zip`; unzip that too.
3. Use exactly `bank-additional-full.csv` (full file).
   Do **not** use the smaller `bank-additional.csv` sample.
4. Confirm separator is semicolon `;`, not comma.

### 1.2 Columns

```text
age, job, marital, education, default, housing, loan, contact, month,
day_of_week, duration, campaign, pdays, previous, poutcome,
emp.var.rate, cons.price.idx, cons.conf.idx, euribor3m, nr.employed, y
```

| Column | Meaning | Modelling note |
|---|---|---|
| `age, job, marital, education` | Client segment attributes | Become `dim_segment` (age banded) |
| `default, housing, loan` | Credit/housing/personal loan flags | Renamed in Gold fact |
| `contact` | cellular / telephone | Joins assumptions; strong conversion signal |
| `month, day_of_week` | Contact timing, **no year** | Month-of-year only; no date trend |
| `duration` | Last call duration, seconds | **Post-call. Never for targeting.** |
| `campaign` | Calls in this campaign | Effort measure; sum = total calls |
| `pdays` | Days since previous campaign contact; 999 = never | Derives `previously_contacted` |
| `previous, poutcome` | Previous contacts + outcome | Previous success = strongest signal |
| `emp.var.rate, cons.price.idx, cons.conf.idx, euribor3m, nr.employed` | Economic indicators | Dotted names renamed in Bronze |
| `y` | Subscribed term deposit? yes/no | Target; derives `subscribed` 1/0 |

### 1.3 Data truths to respect in every claim

- **No year, no customer ID.** Count contacts, not unique customers.
  Never claim a time trend by date.
- **No January/February contacts** in the data. `dim_month` still has
  12 rows; empty months are expected.
- **`duration` leaks the answer.** Known only after the call.
  Descriptive only, excluded from targeting.
- **Assumptions are invented.** Cellular cost 4, telephone cost 3,
  value 120 per subscription. Label illustrative everywhere.
- Campaign period in source description is May 2008–Nov 2010, but rows
  cannot be ordered by real date. Say so in the report limitations.

### 1.4 Expected checks (memorise these)

| Item | Expected |
|---|---:|
| Bronze rows / columns | 41,188 / 21 |
| Silver accepted / rejected | 41,188 / 0 |
| `dim_segment` / `dim_month` / `fact_contact` / `dq_summary` | 926 / 12 / 41,188 / 2 |
| Subscriptions / conversion | 4,640 / 11.27% |
| Total calls | 105,754 |
| Assumed cost / value / net / ROI | 380,139 / 556,800 / 176,661 / 46.47% |
| Cellular vs telephone conversion | 14.74% vs 5.23% |
| Previous success / failure / none | 65.11% / 14.23% / 8.83% |
| Segments with 200+ contacts | 45 |

---

## Stage 2 — Local repository with `uv init`

> ✅ Done in real build. Phase 1 commit: `e452ed1`.
> Concept: local repo holds code copies, config, theme and docs for GitHub.
> Fabric runs the notebooks; local Python does not run the pipeline.
> Analogy: repo is to Fabric what your ADF ARM templates / Databricks
> notebook exports are to Azure — versioned source, not runtime.

### 2.1 Create folder and initialise uv project

Local folder follows the portfolio numbering pattern. Folder name and
project name may differ; pass `--name` explicitly because the folder
starts with `19_`.

```bash
mkdir -p ~/Desktop/Code/Git\ repo/19_marketing-analytics-fabric
cd ~/Desktop/Code/Git\ repo/19_marketing-analytics-fabric
uv init --name marketing-analytics-fabric --python 3.12
```

Line by line:

- `mkdir -p ...` creates the project folder (one-line mkdir is fine).
- `cd ...` enters it. Quote/escape the space in `Git repo`.
- `uv init --name marketing-analytics-fabric --python 3.12` creates
  `pyproject.toml`, `.python-version`, `README.md`, `src/` layout and
  initialises Git if needed. Project name must match the future GitHub
  repo name, not the numbered folder name.

> ⚠️ Real issue hit: running `uv init` again errors with
> “`pyproject.toml` already exists”. That means init already ran once.
> uv is protecting your file. Do not delete anything; verify with `ls -la`.

### 2.2 Create folder structure

```bash
mkdir -p config docs notebooks powerbi src
ls -la
```

Expected listing includes: `.git`, `.gitignore`, `.python-version`,
`README.md`, `config/`, `docs/`, `notebooks/`, `powerbi/`,
`pyproject.toml`, `src/`.

Note: empty folders do not appear in `git status`. Git tracks files,
not empty directories. That is normal, not missing work.

### 2.3 Create `config/assumptions.csv`

Create the file in the **VS Code editor**, not the terminal.
Real issue hit: pasting CSV lines into the integrated terminal gives
`zsh: command not found`. Top area = editor, bottom panel = terminal.

Steps: VS Code Explorer → `config` → New File → `assumptions.csv` →
type in editor → save (Cmd+S on Mac).

Exact content, including final newline:

```csv
contact_type,cost_per_call,value_per_subscription
cellular,4,120
telephone,3,120
```

Meaning: assumed cost 4 per cellular call, 3 per telephone call,
assumed value 120 per subscription. **Made-up figures.** This file is
committed and later hosted on GitHub so the pipeline can copy it.
It is not ignored by Git; only `data/` is.

Verify:

```bash
cat config/assumptions.csv
```

Expected: exactly the 3 lines above, shell prompt on a new line after.
If `%` sticks to the last line, the final newline is missing; press
Enter at end of file in the editor and save again.

### 2.4 Complete `.gitignore`

Open `.gitignore` in the editor, go to end (Cmd+Down), add:

```gitignore
# Secrets and local data
.env
*.env
data/

# Power BI local files
*.pbix
.pbi/

# Local editor and OS files
.vscode/
.DS_Store
logs/
```

Verify:

```bash
cat .gitignore
```

`config/assumptions.csv` must **not** be ignored. Raw UCI data under
`data/` must be ignored. Secrets (`.env`) must be ignored.

### 2.5 Fix project description

In `pyproject.toml`, replace only the placeholder line:

```toml
# Replace this:
description = "Add your description here"

# With this:
description = "Marketing campaign analytics with Microsoft Fabric, Lakehouse medallion layers, Import semantic model and Power BI"
```

Verify:

```bash
grep description pyproject.toml
cat .python-version
git status --short
```

Expected: new description, `.python-version` shows `3.12`, untracked
scaffold files listed, nothing committed yet.

> Note: VS Code `code` shell command may not be installed
> (`zsh: command not found: code`). Use Explorer clicks inside VS Code
> instead of `code .` unless you install the shell command.

### 2.6 Phase 1 commit

```bash
uv sync
git add .gitignore .python-version README.md pyproject.toml uv.lock config src
git status --short
git commit -m "Phase 1: uv scaffold and campaign assumptions"
git log --oneline -1
```

Expected in real build:

```text
e452ed1 (HEAD -> main) Phase 1: uv scaffold and campaign assumptions
```

Historical note: push was initially deferred (“I will push later”), so `assumptions.csv` was uploaded manually first. Push later completed 31 Dec 2026 and GitHub Copy activity was implemented; see Stage 13.

---

## Stage 3 — Fabric trial, workspace and lakehouse

> ✅ Done in real build, 30 Dec 2026.
> Concept: capacity = compute pool, workspace = project container,
> lakehouse = ADLS folders + Delta tables in one item.

### 3.1 Check account and trials

1. Go to `app.fabric.microsoft.com` and sign in with your
   **work/school (college) account**. Personal Gmail is rejected as a
   personal email by Fabric sign-up.
2. Open Account manager / profile. Check tenant, license type,
   Power BI trial status and Fabric trial offer.

Real build state: tenant Bakhtiyarpur College of Engineering,
Free account license, Power BI trial 53 days left, Fabric free trial
offer visible.

Concept distinction:

- **Power BI trial** = per-user licence for Power BI features.
- **Fabric capacity trial** = shared compute pool that runs Lakehouse,
  notebooks and pipelines. This project needs the capacity trial.

### 3.2 Activate Fabric trial capacity

1. Start Fabric trial from Account manager.
2. Region: choose **Central India** if offered/default.

Why Central India: lowest latency from India; Fabric trial region is
not governed by Azure-for-Students deployment-region policy; no benefit
to US/Europe regions for this portfolio project.

Expected: 60-day Fabric trial capacity active.
Real build: activated 30 Dec 2026, to about 28 Feb 2027.
Write the expiry date down. Screenshots must happen before it.

### 3.3 Create workspace `ws-marketing`

1. Workspaces → **+ New workspace**.
2. Name: `ws-marketing`
3. Description: `Marketing Campaign Analytics - Microsoft Fabric portfolio project`
4. Advanced → Workspace type / License mode: **Fabric Trial / Trial**.
5. Apply / Save.

⚠️ Do not select Pro or Premium Per User for this workspace.
Fabric items need trial capacity. Verify afterwards:
Workspace settings → License info should show Trial.
(In the real build creation was reported done; license-info screenshot
verification is still a good final check.)

Why separate workspace: keeps this trial-dependent project independent
from earlier portfolio workspaces.

### 3.4 Create Lakehouse `lh_marketing`

1. In `ws-marketing`: **+ New item → Lakehouse**.
2. Name: `lh_marketing`
3. **Lakehouse schemas / Schemas: OFF.** Critical. With schemas off,
   table names stay simple (`bronze_bank`), matching notebook code.
   With schemas on you get `dbo.bronze_bank`-style names and code breaks.
4. Create.

Concept: Lakehouse = ADLS + Delta + SQL endpoint in one item.
`Files` behaves like ADLS folders. `Tables` holds Delta tables.
OneLake is the underlying storage; no storage account, access key or
linked service to create. An SQL analytics endpoint with the same
display name is auto-created beside it — remember it exists, because
notebook “Add data” will show two similar items (Stage 5).

Expected: lakehouse opens with Files and Tables areas, empty.

---

## Stage 4 — Land raw files

> ✅ Done in real build. Landing/reference proven readable by notebook runs.
> Concept: `Files/landing` ≈ ADLS landing container;
> `Files/reference` ≈ ADLS reference folder for small lookup files.

### 4.1 Create folders

1. Open `lh_marketing` → **Files**.
2. New subfolder: `landing`
3. New subfolder: `reference`

Expected: `Files/landing` and `Files/reference` exist.

### 4.2 Upload campaign CSV

1. Download and unzip UCI data (Stage 1). Use `bank-additional-full.csv`.
2. In Lakehouse: `Files/landing` → Upload → select
   `bank-additional-full.csv`.
3. Wait for upload completion. Confirm filename exact, lowercase,
   hyphens: `bank-additional-full.csv`.

Notebook path will be `Files/landing/bank-additional-full.csv`.
Any filename difference breaks Bronze. Fix the file, not the code.

### 4.3 Upload assumptions manually (initial flow, before GitHub Copy)

In the initial build, before GitHub push:

1. `Files/reference` → Upload → select local
   `19_marketing-analytics-fabric/config/assumptions.csv`.
2. Confirm `Files/reference/assumptions.csv` exists before Gold runs.

After GitHub push (Stage 13, done), pipeline Copy activity refreshes
this file from the GitHub raw URL, like ADF HTTP linked service →
Copy activity → ADLS reference folder. Manual upload is the honest
interim step, documented as such. Do not claim GitHub copy exists
before it is built and rerun green.

### 4.4 OneLake catalog sanity check

Open OneLake catalog and confirm `ws-marketing` shows Lakehouse
`lh_marketing` plus its SQL analytics endpoint. Concept: OneLake
catalog ≈ Unity Catalog Explorer / Purview. The endpoint is a
read-only SQL view; notebooks must attach the Lakehouse itself.

---
## Stage 5 — Bronze notebook

> ✅ Verified: rows 41188, columns 21.
> Concept: Bronze = raw landing zone as Delta. Faithful copy, minimal
> safe renaming, tracing id. No business logic. Analogy: ADLS landing
> files registered as a Databricks Delta table.

### 5.1 Create notebook and attach lakehouse

1. Workspace `ws-marketing` → **+ New item → Notebook**.
2. Rename to `01_bronze`. Workspace listing may display `nb_01_bronze`;
   same notebook, display prefix only. Keep repo/guide name `01_bronze`.
3. **Add data** → choose Type **Lakehouse** → `lh_marketing`.
4. Make it the **default** lakehouse for the notebook.

⚠️ Real issue hit: Add data shows two similar `lh` items. One is the
Lakehouse, one is the SQL analytics endpoint. Choose **Lakehouse**.
Endpoint is read-only SQL; notebook needs Files + writable Tables.
Relative paths like `Files/landing/...` resolve against the attached
default lakehouse, like Databricks default catalog/schema.

### 5.2 Bronze code (paste into one cell, run)

Local copy: `notebooks/01_bronze.py`. Guide base code was adapted into
simple one-operation-per-line style for the real build; logic identical.

```python
# ============================================================
# 01_bronze.py  -  Microsoft Fabric notebook (Bronze layer)
# ============================================================
# HOW TO RUN IN FABRIC
#   1. Workspace ws-marketing -> New item -> Notebook
#      Name it 01_bronze (workspace listing may show nb_01_bronze).
#   2. Add data -> choose Type = Lakehouse -> lh_marketing.
#      IMPORTANT: two items can show with similar names.
#      Choose the Lakehouse, NOT the SQL analytics endpoint.
#      The endpoint is read-only SQL; the notebook needs Files
#      plus writable Delta Tables.
#   3. Make lh_marketing the default lakehouse for this notebook.
#      That is why the relative path "Files/landing/..." works:
#      Fabric resolves it against the attached default lakehouse,
#      like a Databricks notebook using its default catalog/schema.
#   4. Paste this code into one cell and run it.
#
# EXPECTED OUTPUT
#   rows 41188
#   columns 21
#
# BRONZE RULE
#   Bronze = raw data, landed faithfully. No business logic,
#   no filtering, no type fixing here. Only two safe changes:
#   dotted column names -> underscores, and a tracing id.
# ============================================================

from pyspark.sql import functions as F

# In Fabric, "spark" is already created for you, same as Databricks.
# Do not create a SparkSession yourself.

# Read the raw CSV from Lakehouse Files.
# The UCI file is semicolon-separated, so sep must be ";".
# If sep is wrong, you get one giant column instead of 21.
raw = spark.read.option("header", True).option("sep", ";").option("quote", '"').csv(
    "Files/landing/bank-additional-full.csv"
)

# Rename dotted columns so SQL/DAX tools handle them cleanly.
# Example: emp.var.rate -> emp_var_rate
for column_name in raw.columns:
    if "." in column_name:
        new_name = column_name.replace(".", "_")
        raw = raw.withColumnRenamed(column_name, new_name)

# Add a unique tracing id for every source row.
# monotonically_increasing_id is unique, but NOT 1, 2, 3 sequential.
# It is only for tracing a row back to Bronze, never for sorting.
bronze = raw.withColumn("source_row", F.monotonically_increasing_id())

# Write as a Delta table in the Lakehouse Tables area.
# overwrite + overwriteSchema makes the notebook safely re-runnable.
bronze.write.format("delta").mode("overwrite").option(
    "overwriteSchema", True
).saveAsTable("bronze_bank")

# Verification prints. Compare with the expected output above.
print("rows", bronze.count())
print("columns", len(bronze.columns))
```

### 5.3 Code explanation

- `spark` already exists in Fabric, like Databricks. Never create a
  SparkSession in a Fabric notebook cell.
- `sep=";"` is mandatory. Wrong separator = one giant column.
- Dotted names (`emp.var.rate`) break clean SQL/DAX references, so
  Bronze renames dots to underscores. Values untouched.
- `source_row` traces any Gold row back to Bronze. Unique, not sequential.
- `overwrite + overwriteSchema` makes reruns idempotent: same input,
  same table, no duplicates.
- Print counts every run. No print, no proof.

### 5.4 Expected result

```text
rows 41188
columns 21
```

Table `bronze_bank` appears under Lakehouse Tables.
If rows/columns differ: check filename, separator, full vs sample file.
Do not proceed to Silver on wrong Bronze counts.

---

## Stage 6 — Silver notebook

> ✅ Verified: accepted 41188, rejected 0.
> Concept: Silver = cleaned, typed, validated. Bad rows quarantine,
> never vanish. Analogy: Databricks Silver with DQ split.

### 6.1 Create notebook

1. **+ New item → Notebook**, name `02_silver` (may display `nb_02_silver`).
2. Add data → Type **Lakehouse** `lh_marketing`, make default.
3. Bronze table `bronze_bank` must already exist.

### 6.2 Silver code (paste into one cell, run)

Local copy: `notebooks/02_silver.py`.

```python
# ============================================================
# 02_silver.py  -  Microsoft Fabric notebook (Silver layer)
# ============================================================
# HOW TO RUN IN FABRIC
#   1. Workspace ws-marketing -> New item -> Notebook
#      Name it 02_silver (workspace listing may show nb_02_silver).
#   2. Add data -> Type = Lakehouse -> lh_marketing, make default.
#      Do NOT choose the SQL analytics endpoint (read-only).
#   3. Paste this code into one cell and run it.
#      Bronze must already exist: table bronze_bank.
#
# EXPECTED OUTPUT
#   accepted 41188
#   rejected 0
#
# SILVER RULE
#   Silver = cleaned, typed, validated data.
#   Bad rows are never silently dropped: they go to
#   quarantine_bank so data quality is visible and auditable.
# ============================================================

from pyspark.sql import functions as F

# Read Bronze Delta table from the default lakehouse.
bronze = spark.table("bronze_bank")

# Cast whole-number columns to int, one column per line.
bronze = bronze.withColumn("age", F.col("age").cast("int"))
bronze = bronze.withColumn("duration", F.col("duration").cast("int"))
bronze = bronze.withColumn("campaign", F.col("campaign").cast("int"))
bronze = bronze.withColumn("pdays", F.col("pdays").cast("int"))
bronze = bronze.withColumn("previous", F.col("previous").cast("int"))

# Cast decimal columns to double, one column per line.
bronze = bronze.withColumn("emp_var_rate", F.col("emp_var_rate").cast("double"))
bronze = bronze.withColumn("cons_price_idx", F.col("cons_price_idx").cast("double"))
bronze = bronze.withColumn("cons_conf_idx", F.col("cons_conf_idx").cast("double"))
bronze = bronze.withColumn("euribor3m", F.col("euribor3m").cast("double"))
bronze = bronze.withColumn("nr_employed", F.col("nr_employed").cast("double"))

# Validation rules, one rule per line so each is easy to explain.
# Rule 1: age must be a plausible adult age.
age_valid = F.col("age").between(17, 100)

# Rule 2: target y must be exactly yes or no.
target_valid = F.col("y").isin("yes", "no")

# Rule 3: campaign = calls in this campaign, must be at least 1.
campaign_valid = F.col("campaign") >= 1

# A row is valid only if every rule passes.
valid = age_valid & target_valid & campaign_valid

# If a cast failed, the value is null and the rule result is null.
# coalesce turns null into False, so bad rows go to quarantine
# instead of disappearing from both outputs.
valid = F.coalesce(valid, F.lit(False))

# Split into quarantine (bad) and silver (good).
quarantine = bronze.filter(~valid)
silver = bronze.filter(valid)

# subscribed: 1 if the client subscribed to a term deposit, else 0.
# A 0/1 flag makes DAX simple: SUM(subscribed) = subscriptions.
silver = silver.withColumn("subscribed", (F.col("y") == "yes").cast("int"))

# previously_contacted: pdays = 999 means "not contacted in a
# previous campaign" in this dataset. Any other value means yes.
silver = silver.withColumn(
    "previously_contacted", (F.col("pdays") != 999).cast("int")
)

# NOTE on duration: it is cast and kept for descriptive analysis
# only. Never use duration to decide whom to call next, because
# call duration is known only AFTER the call. Using it for
# targeting leaks the answer.

# Write both Delta tables. Overwrite keeps reruns idempotent.
quarantine.write.format("delta").mode("overwrite").option(
    "overwriteSchema", True
).saveAsTable("quarantine_bank")

silver.write.format("delta").mode("overwrite").option(
    "overwriteSchema", True
).saveAsTable("silver_bank")

# Verification prints. Accepted + rejected must equal Bronze rows.
print("accepted", silver.count())
print("rejected", quarantine.count())
```

### 6.3 Code explanation

- Casts first: text numbers become real `int`/`double`. Failed casts
  become null, which validation must handle explicitly.
- Three rules, one per line: plausible age, valid target, at least
  one campaign call. Each rule is interview-explainable.
- `coalesce(valid, False)`: null rule result → invalid → quarantine.
  Without it, bad rows fall out of both Silver and quarantine.
- `subscribed` 0/1 flag makes DAX aggregation trivial and fast.
- `pdays = 999` is dataset code for “never contacted before”, not a
  real day count. `previously_contacted` encodes that knowledge once.
- `duration` kept, cast, labelled descriptive. Targeting must not use it.
- Both outputs overwrite Delta tables; rerun-safe.

### 6.4 Expected result

```text
accepted 41188
rejected 0
```

Tables `silver_bank` and `quarantine_bank` exist.
Accepted + rejected must equal Bronze rows (41,188). Rejected 0 is
correct for this clean public file; quarantine path still matters
because production files will not be clean.

---

## Stage 7 — Gold notebook

> ✅ Verified: dim_segment 926, dim_month 12, fact_contact 41188, dq_summary 2.
> Concept: Gold = business-ready star schema. Fact holds measures,
> dimensions hold slicing attributes. Analogy: Databricks Gold marts
> feeding Power BI, here Lakehouse Tables → SQL endpoint → Import model.

### 7.1 Before running

1. Confirm `Files/reference/assumptions.csv` exists (Stage 4.3).
   Gold fails without it. In the real build, Gold success proved the
   manual reference upload was present and readable.
2. **+ New item → Notebook**, name `03_gold` (may display `nb_03_gold`).
3. Add data → Type **Lakehouse** `lh_marketing`, make default.
4. Silver tables must exist.

### 7.2 Gold code (paste into one cell, run)

Local copy: `notebooks/03_gold.py`.

```python
# ============================================================
# 03_gold.py  -  Microsoft Fabric notebook (Gold layer)
# ============================================================
# HOW TO RUN IN FABRIC
#   1. Workspace ws-marketing -> New item -> Notebook
#      Name it 03_gold (workspace listing may show nb_03_gold).
#   2. Add data -> Type = Lakehouse -> lh_marketing, make default.
#      Do NOT choose the SQL analytics endpoint (read-only).
#   3. Before running, confirm Files/reference/assumptions.csv
#      exists in lh_marketing. In this build it was uploaded
#      manually first in initial build; pipeline Copy now refreshes it from GitHub.
#   4. Paste this code into one cell and run it.
#      Silver must already exist: silver_bank + quarantine_bank.
#
# EXPECTED OUTPUT
#   dim_segment 926
#   dim_month 12
#   fact_contact 41188
#   dq_summary 2
#
# GOLD RULE
#   Gold = business-ready star schema for Power BI.
#   fact_contact  : one row per contact, with measures.
#   dim_segment   : who the contact group is.
#   dim_month     : month number/name for correct sorting.
#   dq_summary    : accepted/rejected counts for Data Quality.
# ============================================================

from pyspark.sql import functions as F

# Read cleaned Silver data.
silver = spark.table("silver_bank")

# Read illustrative cost/value assumptions.
# WARNING: these figures are MADE UP for portfolio modelling.
# cellular cost 4 per call, telephone cost 3 per call,
# value 120 per subscription. Label them illustrative everywhere.
assumptions = spark.read.option("header", True).csv(
    "Files/reference/assumptions.csv"
)
assumptions = assumptions.select(
    F.col("contact_type").alias("contact"),
    F.col("cost_per_call").cast("double").alias("cost_per_call"),
    F.col("value_per_subscription").cast("double").alias("value_per_subscription"),
)

# Month lookup: month abbreviation -> month number.
# Needed so Power BI sorts Mar, Apr, May... in calendar order,
# not alphabetical order. Note: source data has no Jan/Feb
# contacts, but dim_month still contains all 12 months.
month_rows = [
    ("jan", 1),
    ("feb", 2),
    ("mar", 3),
    ("apr", 4),
    ("may", 5),
    ("jun", 6),
    ("jul", 7),
    ("aug", 8),
    ("sep", 9),
    ("oct", 10),
    ("nov", 11),
    ("dec", 12),
]
months = spark.createDataFrame(month_rows, "month STRING, month_no INT")

# Age group: business-friendly bands instead of raw age.
age_group = F.when(F.col("age") < 30, "17-29")
age_group = age_group.when(F.col("age") < 40, "30-39")
age_group = age_group.when(F.col("age") < 50, "40-49")
age_group = age_group.when(F.col("age") < 60, "50-59")
age_group = age_group.otherwise("60+")
silver = silver.withColumn("age_group", age_group)

# Segment = age group + job + marital status + education.
# segment_key is a stable hash of the four segment columns,
# used as the dimension key in the star schema.
segment_columns = ["age_group", "job", "marital", "education"]
silver = silver.withColumn(
    "segment_key", F.sha2(F.concat_ws("|", *segment_columns), 256)
)


def save_table(dataframe, table_name):
    """Write one Gold Delta table and print its row count."""
    dataframe.write.format("delta").mode("overwrite").option(
        "overwriteSchema", True
    ).saveAsTable(table_name)
    print(table_name, dataframe.count())


# Dimension: one row per distinct segment. Expected 926.
dim_segment = silver.select("segment_key", *segment_columns).distinct()
save_table(dim_segment, "dim_segment")

# Dimension: month number + display name. Expected 12.
dim_month = months.withColumn("month_name", F.initcap("month"))
dim_month = dim_month.select("month_no", "month_name")
save_table(dim_month, "dim_month")

# Fact: join assumptions (by contact type) and month number.
# Left joins: a missing assumption must never drop a contact.
fact = silver.join(assumptions, "contact", "left")
fact = fact.join(months, "month", "left")

# Select business-friendly column names for Power BI.
fact = fact.select(
    F.col("source_row").alias("contact_id"),
    F.col("segment_key"),
    F.col("month_no"),
    F.col("day_of_week"),
    F.col("contact").alias("contact_type"),
    F.col("campaign").alias("calls_this_campaign"),
    F.col("previous").alias("previous_contacts"),
    F.col("poutcome").alias("previous_outcome"),
    F.col("previously_contacted"),
    F.col("duration").alias("duration_sec"),
    F.col("default").alias("credit_default"),
    F.col("housing").alias("housing_loan"),
    F.col("loan").alias("personal_loan"),
    F.col("emp_var_rate"),
    F.col("euribor3m"),
    F.col("subscribed"),
    (F.col("campaign") * F.col("cost_per_call")).alias("call_cost"),
    (F.col("subscribed") * F.col("value_per_subscription")).alias(
        "subscription_value"
    ),
)

# Safety assert: joins must not duplicate or drop contacts.
# If this fails, stop and fix the join keys. Do not publish.
assert fact.count() == silver.count(), "join changed the row count"

# Fact table. Expected 41188, same as Silver accepted.
save_table(fact, "fact_contact")

# Data-quality summary for the Power BI Data Quality page.
accepted_count = silver.count()
rejected_count = spark.table("quarantine_bank").count()
dq_rows = [("Accepted", accepted_count), ("Rejected", rejected_count)]
dq_summary = spark.createDataFrame(dq_rows, "status STRING, row_count BIGINT")
save_table(dq_summary, "dq_summary")
```

### 7.3 Code explanation

- Assumptions join on contact type. Left join: missing assumption
  yields null cost, never a dropped contact. Null cost then shows
  up in verification instead of hiding row loss.
- `dim_month` exists only for correct calendar sorting in Power BI.
  Alphabetical month order (Apr, Aug, Dec...) is a classic BI bug.
- Age bands turn raw age into business segments. Band edges are a
  modelling decision; document them, do not hide them in DAX.
- `segment_key = SHA2(age_group|job|marital|education)`: stable,
  deterministic dimension key. Same segment, same key, every rerun.
- `save_table` helper: one write pattern, one print pattern, four tables.
- Fact renames columns to business language (`calls_this_campaign`,
  `previous_outcome`, `contact_type`). Report users never decode
  source abbreviations.
- `call_cost` and `subscription_value` bake illustrative assumptions
  into Gold. That is acceptable only because assumptions are versioned,
  labelled, and replaceable in one file. Say so in interviews.
- Row-count assert is a hard gate: join duplication/drop fails the
  notebook loudly instead of corrupting the report silently.
- `dq_summary` carries accepted/rejected into the semantic model so
  Data Quality page needs no Bronze/Silver access.

### 7.4 Expected result

```text
dim_segment 926
dim_month 12
fact_contact 41188
dq_summary 2
```

All four Gold tables visible under Lakehouse Tables.
If fact count differs, stop: check joins and assumptions file.
Never “fix” counts in DAX to hide a Gold bug.

### 7.5 Commit notebook code copies (Phase 2)

Copy the exact adapted code into local repo `notebooks/01_bronze.py`,
`02_silver.py`, `03_gold.py` (this package already contains them).
Then:

```bash
git status --short
git add notebooks/01_bronze.py notebooks/02_silver.py notebooks/03_gold.py
git status --short
git commit -m "Phase 2: Fabric medallion notebooks bronze silver gold"
git log --oneline -3
```

Expected: only notebook files in the commit. No data, no secrets.

---

## Stage 8 — Data pipeline `pl_marketing`

> ✅ Full run succeeded after high-concurrency fix.
> Concept: Fabric Data pipeline = ADF pipeline. Notebook activity =
> ADF Databricks Notebook activity. Green On-success arrow = ADF
> success dependency. No linked service needed for notebooks in the
> same workspace; external Copy later needs a Connection
> (Fabric name for linked service).

### 8.1 Build pipeline canvas

1. Workspace `ws-marketing` → **+ New item → Data pipeline**.
2. Name: `pl_marketing`.
3. Activities tab → add **Notebook** activity:
   - General → Name: `bronze`
   - Settings → Notebook: `01_bronze`
4. Add Notebook activity: Name `silver`, Notebook `02_silver`.
5. Add Notebook activity: Name `gold`, Notebook `03_gold`.
6. Connect green **On success** handle: `bronze → silver`.
7. Connect green **On success** handle: `silver → gold`.
8. Arrange left to right. Verify each activity Settings mapping.
9. Home → **Validate**. Fix any validation error before running.

Initial proven notebook chain:

```text
01_bronze -> 02_silver -> 03_gold
```

Final implemented chain after GitHub push (Copy rerun proof pending):

```text
Copy assumptions from GitHub -> 01_bronze -> 02_silver -> 03_gold
```

### 8.2 Enable high concurrency + session tag (critical on trial)

Do this **before** first pipeline run on trial capacity. Skipping it
caused the real failure in this build (see Troubleshooting).

1. Workspace `ws-marketing` → Workspace settings →
   Data Engineering/Science → Spark settings → **High concurrency**.
2. Enable **For pipeline running multiple notebooks**. Save/Apply.
3. Open `pl_marketing`. For **each** activity `bronze`, `silver`, `gold`:
   - Settings → Advanced settings → Session tag: `marketing_medallion`
   - Same exact tag on all three. Underscores only.
     `marketing-medallion` with hyphen is invalid and fails with
     “Session tag can only contain letters, numbers, and underscores.”
4. Optional retry protection per activity:
   General → Enable retries, retry count 3, interval 120 seconds,
   increasing delay if offered.

Concept: without sharing, each notebook activity requests its own
Spark/Livy session. Trial capacity is small; manual notebook sessions
also hold compute. Three pipeline sessions + idle manual sessions =
throttling. High concurrency + one session tag reuses one Spark
session across activities, like ADF reusing one Databricks cluster
instead of starting three. Variables stay isolated; data passes
through Delta tables, which is the correct contract anyway.

Sharing conditions: same user, same workspace, same default
lakehouse, same Spark config/libraries. This project satisfies all:
same user, `ws-marketing`, default `lh_marketing`.

### 8.3 Pre-run hygiene

1. Close manual notebook tabs (`01_bronze`, `02_silver`, `03_gold`).
2. Monitor / Monitoring hub → filter workspace `ws-marketing`,
   status Running/In progress → cancel/stop idle manual Spark sessions.
3. Wait 2–5 minutes for capacity to free if sessions were running.
4. Never run notebooks manually in parallel with the pipeline.

### 8.4 Run entire pipeline

1. Pipeline editor → Home → **Run**. Run the **entire** pipeline.
   “Rerun from failed activity” skips succeeded activities (bronze
   skipped, silver ran, gold failed in the real build) and does not
   prove the full chain. Use it only for targeted debugging.
2. Watch Output panel until all activities finish.

Expected:

```text
bronze  Succeeded
silver  Succeeded
gold    Succeeded
```

Then re-verify Gold counts (926 / 12 / 41,188 / 2) from notebook
output or Lakehouse Tables. Pipeline green + wrong counts = not done.

### 8.5 Schedule demo (optional, then off)

1. Pipeline → Schedule → set a demo schedule (e.g. daily morning IST).
2. Screenshot schedule + successful run for documentation.
3. **Switch schedule off after demo.** Trial capacity is precious;
   a forgotten schedule burns it and can throttle report work.
4. Optional failure email/Teams activity only if tenant allows.
   Do not block the project on tenant-blocked notifications.

### 8.6 Small data vs big data setting

Keep **small data** compute. 41,188 rows is small. Switching to big
data/bigger nodes consumes more capacity per session and hits the
trial limit faster. The real failure was session count, not node size.
Interview line: “Right-size compute; orchestration design fixed the
throttling, not bigger hardware.”

---

## Stage 9 — Semantic model `sm_marketing`

> ✅ Final route: Import semantic model v3 over 4 Gold tables, relationships active, month sort set.
> Historical exploration: original Direct Lake model was created in Fabric and relationships/month sort verified. Parameterized Direct Lake PBIP then hit Desktop query/parameter errors, so final reporting switched to reliable Import mode from Lakehouse SQL analytics endpoint via `Sql.Database(SqlEndpointServer, LakehouseDatabase)` parameters. Direct Lake is optional future revisit, not final claim.
> Concept: semantic model = Power BI dataset. Import copies Gold snapshot into model on refresh; Fabric Gold remains source of truth.

### 9.1 Model from Gold only (original exploration + final Import PBIP)

1. Open Lakehouse `lh_marketing` → **New semantic model**.
2. Name: `sm_marketing`.
3. Select only:
   - `fact_contact`
   - `dim_segment`
   - `dim_month`
   - `dq_summary`
4. Do **not** select `bronze_bank`, `silver_bank`, `quarantine_bank`.
   Report users consume Gold only. That boundary is governance.
5. Confirm/Create.

If Gold tables are missing from the picker: refresh Lakehouse Tables
page, refresh SQL analytics endpoint metadata, then retry.
Stale endpoint metadata is a known Fabric annoyance, not data loss.

### 9.2 Relationships

Open model → top-right **Viewing → Editing** → Model/Diagram view.
Create or verify:

| One side | Many side | Cardinality | Direction | Active |
|---|---|---|---|---|
| `dim_segment[segment_key]` | `fact_contact[segment_key]` | One to many | Single | Yes |
| `dim_month[month_no]` | `fact_contact[month_no]` | One to many | Single | Yes |

`dq_summary`: **no relationship**. Standalone DQ summary.
Single direction only: dimensions filter fact, fact never filters
dimensions. Bidirectional filtering creates ambiguity and slow models.

### 9.3 Sort month name by month number

Exact location (real question in this build):

1. Open `sm_marketing`, switch **Viewing → Editing**.
2. Model view → Data pane → expand `dim_month`.
3. Click column name `month_name` itself, not its checkbox.
4. Properties pane opens on the right. Scroll to **Advanced**.
5. **Sort by column** dropdown → select `month_no`.

This is a model-level setting, not a report-visual setting. Every
report using `month_name` inherits calendar order.
Fallback if greyed out/missing: add `month_no` to visual tooltip and
sort the visual by it, or edit the model in Power BI Desktop.
Record which route worked; do not pretend web setting existed if it did not.
Real build: sort verified set in web model. ✅

Remember: data has no Jan/Feb contacts. Chronological display will
start at Mar. That is correct.

### 9.4 Hide keys

Hide from report view (do not delete):
`fact_contact[segment_key]`, `fact_contact[month_no]`,
`dim_segment[segment_key]`, `dim_month[month_no]`.
Keys power relationships; business users should never slice by hashes.

### 9.5 Expected model state

- 4 tables, 2 active many-to-one relationships, dq unconnected.
- `month_name` sorted by `month_no`.
- Final PBIP model: 4 Gold tables, 20 measures with formats, relationships/month sort verified.
- Report built/published; see Stage 11 and final addendum.

---

## Stage 10 — DAX measures (20, done)

> ✅ Created in final PBIP model with formats; Desktop refresh verified expected KPI values.
> Specification below is rebuild reference; verify expected values after creation, then update
> README status. Full table also in `docs/DAX_MEASURES.md`.

### 10.1 Creation steps (repeat per measure)

1. `sm_marketing` → **Editing** mode.
2. Data pane → click `fact_contact`
   (Accepted/Rejected Rows may live on `dq_summary`).
3. Ribbon / `...` → **New measure**.
4. Paste **one** formula, Enter/tick.
5. Select measure → Properties → set format.
6. Check duplicates before creating: verified state had zero measures,
   so create all 20 fresh. If partial work exists, create only missing.

### 10.2 All 20 measures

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

### 10.3 Formats and expected values

| Measure | Format | Expected unfiltered |
|---|---|---:|
| Contacts | Whole, comma | 41,188 |
| Subscriptions | Whole, comma | 4,640 |
| Conversion Rate % | Percent, 2 dp | 11.27% |
| Total Calls | Whole, comma | 105,754 |
| Calls per Contact | Decimal, 2 dp | ≈2.57 |
| Call Cost | Whole, comma | 380,139 assumed |
| Subscription Value | Whole, comma | 556,800 assumed |
| Net Value | Whole, comma | 176,661 assumed |
| ROI % | Percent, 2 dp | ≈46.47% assumed |
| Cost per Subscription | Decimal, 2 dp | ≈81.93 assumed |
| Overall Conversion % | Percent, 2 dp | 11.27% unfiltered |
| Conversion Lift | Decimal, 2 dp | 1.00 overall |
| Previously Contacted | Whole, comma | Record actual |
| Avg Previous Contacts | Decimal, 2 dp | Record actual |
| Avg Duration Min | Decimal, 2 dp | Descriptive only |
| Target Segment | Text | Call / Review by segment |
| Priority Contacts | Whole, comma | Record actual |
| Share Of Total Contacts % | Percent, 2 dp | 100% unfiltered |
| Accepted Rows | Whole, comma | 41,188 |
| Rejected Rows | Whole, comma | 0 |

### 10.4 DAX explanations

- `DIVIDE` returns blank on zero denominator instead of an error visual.
- 0/1 `subscribed` flag: `SUM` = subscriptions, `AVERAGE` would also
  equal conversion rate. Flag design in Silver pays off here.
- `REMOVEFILTERS` benchmark + lift ratio is the core targeting maths.
  Lift ≥1.2 = at least 20% better than overall conversion.
- Target Segment triple gate: sample size, lift, illustrative profit.
  Any single gate alone misleads.
- `Priority Contacts` sums contacts in lift≥1.2 segments. It does not
  enforce 200+ minimum; report table filter does. Known difference,
  documented, not silently “fixed”.
- Money measures are only as real as `assumptions.csv`. Label assumed.
- Duration measure exists for Data Quality context. Never rank
  target segments by duration. Leakage.

### 10.5 Verification gate

Do not build report visuals until these match in the model/report
test visual: 41,188 / 4,640 / 11.27% / 105,754 / 380,139 / 556,800 /
176,661 / 46.47% / Accepted 41,188 / Rejected 0.
Slice checks: cellular 14.74%, telephone 5.23%;
previous success 65.11%, failure 14.23%, none 8.83%.
If a value differs, fix DAX/model/Gold in that order. Never hard-code
a measure to match the table.

### 10.6 Commit DAX docs + theme (Phase 3, after verification)

```bash
git add docs/DAX_MEASURES.md powerbi/theme.json
git status --short
git commit -m "Phase 3: DAX measure spec and Power BI theme"
```

Update README status DAX row ⏳ → ✅ with date in the same commit
or the docs commit. Status honesty is part of the deliverable.

---

## Stage 11 — Power BI report (6 pages, published)

> ✅ Built, Desktop refresh verified, published to `ws-marketing` and Data Engineering Portfolio P4. Specification below is rebuild reference.
> Reporting mode for this project: build-for-me. Data engineering was
> guided; DAX/report creation is the builder's job, owner reviews.
> Design rule: different relevant KPI cards + different relevant
> slicers on every page. No repeated copy-paste header.

### 11.1 Create report and apply theme

1. Workspace `ws-marketing` → `sm_marketing` → **New report**
   (or New item → Report → pick `sm_marketing`).
2. Save/name immediately: `Marketing Campaign Analytics`.
   Save early, save often. Unsaved web report work is fragile.
3. Canvas: 16:9. Guide coordinates assume 1280 × 720.
   Set visual X/Y/W/H under Format → General → Properties where needed.
4. Theme: View → Themes → Browse → `powerbi/theme.json`
   (Emerald/Charcoal: `#064E3B #059669 #F59E0B #059669 #E11D48 #64748B`,
   background `#ECFDF5`). Distinct from earlier navy/teal reports.
   If web theme import is unavailable, set colours manually from the
   same palette and record that route honestly.

Theme file content (also in repo `powerbi/theme.json`):

```json
{"name": "Marketing Emerald Charcoal", "dataColors": ["#064E3B", "#059669", "#F59E0B", "#059669", "#E11D48", "#64748B", "#0EA5E9", "#A78BFA"], "background": "#ECFDF5", "foreground": "#1F2937", "tableAccent": "#064E3B", "good": "#059669", "neutral": "#F59E0B", "bad": "#E11D48", "maximum": "#059669", "center": "#F59E0B", "minimum": "#E0E7FF", "null": "#CBD5E1"}
```

Full theme with text classes and card/slicer styles is in the repo file.
Validate JSON before import; broken theme JSON fails silently in some flows.

### 11.2 Global design standards

| Element | Standard |
|---|---|
| Page title | Segoe UI Semibold 20, indigo `#064E3B`, banner/text at top |
| Visual title | 12 pt, indigo, left aligned, always ON |
| KPI card | Title ON as label, **category label OFF**, callout 28 pt, white bg, light violet border, radius 8 |
| Axis/legend/table/slicer | 10 pt |
| Data labels | 9 pt |
| Page / visual background | `#ECFDF5` / white, border `#DDD6FE`, radius 8 |
| Layout | Filled pages, no overlaps, no clipped KPI values, aligned grid |
| Slicers | Dropdown style unless range; page-relevant only |
| Navigation | Page navigator/buttons if clean; default open page = Campaign Overview |

KPI card lesson from earlier projects: category label ON reserves half
the card and clips/shrinks the value. Title-as-label + category OFF +
dominant callout is the proven configuration. Apply to every card.

Guide header coordinates (adapt slicers per page, keep grid):
title X16 Y8 W752 H48; slicers top-right Y8 H56; KPI row Y72 H96;
main visuals from Y184; bottom row Y460 H244 on 1280×720 canvas.

### 11.3 Page 1 — Campaign Overview

- **KPI cards:** Contacts · Subscriptions · Conversion Rate % · Net Value · ROI %
- **Slicers:** `dim_month[month_name]` dropdown · `fact_contact[contact_type]` dropdown
- **Visuals:**
  - Column + line: `month_name`; columns Contacts, line Conversion Rate %.
    Month order must be calendar order. Jan/Feb empty is expected.
  - Donut: `contact_type` by Subscriptions.
  - Column: `day_of_week` by Conversion Rate %.
  - Bar: `previous_outcome` by Conversion Rate %.
    Expect success bar dominant (~65%).
- **Note text:** “Costs and values are illustrative assumptions.
  Contacts are not unique customers.”
- **Verify unfiltered:** 41,188 / 4,640 / 11.27% / 176,661 / 46.47%.

### 11.4 Page 2 — Who Responds

- **KPI cards:** Conversion Rate % · Conversion Lift · Priority Contacts · Previously Contacted
- **Slicers:** `dim_segment[job]` · `dim_segment[age_group]` · `dim_segment[education]`
- **Visuals:**
  - Bar: `job` by Conversion Rate %, sorted descending.
  - Column: `age_group` by Conversion Rate % in band order
    (17-29, 30-39, 40-49, 50-59, 60+). Fix sort if alphabetical.
  - Matrix heat map: `education` rows × `marital` columns,
    Conversion Rate %, conditional formatting colour scale.
  - Optional if space: `marital` conversion bar.
- **Note text:** “Small segments give unstable rates. Target logic
  requires 200+ contacts.”
- **Verify:** slicers change KPI cards; lift = 1.00 with no slicer selection
  on segment fields that keep overall population.

### 11.5 Page 3 — Call Effort

- **KPI cards:** Total Calls · Calls per Contact · Cost per Subscription · Call Cost
- **Slicers:** `fact_contact[contact_type]` · `fact_contact[previous_outcome]` ·
  `fact_contact[calls_this_campaign]`
- **Visuals:**
  - Line: `calls_this_campaign` (filter 1–10) by Conversion Rate %.
    Story: conversion decay as repeat calls pile up.
  - Column: `calls_this_campaign` (filter 1–10) by Contacts.
    Story: where effort volume concentrates.
  - Table: `contact_type`, Contacts, Call Cost, Subscription Value,
    Net Value, ROI %.
- **Note text:** “Costs and values are assumptions (illustrative).”
- **Verify unfiltered:** Total Calls 105,754, Calls/Contact ≈2.57,
  Cost/Sub ≈81.93, Call Cost 380,139.

### 11.6 Page 4 — Whom To Call Next

- **KPI cards:** Priority Contacts · Previously Contacted · Avg Previous Contacts · Net Value
- **Slicers:** `dim_segment[age_group]` · `dim_segment[job]` · `dim_segment[marital]`
- **Visual:** large ranked table:
  `age_group, job, marital, education, Contacts, Conversion Rate %,
  Conversion Lift, Net Value, Target Segment`.
  - Visual filter: Contacts ≥ 200.
  - Sort: Conversion Lift descending.
  - Conditional formatting: Target Segment Call = green, Review = grey;
    lift data bars/colour scale if readable.
  - Expect 45 segments pass 200+ contacts before slicer filtering.
- **Note text:** “Call duration is not used for targeting (known only
  after the call). Past response rates are not a guarantee.”
- **Verify:** top rows show Call flag only when lift ≥1.2 and net > 0.
  No duration column anywhere on this page.

### 11.7 Page 5 — Data Quality

- **KPI cards:** Accepted Rows · Rejected Rows · Avg Duration Min · Contacts
- **Slicers:** `dq_summary[status]` · `fact_contact[contact_type]`
- **Visuals:**
  - Column: `dq_summary[status]` by SUM `row_count`.
  - Table: `status`, `row_count`.
  - Optional context bar: `previous_outcome` by Contacts.
  - Text box: validation rules + limitations (below).
- **Text box content:**
  “Validation: age 17–100, y in {yes,no}, campaign ≥ 1. Invalid rows go
  to quarantine_bank. Limitations: no year or customer ID — contacts,
  not unique customers; no date trend; duration descriptive only;
  cost/value assumptions illustrative.”
- **Verify unfiltered:** Accepted 41,188, Rejected 0, Contacts 41,188.

### 11.8 Report verification gate

- [x] 6 pages, exact names, Home Dashboard opens first
- [ ] Different KPI row + slicers per page as specified
- [ ] Page 1 KPI values match Stage 10 gate, slicers cleared
- [ ] Month order chronological; age bands in band order
- [ ] No clipped KPI values, no overlaps, no blank/error visuals
- [ ] Assumptions + leakage + limitations notes present
- [ ] Slicers actually filter visuals on each page
- [ ] Report saved in `ws-marketing` as Marketing Campaign Analytics
- [ ] README status report row ⏳ → ✅ with date

Optional: save a Desktop `.pbip` copy if model-in-Git is wanted.
Label it a copy; Fabric Gold tables remain source of truth, final model is Import snapshot.

---

## Stage 12 — Screenshots

> ⏳ Checklist ready, pending capture. No fabricated screenshots.
> Full list: `docs/screenshots/README.md`.

Capture before trial expiry, exact filenames:

| File | Subject |
|---|---|
| `docs/screenshots/fabric-01-workspace.png` | Workspace item list |
| `docs/screenshots/fabric-02-lakehouse.png` | Lakehouse Files + Tables |
| `docs/screenshots/fabric-03-pipeline.png` | Pipeline canvas + successful run |
| `docs/screenshots/fabric-04-semantic-model.png` | Model diagram, relationships |
| `docs/screenshots/fabric-05-notebook-gold.png` | Gold output counts (optional) |
| `docs/screenshots/powerbi-01-campaign-overview.png` | Report page 1 |
| `docs/screenshots/powerbi-02-who-responds.png` | Report page 2 |
| `docs/screenshots/powerbi-03-call-effort.png` | Report page 3 |
| `docs/screenshots/powerbi-04-whom-to-call-next.png` | Report page 4 |
| `docs/screenshots/powerbi-05-data-quality.png` | Report page 5 |

Rules: high resolution, slicers cleared, KPI readable, no secrets,
no personal email/account IDs visible, crop account menus.
After capture: uncomment README image block, update status table,
commit:

```bash
git add docs/screenshots README.md
git status --short
git commit -m "Phase 4: README screenshots and documentation"
```

Architecture/lineage visuals in docs are Mermaid diagrams, clearly
schematic. Never present a schematic as a portal screenshot.

---

## Stage 13 — GitHub push and pipeline Copy activity

> ✅ Done 31 Dec 2026: public repo [github.com/shubhamthakur9771/marketing-analytics-fabric](https://github.com/shubhamthakur9771/marketing-analytics-fabric), 4 commits before final docs commit, HEAD `335cbe1`, raw assumptions verified. Pipeline Copy implemented by owner; full rerun green screenshot/proof pending. Commands below are rebuild reference.
> Concept: GitHub hosts code/config/docs. Fabric pipeline then copies
> `assumptions.csv` from GitHub raw URL like ADF HTTP linked service
> → Copy → ADLS. Repo must be public for anonymous raw access, or use
> an authenticated Connection. This design assumes public portfolio repo.

### 13.1 Pre-push safety checks

```bash
cd ~/Desktop/Code/Git\ repo/19_marketing-analytics-fabric
git status --short
git log --oneline
cat .gitignore
```

Confirm: no `data/` raw CSV staged, no `.env`, no `.pbix`, no tokens,
no screenshots with account details. Optional secret scan:

```bash
gitleaks git .
```

If gitleaks is unavailable, grep staged files for obvious secrets and
read the staged file list manually. A secret ever committed must be
revoked/rotated, not merely deleted in a later commit.
Turn on GitHub push protection in repo settings after creation.

### 13.2 Phasewise commits before push

Phasewise commits done: Phase 1 `e452ed1`, Phase 2 `b5e55c1`, Phase 3 `4d81442`, Phase 4 `335cbe1`. Phase 5 final documentation follows this correction. Rebuild reference:

```bash
# Phase 2 notebooks (Stage 7.5)
git add notebooks/01_bronze.py notebooks/02_silver.py notebooks/03_gold.py
git commit -m "Phase 2: Fabric medallion notebooks bronze silver gold"

# Phase 3 DAX + theme (Stage 10.6, after DAX verification)
git add docs/DAX_MEASURES.md powerbi/theme.json
git commit -m "Phase 3: DAX measure spec and Power BI theme"

# Phase 4 docs + screenshots (Stage 12, after capture)
git add README.md PROJECT_DOCUMENTATION.md docs/screenshots
git commit -m "Phase 4: README screenshots and documentation"

git status --short
git log --oneline
```

Working tree must be clean before push. Read every staged list.
Never `git add .` blindly in a data project.

### 13.3 Create GitHub repo and push

Option A, GitHub CLI:

```bash
gh auth status
gh repo create marketing-analytics-fabric --public --source=. --push
git remote -v
```

Option B, manual remote (create empty public repo on github.com first,
no README/.gitignore initialisation to avoid merge conflict):

```bash
git remote add origin https://github.com/shubhamthakur9771/marketing-analytics-fabric.git
git branch -M main
git push -u origin main
git remote -v
```

Expected: public repo `marketing-analytics-fabric` with phasewise
commit history. Verify on GitHub: README badges/icons render, Mermaid
renders, screenshot links work, no raw data, no secrets, file tree
matches README layout. Fix rendering issues in a follow-up commit;
do not force-push portfolio history without reason.

Raw assumptions URL after push (verify branch/path before use):

```text
https://raw.githubusercontent.com/shubhamthakur9771/marketing-analytics-fabric/main/config/assumptions.csv
```

Open it in a browser: exactly 3 CSV lines must display.
If 404: check repo public, branch `main`, path `config/assumptions.csv`.

### 13.4 Add pipeline Copy activity from GitHub

Only after raw URL verified live:

1. Open `pl_marketing` in Fabric.
2. Add **Copy data** activity at the start. Name: `copy_assumptions`.
3. Source: HTTP, anonymous, URL = raw GitHub URL above.
   Concept: HTTP source + Connection ≈ ADF HTTP linked service/dataset.
   Anonymous works only because repo/file are public.
4. Sink: Lakehouse `lh_marketing`, Files `reference/assumptions.csv`,
   delimited text format. Concept: ADLS reference-folder sink.
5. Connect Copy **On success** → `bronze`.
   Final chain: Copy → bronze → silver → gold.
6. Keep high concurrency ON and session tag `marketing_medallion`
   on all three notebook activities.
7. Validate, close notebook tabs, stop idle sessions, run **entire**
   pipeline.
8. Verify: Copy succeeded, reference file refreshed, all notebooks
   succeeded, Gold counts unchanged (926 / 12 / 41,188 / 2),
   report KPI values unchanged.
9. Screenshot Copy activity + green run:
   `docs/screenshots/fabric-06-pipeline-copy-github.png`.
10. Update README/docs status: Copy activity + push ⏳ → ✅, commit, push.

If Copy fails: check raw URL in browser, repo visibility, sink path,
delimited-text settings. Do not fall back to manual upload silently;
document which route is actually live.

### 13.5 Workspace Git integration (optional extension)

Workspace settings → Git integration → connect GitHub repo if tenant
allows. If tenant blocks it, export notebooks and commit manually
(this package's route). Document honestly which route worked.
Git integration is a nice-to-have; manual code copies with phasewise
commits already prove version control discipline.

---

## Stage 14 — Final verification and cleanup

### 14.1 End-to-end refresh test

1. Confirm `Files/landing/bank-additional-full.csv` and
   `Files/reference/assumptions.csv` present.
2. Close notebook tabs, stop idle Spark sessions in Monitor.
3. Run entire `pl_marketing` pipeline once.
4. Verify bronze/silver/gold succeeded and counts match Stage 1.4.
5. Open report, clear slicers, verify Page 1 KPI gate values.
6. Toggle one slicer per page; confirm visuals respond.
7. Confirm schedule is OFF unless intentionally demonstrating.

Import note: after pipeline rerun, refresh semantic model in Power BI Service with Organizational credentials, then reopen report and verify KPI. If credentials section says No data sources found, follow final addendum checks.

### 14.2 Cleanup before trial ends

- [ ] Screenshots captured and committed (Stage 12)
- [ ] README status all ✅ or honestly explained
- [ ] GitHub rendering verified (badges, Mermaid, images, links)
- [ ] Pipeline schedule OFF
- [ ] No secrets in repo, screenshots or docs (scan again)
- [ ] Assumptions/limitations visible in README and report
- [ ] Optional 2-minute demo video recorded, link in README
- [ ] Trial expiry date noted; no portfolio proof depends on live trial

Do not delete workspace/lakehouse until screenshots, docs and GitHub
push are verified. After trial, repo + screenshots are the evidence.

### 14.3 What production would add

- Incremental ingestion with batch/date key + Delta merge, watermark table
- Real finance assumptions owned by marketing/finance, versioned
- Customer ID + consent/opt-out handling, PII governance, RLS
- Data-quality expectations framework, alerting on quarantine spikes
- Deployment pipelines / Git integration, dev-test-prod workspaces
- Capacity sizing from measured CU consumption, not trial guessing
- Model monitoring: conversion drift, segment stability, call-policy A/B test

Say these as extensions. Never claim they exist in this build.

---

## Verification queries and expected counts

Notebook prints are primary proof. SQL analytics endpoint queries are
secondary cross-checks (read-only). Run in lakehouse SQL endpoint
query editor if available; table names assume schemas OFF.

```sql
SELECT COUNT(*) AS bronze_rows FROM bronze_bank;          -- 41188
SELECT COUNT(*) AS silver_rows FROM silver_bank;          -- 41188
SELECT COUNT(*) AS quarantine_rows FROM quarantine_bank;  -- 0
SELECT COUNT(*) AS fact_rows FROM fact_contact;           -- 41188
SELECT COUNT(*) AS segment_rows FROM dim_segment;         -- 926
SELECT COUNT(*) AS month_rows FROM dim_month;             -- 12
SELECT * FROM dq_summary;                                  -- Accepted 41188, Rejected 0
SELECT SUM(subscribed) AS subscriptions FROM fact_contact; -- 4640
SELECT SUM(calls_this_campaign) AS total_calls FROM fact_contact; -- 105754
SELECT SUM(call_cost) AS assumed_cost FROM fact_contact;   -- 380139
SELECT SUM(subscription_value) AS assumed_value FROM fact_contact; -- 556800
```

```sql
-- Conversion by contact type: cellular 14.74%, telephone 5.23%
SELECT contact_type,
       COUNT(*) AS contacts,
       SUM(subscribed) AS subscriptions,
       100.0 * SUM(subscribed) / COUNT(*) AS conversion_pct
FROM fact_contact
GROUP BY contact_type;

-- Conversion by previous outcome: success 65.11%, failure 14.23%, none 8.83%
SELECT previous_outcome,
       COUNT(*) AS contacts,
       SUM(subscribed) AS subscriptions,
       100.0 * SUM(subscribed) / COUNT(*) AS conversion_pct
FROM fact_contact
GROUP BY previous_outcome;

-- Segments with 200+ contacts: 45
SELECT COUNT(*) AS big_segments
FROM (
    SELECT segment_key
    FROM fact_contact
    GROUP BY segment_key
    HAVING COUNT(*) >= 200
) AS s;
```

DAX gate values: Stage 10.3. Report gate: Stage 11.8.
Any mismatch stops the line: fix source layer first, never patch
presentation layer to hide it.

---

## Troubleshooting — real issues hit in this build

| Problem | Cause | Fix |
|---|---|---|
| `uv init` says `pyproject.toml` already exists | Init already ran once | Do not delete. Verify with `ls -la`, continue scaffold |
| CSV lines give `zsh: command not found` | Pasted into VS Code terminal, not editor | Explorer → file → type in top editor area → Cmd+S |
| `code .` gives command not found | VS Code shell command not installed | Use Explorer clicks, or install shell command separately |
| Prompt `%` stuck to last CSV line | Missing final newline | Enter at EOF in editor, save, `cat` again |
| Add data shows two `lh` items | Lakehouse + SQL analytics endpoint share display name | Choose Type **Lakehouse**, make default. Endpoint is read-only |
| Bronze has 1 column | Separator wrong | `sep=";"` for UCI file |
| Notebook path not found | Lakehouse not attached/default | Add data → Lakehouse `lh_marketing` → make default |
| Gold fails reading assumptions | Reference file missing | Upload `assumptions.csv` to `Files/reference` (manual until GitHub Copy live) |
| Pipeline `TooManyRequestsForCapacity`, HTTP 430, Livy session fail | Idle manual Spark sessions + per-activity sessions exceed trial capacity | Stop sessions in Monitor, close notebook tabs, enable high concurrency, same session tag, rerun entire pipeline |
| Rerun skips bronze, gold fails | Rerun-from-failed skips succeeded activities; capacity still full | Fix capacity/session sharing, run entire pipeline |
| Session tag invalid, HTTP 400 | Hyphen in tag `marketing-medallion` | Use `marketing_medallion`. Letters, numbers, underscores only |
| Temptation to switch small → big data | Misdiagnosis: session count, not data size | Keep small data for 41k rows. Bigger compute throttles faster |
| Gmail rejected at Fabric sign-in | Personal email not allowed | Use work/school college account. Password only via secure entry, never chat |
| Sort by column not found | Looking in report visual, not model | Model Editing → `dim_month[month_name]` → Properties → Advanced → Sort by `month_no` |
| Month chart alphabetical / starts Mar | Sort unset / Jan-Feb absent in data | Set sort by `month_no`; Mar start is correct for this data |
| Gold table missing in model picker | Stale SQL endpoint metadata | Refresh lakehouse/endpoint, reselect tables |
| KPI card value clipped/small | Category label ON eating card | Title ON as label, category label OFF, callout dominant |
| Trial button missing | Tenant setting blocks trial | Ask tenant admin, or rebuild notebooks elsewhere and label honestly |

General rule: paste exact error text into docs/issues. “It failed”
helps nobody. Error code + stage + fix is portfolio gold.

---

## Interview questions and answers

**1. Lakehouse or Warehouse, and why?**
Lakehouse. Source is files, transformation is PySpark medallion,
output is Delta + SQL endpoint + Import model. Warehouse is SQL-first and would fight
the file/Spark flow. Lakehouse gives Files, Delta Tables and SQL
endpoint in one item.

**2. What is Direct Lake, and why is final model Import?**
Direct Lake reads Delta tables in OneLake directly into the Power BI engine on demand, unlike Import copy/refresh or DirectQuery per-click source queries. It was explored first here; parameterized PBIP hit Desktop query/parameter errors, so final v3 uses reliable Import from SQL analytics endpoint. Direct Lake is optional future revisit, not final claim.

**3. Why exclude duration from targeting?**
Duration is known only after the call. A targeting model using it
leaks the outcome and cannot score a customer before calling.
Descriptive use only.

**4. Why quarantine instead of dropping bad rows?**
Silent drops destroy trust and auditability. Quarantine keeps bad
rows visible, countable and fixable, and `dq_summary` reports them
to business users on the Data Quality page.

**5. Why 200-contact minimum for target segments?**
Small segments have unstable conversion rates; 3/4 = 75% means
nothing. Minimum sample size plus lift plus net-value gates stop
noise from topping the call list. 45 segments pass 200+ here.

**6. How did you fix pipeline capacity throttling?**
Diagnosed session count, not data size. Stopped idle manual Spark
sessions, enabled pipeline high concurrency, set one session tag
`marketing_medallion` on all notebook activities so they share a
Spark session, kept small-data compute, reran entire pipeline green.

**7. How would you refresh incrementally in production?**
Need a batch/date key and customer/contact ID first; this file has
neither. Then watermark control table, Delta merge on key, partition
by batch/date, quarantine per batch, then Import refresh (or future Direct Lake framing if revisited) after Gold merge. Without keys, full overwrite is the honest design.

**8. How do assumptions flow, and what is their risk?**
Versioned `config/assumptions.csv` → pipeline Copy → Lakehouse reference → Gold
cost/value columns → DAX money measures. Risk: invented figures
presented as real finance. Mitigation: label illustrative everywhere,
single replaceable file, client finance owns production values.

**9. What do relationships/sort settings prove?**
Star schema discipline: single-direction one-to-many, dq unconnected,
month name sorted by month number, keys hidden. Report correctness
starts in the model, not in visual formatting.

**10. What would you do next with real client data?**
Consent/opt-out and PII governance, RLS, incremental loads, real
cost/value inputs, A/B test of call policy, drift monitoring,
deployment pipelines, capacity cost measurement.

---

## Freelancing client framing

**One line:** “I set up Fabric lakehouses, pipelines and reports.”

**Problem → solution → result:**
“Your campaign contacts sit in files nobody trusts. I land them in a
Fabric Lakehouse, clean them through Bronze/Silver/Gold with visible
data-quality quarantine, model them as a star schema, and deliver a
Power BI report that ranks whom to call next by conversion
lift and value — every number traceable to a tested transformation.”

**Deliverables a client receives:** workspace structure, lakehouse
medallion, orchestrated pipeline, star schema, semantic model + DAX,
six-page report, rebuild documentation, assumptions register,
limitations in writing, screenshot evidence.

**Boundaries to state upfront:** client owns capacity/workspace/data;
capacity charges separate from implementation fee; assumptions must
be replaced with client finance figures; historical lift prioritises
calls, it does not guarantee future conversion; production hardening
(RLS, incremental, alerting) scoped explicitly.

---

## Done list

- [x] Fabric trial + workspace `ws-marketing`
- [x] Lakehouse `lh_marketing`, schemas off, landing/reference folders
- [x] Raw CSV + assumptions landed
- [x] Local `uv` repo, Phase 1 commit `e452ed1`
- [x] Bronze verified 41,188 × 21
- [x] Silver verified accepted 41,188 / rejected 0
- [x] Gold verified 926 / 12 / 41,188 / 2
- [x] Pipeline full run green (high concurrency + session tag)
- [x] Semantic model relationships + month sort verified
- [x] DAX 20 measures created + values verified
- [x] Power BI 6-page report built + KPI gate verified, published ws-marketing + Data Engineering Portfolio P4
- [ ] Real screenshots captured before trial ends (schematic previews only so far)
- [x] Phasewise commits Phase 1–4 complete (`e452ed1`, `b5e55c1`, `4d81442`, `335cbe1`); Phase 5 final docs follows
- [x] GitHub repo pushed public, README/badges rendering + raw assumptions verified
- [x] Pipeline Copy from GitHub implemented; [ ] full rerun green proof screenshot pending
- [x] README/docs status updated to final truth in this correction
- [ ] Optional demo video linked

---

<div align="center">

### Built with ❤️ using Microsoft Fabric, PySpark, Delta Lake and Power BI

**Happy Coding! 🚀**

[🏠 README](README.md) · [💼 My GitHub](https://github.com/shubhamthakur9771?tab=repositories)

</div>

---

## Final completion addendum (31 Dec 2026)

### Semantic model and report v3 (Import, Project 3 style)

Final files are in `powerbi/`: `marketing_campaign.pbip`, `marketing_campaign.Report/`, `sm_marketing.SemanticModel/`, `theme.json`, `README.md`.
Parameters in `sm_marketing.SemanticModel/definition/expressions.tmdl`:
`SqlEndpointServer = "REPLACE_WITH_SQL_ENDPOINT_SERVER"`, `LakehouseDatabase = "lh_marketing"`, `SchemaName = "dbo"`.
Each Gold table partition is Import mode with M pattern `Sql.Database(SqlEndpointServer, LakehouseDatabase)` then `Source{[Schema=SchemaName, Item="<table>"]}[Data]`.
Get server from Fabric SQL analytics endpoint `lh_marketing` connection string: Server is `Data Source` value, Database is `Initial Catalog` value. In Desktop: Transform data → Edit parameters → paste server only → Refresh → Organizational credentials. Verify Contacts 41,188, Subscriptions 4,640, Conversion 11.27%, Net Value 176,661.
Before Git commit, reset real server back to `REPLACE_WITH_SQL_ENDPOINT_SERVER`; never commit `.pbi/cache.abf`, passwords, tokens, tenant GUIDs or real endpoint.

### Combo chart fix

Desktop showed custom visual `lineClusteredColumnChart` missing. Native PBIR type is `lineClusteredColumnComboChart` with buckets Category=`dim_month[month_name]`, Y=`Contacts`, Y2=`Conversion Rate %`. Final zip PBIP is corrected to native type. Manual Desktop fix equivalent: select placeholder → Visualizations → Line and clustered column chart → re-check fields. KPI cards may abbreviate 41K/177K; set Callout value Display units=None for exact 41,188/176,661.

### Publish and credentials check

Publish from Desktop Home page to `ws-marketing`, verify, then Publish also to Data Engineering Portfolio and move report/model to P4 folder. In Service semantic model Settings → Data source credentials: configure Organizational/OAuth2 if a SQL source is listed, then Refresh now. If it says **No data sources found**, check you opened semantic model not report, check Parameters section for `SqlEndpointServer`, try Refresh now, and check report lineage/model workspace. Refresh success means credentials/connection already work; do not delete models until report binding verified.

### Pipeline capacity fix recap

`TooManyRequestsForCapacity` HTTP 430 was Spark session capacity, not code. Stop manual notebook sessions in Monitor, close notebook tabs, enable Workspace settings → Data Engineering/Science → Spark settings → High concurrency → For pipeline running multiple notebooks, set same session tag `marketing_medallion` (letters/numbers/underscores only, no hyphen) on bronze/silver/gold activities, rerun entire pipeline.

### Screenshots, commits, GitHub, Copy activity

Capture real screenshots per `docs/screenshots/README.md` before trial ends about 28 Feb 2027; schematic previews are labelled preview-*.png and must be replaced for portfolio proof.
Phasewise commits done Phase 1 `e452ed1`, Phase 2 `b5e55c1`, Phase 3 `4d81442`, Phase 4 `335cbe1`; Phase 5 final docs commit follows.
GitHub push done to public `marketing-analytics-fabric` (4 commits before final docs, HEAD `335cbe1`), raw assumptions URL verified: `https://raw.githubusercontent.com/shubhamthakur9771/marketing-analytics-fabric/main/config/assumptions.csv`. Pipeline Copy activity implemented by owner 31 Dec 2026: HTTP source raw URL (anonymous Connection = linked service analogy) → Lakehouse Files `reference/assumptions.csv` → On success → bronze. Full rerun green proof screenshot and Gold-count re-verification remain pending; do not claim rerun success until seen.

### Troubleshooting quick table

| Symptom | Fix |
|---|---|
| SQL endpoint not in workspace list | Open lakehouse dropdown switch to SQL analytics endpoint, or OneLake catalog search type SQL analytics endpoint |
| Placeholder/server error | Edit parameters, server only no https/database/quotes |
| Table/key not found | Check Database and SchemaName in SQL endpoint explorer |
| No data sources found | Check semantic model vs report, Parameters, Refresh now, lineage |
| Combo custom visual missing | Native Line and clustered column chart / `lineClusteredColumnComboChart` |
| KPI 41K/177K | Display units None for exact values |
