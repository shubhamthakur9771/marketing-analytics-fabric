# 📸 Screenshot Checklist — Marketing Campaign Analytics

> ⏳ **Status: pending capture.** No fabricated portal screenshots are
> included in this package. Capture real screenshots from Fabric/Power BI
> **before the trial ends (about 28 Feb 2027)**, using the exact filenames
> below so README image links render without edits.

## Capture rules

- Use exact filenames. Lowercase, hyphens, `.png`.
- Capture at high resolution, full page/visual area, no browser clutter
  where possible. Keep KPI values readable.
- Clear all slicers before report screenshots (unfiltered headline values).
- Check every screenshot for secrets: no passwords, tokens, account IDs,
  personal email visible. Crop account menus out.
- After capture, uncomment the image block in `../../README.md`,
  commit screenshots, and update the README status table.

## Fabric screenshots (capture now, DE + model already verified)

| # | Filename | What to show | Must be visible |
|---:|---|---|---|
| 1 | `fabric-01-workspace.png` | Workspace `ws-marketing` item list | Lakehouse, 3 notebooks, pipeline, semantic model (report after build) |
| 2 | `fabric-02-lakehouse.png` | Lakehouse `lh_marketing` | `Files/landing`, `Files/reference`, Tables incl. Gold tables |
| 3 | `fabric-03-pipeline.png` | Pipeline `pl_marketing` canvas + last run | bronze → silver → gold, all Succeeded |
| 4 | `fabric-04-semantic-model.png` | `sm_marketing` model diagram | 4 tables, 2 relationships, dq_summary unconnected |
| 5 | `fabric-05-notebook-gold.png` | Notebook `03_gold` output (optional) | dim_segment 926, dim_month 12, fact 41188, dq 2 |

## Power BI screenshots (after report build)

| # | Filename | Page | Unfiltered KPI check |
|---:|---|---|---|
| 6 | `powerbi-01-campaign-overview.png` | Campaign Overview | 41,188 / 4,640 / 11.27% / 176,661 / 46.47% |
| 7 | `powerbi-02-who-responds.png` | Who Responds | Conversion, Lift, Priority, Previously cards |
| 8 | `powerbi-03-call-effort.png` | Call Effort | 105,754 calls, ≈2.57/contact, assumptions note |
| 9 | `powerbi-04-whom-to-call-next.png` | Whom To Call Next | Ranked segment table, Call/Review flags |
| 10 | `powerbi-05-data-quality.png` | Data Quality | Accepted 41,188, Rejected 0, limitations text |

## Optional extras

| Filename | What to show |
|---|---|
| `fabric-06-pipeline-copy-github.png` | Copy activity from GitHub raw URL (after push + rerun) |
| `github-01-repo-readme.png` | GitHub repo README rendering with badges |
| `demo-video-link.txt` | 2-minute walkthrough video URL (text file, not a screenshot) |

## After capture checklist

- [ ] All filenames exact, PNG, readable at GitHub README width
- [ ] No secrets/personal email/account IDs visible
- [ ] README screenshot table updated ⏳ → ✅
- [ ] README image block uncommented, links verified locally + on GitHub
- [ ] Screenshots committed phasewise (docs/screenshots commit)


## Included schematic previews

`preview-0-home-dashboard.png` to `preview-5-data-quality.png` are design previews only, not live screenshots.

## Real screenshots still to capture

- `fabric-01-workspace.png` ws-marketing item list
- `fabric-02-lakehouse.png` lh_marketing Files/Tables
- `fabric-03-pipeline.png` pl_marketing canvas + successful run
- `fabric-04-semantic-model.png` model diagram/relationships
- `powerbi-0-home-dashboard.png`
- `powerbi-1-campaign-overview.png`
- `powerbi-2-who-responds.png`
- `powerbi-3-call-effort.png`
- `powerbi-4-whom-to-call-next.png`
- `powerbi-5-data-quality.png`

Capture from Data Engineering Portfolio P4 report, slicers cleared, Home default, no secrets/tenant IDs visible.
