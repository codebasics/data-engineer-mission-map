# Job pulse data

| File | What it is |
|---|---|
| `job-pulse.json` | Share of the latest 1,000 data engineer job posts (8 countries) that **require** each skill. Nice-to-haves are not counted. Refreshed every Monday by `.github/workflows/jobs-pulse.yml` |
| `data-engineer-jobs.csv` | One row per job: title, company, location, country, source, date, years of experience, link, required skills |

Full job descriptions are only read to find skills. They are never stored here. Each row links back to the original post.
