# AI-Enabled Data Engineer Mission Map (Codebasics)

Your week-by-week mission map to become a job-ready AI-enabled data engineer, with free resources.

**Learn → Do → Show → Approach.** Learn just enough, build 4 real projects, show your work, then approach jobs with proof.

## Start here

1. Download [`download/Data Engineer Mission Map.html`](download/). Open it in any browser. It works offline.
2. Tap **Customise** to fit it to you: where you start, what you already know, hours per week, your industry.
3. Tap **Sync with GitHub** any time you are online. It pulls the latest map and this week's job pulse from this repo.
4. Tick tasks as you go. Download the Excel tracker from the page and connect it (Chrome or Edge): every tick saves into it.

No job guarantee. This map builds real skills and proof of work.

## The 4 missions

| # | Mission | Kit |
|---|---|---|
| 1 | Batch Pipeline: messy files and a paged API into a Postgres star schema with SCD Type 2 | [missions/de-mission-1-batch-pipeline](missions/de-mission-1-batch-pipeline) |
| 2 | Lakehouse: two merged companies, bronze, silver and gold on Databricks, incremental MERGE | [missions/de-mission-2-lakehouse](missions/de-mission-2-lakehouse) |
| 3 | Production Pipeline: dbt, Airflow, data contracts, tests, CI/CD, backfills and alerts | [missions/de-mission-3-production-pipeline](missions/de-mission-3-production-pipeline) |
| 4 | AI-Ready Data: AI enrichment checked against people, a governed Genie space, a synced vector index | [missions/de-mission-4-ai-ready-data](missions/de-mission-4-ai-ready-data) |

Every kit has a brief, starter code, a data generator for 6 industries (retail, banking, healthcare, food delivery, manufacturing, HR) and tests.

## What is in this repo

| Folder | What it holds |
|---|---|
| `download/` | The offline page |
| `missions/` | The 4 mission kits |
| `content/mission-map.yaml` | Everything in the map, in one file the team edits. Built from the Codebasics Data Engineering Roadmap 2026 and the Live AI Data Engineering Bootcamp plan |
| `content/mission-map.json` | Built automatically from the YAML. The page reads this |
| `data/job-pulse.json` | Skills the latest 1,000 data engineer jobs require, refreshed every Monday |
| `data/data-engineer-jobs.csv` | The job list behind the pulse, with links |
| `skills/` | Free Claude skills: an AI tutor for this map, and interview practice on your missions |
| `page/` | The page source. `cd page && npm install && cd .. && python page/build.py` |
| `scripts/` | The content checker and the weekly job scan |

## For the Codebasics team

- **Edit content:** `content/mission-map.yaml` on GitHub, then commit. A GitHub job checks it and publishes the JSON within a minute. Guide: [`content/HOW-TO-EDIT.md`](content/HOW-TO-EDIT.md). Review copy: [`content/CONTENT-PACK.md`](content/CONTENT-PACK.md).
- **Weekly job pulse:** `.github/workflows/jobs-pulse.yml` runs every Monday. Search terms: Data Engineer, Azure Data Engineer, AWS Data Engineer, Big Data Engineer, Databricks Data Engineer, in 8 countries. Keeps the latest 1,000 data engineer posts and counts only **required** skills.
  - One-time setup: add the repo secret `APIFY_TOKEN` (Settings → Secrets and variables → Actions). A scan makes 60 small Apify calls (12 sources x 5 search terms). Each call is capped at $1; a full scan costs about $1 in total (the AI map scan of 21 Dec 2026 cost $0.89). Set a monthly spending limit in Apify as the overall guard.
  - Job descriptions are only read to count skills. They are never stored here.
- **Public access:** the Sync button reads this repo through `raw.githubusercontent.com`, which works only for a **public** repo.
- **Change log for Dhaval:** `docs/Mission Map changes.html`. **Prompt to continue with Claude:** `docs/PROMPT-FOR-CLAUDE.md`.
