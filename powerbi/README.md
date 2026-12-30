# Marketing Campaign Analytics — Power BI v3 (Import mode, Project 3 style)

Complete PBIP package: semantic model `sm_marketing` + report **Marketing Campaign Analytics**.
6 pages (Home + Campaign Overview, Who Responds, Call Effort, Whom To Call Next, Data Quality),
99 visuals, Emerald/Charcoal theme, different KPI cards and slicers per page, all 20 DAX measures
with formats, relationships, `month_name` sorted by `month_no`, keys hidden.

## Why v3 changed route (honest tradeoff)

- v2 used Direct Lake on OneLake with WorkspaceId/LakehouseId parameters. In Desktop it failed:
  "Query Evaluation failed for query: DirectLake - lh_marketing" / Refresh "Query parameters" error.
- v3 works like Project 3 yesterday: **Import mode**. Tables are imported from the Fabric Lakehouse
  **SQL analytics endpoint** using `Sql.Database` M queries. You paste one server value in Desktop
  Edit parameters, Refresh, Publish to Service, set credentials, Refresh in Service. No remote-model
  dialog, no Lakehouse GUID editing in TMDL files.
- Tradeoff, stated honestly: Fabric lakehouse + pipeline remain the Gold source of truth
  (Bronze/Silver/Gold medallion in `lh_marketing`, pipeline `pl_marketing`). Power BI holds an
  Import snapshot; after each pipeline rerun you press Refresh (Desktop or Service) to pull new Gold
  data. It is not Direct Lake live framing. Direct Lake can be revisited later as an optional
  future model; do not claim Direct Lake for this published v3 report.

## Parameters you configure in Desktop

| Parameter | Default in zip | What to put |
|---|---|---|
| `SqlEndpointServer` | `REPLACE_WITH_SQL_ENDPOINT_SERVER` | SQL analytics endpoint server, copied from Fabric (step 1 below). Looks like `xxxxxxxx.datawarehouse.fabric.microsoft.com` — paste server only, no `https://`, no database name, no quotes. |
| `LakehouseDatabase` | `lh_marketing` | Database name from the same connection string. Usually the lakehouse name `lh_marketing`; if connection string shows a different database/catalog, copy that exact value. |
| `SchemaName` | `dbo` | Schema shown in SQL endpoint explorer. Lakehouse schemas were created OFF, so tables are expected as `dbo.fact_contact` etc. If explorer shows another schema, put that exact schema. |

Each table query is simple and readable, for example:

```powerquery
let
    Source = Sql.Database(SqlEndpointServer, LakehouseDatabase),
    Table = Source{[Schema = SchemaName, Item = "fact_contact"]}[Data]
in
    Table
```

Same pattern for `dim_segment`, `dim_month`, `dq_summary`.

## Exact guide

### 1. Copy SQL endpoint server from Fabric

1. Fabric → workspace `ws-marketing` → open **SQL analytics endpoint** `lh_marketing`
   (the SQL endpoint item, not the Lakehouse item).
2. Settings / connection details → copy **SQL connection string**.
   It looks like: `Server=<server>;Database=lh_marketing;...`
3. Note `<server>` value for `SqlEndpointServer` and Database value for `LakehouseDatabase`.
4. In the SQL endpoint explorer, confirm tables `fact_contact`, `dim_segment`, `dim_month`,
   `dq_summary` and their schema (expected `dbo`). Note schema for `SchemaName` if different.
5. Do not delete old semantic models yet if a report is bound to them. Delete old models only
   after v3 publishes and verifies (step 7). If you already deleted your model, continue with v3;
   nothing in v3 depends on the old model.

### 2. Open PBIP in Power BI Desktop (Windows)

1. Unzip to a short path, for example `C:\p4\`.
2. Double-click `marketing_campaign.pbip`.
   - The `.pbip` file points to `marketing_campaign.Report`; the report points by path to the
     included local `sm_marketing.SemanticModel` folder. Both folders are in this zip, so Desktop
     opens the local Import model. There should be **no** "Set up the remote model" dialog.
3. Sign in with your college/work-school Fabric account (not Gmail) if prompted.
4. Visuals may show errors/blank before first refresh because the server parameter is still a
   placeholder. That is expected. Do not click "Fix this" on visuals.

### 3. Edit parameters and Refresh in Desktop

1. Home ribbon → **Transform data** dropdown → **Edit parameters**.
2. Set:
   - `SqlEndpointServer` = copied server value only.
   - `LakehouseDatabase` = copied database value (default `lh_marketing`).
   - `SchemaName` = `dbo` unless explorer showed another schema.
3. Click **OK**.
4. Home → **Refresh**.
5. Credentials prompt: **Organizational account** → sign in with college account.
   Privacy level: Organizational if asked.
6. Wait for all 4 tables to load: `fact_contact`, `dim_segment`, `dim_month`, `dq_summary`.

### 4. Verify in Desktop before publishing

Clear all slicers on Home. Expected values:

| Check | Expected |
|---|---|
| Contacts | 41,188 |
| Subscriptions | 4,640 |
| Conversion Rate % | 11.27% |
| Net Value (assumed) | 176,661 |
| Total Calls | 105,754 |
| ROI % (assumed) | 46.47% |
| Accepted Rows / Rejected Rows | 41,188 / 0 |

Click every page, test slicers, Home navigation and Back buttons, check no clipped KPI values,
no visual errors. Save (Ctrl+S). Note: saving writes local cache/settings inside the PBIP folders;
do not commit `.pbi/cache.abf` or local settings to Git, and never commit the real SQL endpoint
server value if you consider it private — reset parameter to placeholder before Git push, like
Project 2 host/path sanitization.

### 5. Publish to Service / Fabric workspace

1. Home → **Publish**.
2. Select workspace **`ws-marketing`**.
3. If a semantic model/report with same name exists and Desktop asks replace: choose **Replace**
   only after step 4 values verified. This publishes model `sm_marketing` + report
   **Marketing Campaign Analytics** from this PBIP.
4. Open report in Power BI Service/Fabric. Confirm it opens on **Home Dashboard**.
   If it opens on another page, go to Home page in Service, Save, reopen.

### 6. Configure Service credentials and Refresh

Import mode needs data source credentials in Service for refresh:

1. Service/Fabric → workspace `ws-marketing` → semantic model `sm_marketing` → **Settings**.
2. **Data source credentials** → Edit credentials for the SQL endpoint source.
3. Authentication method: **Organizational account** (OAuth2), sign in with college account.
   Privacy level: Organizational.
4. Back to workspace → `sm_marketing` → **Refresh now**.
5. Wait refresh success, open report, re-verify Home KPI values and slicers on each page.
6. After future pipeline reruns in Fabric, repeat Refresh now here to pull new Gold data.

### 7. Delete old models safely (last step)

1. Only after v3 report in Service verifies: check workspace lineage/report binding points to the
   newly published `sm_marketing`.
2. Delete old duplicate models (`sm_marketing_v2`, `sm_marketing_v3`, or old Direct Lake model)
   only if they are duplicates/unused and no report is bound to them.
3. Reopen the report after deletion to confirm nothing broke.

### 8. Screenshots for README/docs

Take real Service screenshots per page (Home + 5 pages), plus pipeline run and lakehouse tables.
Save with the filenames in the docs screenshots checklist, then update README/docs status:
Import-mode Power BI published, values verified, publish date. Keep the honest tradeoff note.

## Troubleshooting

| Symptom | Fix |
|---|---|
| "Set up the remote model" dialog appears | You opened v2, not v3. Close, unzip v3 fresh, open its `marketing_campaign.pbip`. |
| Refresh error mentioning `REPLACE_WITH_SQL_ENDPOINT_SERVER` | Edit parameters step missed. Paste real server, Refresh again. |
| Login failed / cannot connect to server | Server value wrong: paste server only from connection string, no `https://`, no `;Database=...` part. Sign in Organizational college account. |
| Database not found | `LakehouseDatabase` must match connection string Database value exactly, usually `lh_marketing`. |
| Table/key not found: `fact_contact` | Schema wrong. Check SQL endpoint explorer schema; set `SchemaName` to that schema (expected `dbo` because lakehouse schemas off). Confirm Gold tables exist in lakehouse. |
| Visual field errors after refresh | Refresh did not complete for all tables, or old model opened. Refresh again, check Data pane tables/measures exist. |
| Service refresh fails credentials | Step 6: set Organizational credentials on `sm_marketing` data source, then Refresh now. |
| Values differ | Clear slicers/filters first. Then check pipeline Gold counts: fact 41,188, dim_segment 926, dim_month 12, dq_summary 2. |
| Month order wrong | Model already sorts `month_name` by `month_no`; Jan/Feb have no contacts in source data, so Mar–Dec is expected. |

## Contents

- `marketing_campaign.pbip` — entry point
- `marketing_campaign.Report/` — PBIR report, byPath to local model
- `sm_marketing.SemanticModel/` — TMDL Import model, parameters in `definition/expressions.tmdl`
- `theme.json` — Emerald/Charcoal theme
- `README.md` — this guide

No secrets, tokens, passwords, or real endpoint values are included in this zip.
Assumed call cost/value figures are illustrative everywhere they appear.
Call duration is never used for targeting (known only after the call).
