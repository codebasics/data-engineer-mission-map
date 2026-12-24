"""Data Engineer Mission Map changes log, for Dhaval, Hem and the data engineering team (Harun, Kirandeep).

Add new entries at the top of CHANGES (newest batch first), then run from the repo root:
    python docs/changes.py
It writes docs/Mission Map changes.html (light theme). Status values: "Needs team OK", "Done", "Question".
"""
import html, sys, os, datetime

DOC = "Data_Engineering_Roadmap_2026.docx"
OK, DONE, Q = "Needs team OK", "Done", "Question"
I = lambda area, what, why, source, where, status=OK: dict(area=area, what=what, why=why, source=source, where=where, status=status)

CHANGES = [
  {"date": "23 Dec 2026", "title": "Review before publishing", "items": [
    I("Cohort box", "Removed 'Cohort 4 starts Saturday 9 Jan 2027'. The box now points to the bootcamp page for the next start date.",
      "The live bootcamp page says Cohort 1, and dates go stale inside a downloaded file.", "Bootcamp page, checked 23 Dec 2026", "cohort", DONE),
    I("How to use this map", "The 'Video coming soon' box is now a five-step guide. When the video is ready, add its id in content/mission-map.yaml and it appears by itself.",
      "The page is complete without a video, and nobody has to edit or resend the page later.", "Kiran", "Stuck? Get help", DONE),
    I("GitHub links", "Mission kits, AI skills, Sync, job pulse and job list now point to github.com/codebasics/data-engineer-mission-map.",
      "The repo is public in the codebasics organisation.", "Hem", "All GitHub links", DONE),
    I("Bootcamp link", "The Join the bootcamp button and the footer link now go to codebasics.io/live-bootcamp/ai-data-engineering-bootcamp.",
      "They used the old Data Engineering Bootcamp for Analysts address.", "Kiran", "cohort, links", DONE),
    I("Claims", "'The first mission map that updates automatically every week' is now 'A mission map that stays up to date'. Lines that quoted 1,000 job posts are reworded, and the link to the job list stays hidden until the first job pulse has run.",
      "No job pulse has run yet, so the page had no data behind those lines. The new wording matches the AI map.", "Page review", "Hero, Learn step, outreach block", DONE),
    I("Checklists", "Each learning block now shows its topics ('What to cover'). The LinkedIn block shows them as 'Your checklist'.",
      "The task said 'tick every item on the checklist', but the checklist never appeared on the page.", "Page review", "All blocks", DONE),
    I("Video chapters", "Chapters after a 'Stop at' point are hidden. New skip_if: 0 marks a chapter that another block already covers. Repeated chapters are removed from the data modelling block. Skip levels are adjusted so every block's videos fit inside its hours.",
      "SQL asked for 14.8 hours of video in a 12-hour block, dbt 8.5 hours in 6, and the cloud video told learners to watch a 1 h 52 min section it also said to skip.", "Chapter times added up against block hours", "All long videos"),
    I("Hours", "dbt 6 to 8, data modelling 6 to 8, lakehouse 6 to 7.", "The videos plus the task did not fit.", "Same check", "Phases 2, 3 and 4"),
    I("DSA", "2 to 3 problems for a 1-hour week, 5 to 6 for a 2-hour week.", "5 to 6 problems do not fit in one hour.", "Page review", "Weekly DSA", DONE),
    I("Links", "Databricks Free Edition, Linux Journey, Snowflake guides and metric views now point to the current pages. Vector Search is now called AI Search. The referral method link is a LinkedIn post, not a video. The fit test needs a free login, and the page says so.",
      "Old addresses redirect, and the bit.ly link for Databricks lands on a malformed sign-up address.", "Link check, 23 Dec 2026", "Resources", DONE),
    I("Tracker", "Connecting a blank tracker no longer resets the start date to the day the file was made. This page no longer shares its saved file link with other Mission Maps.",
      "A learner starting in March would have been shown as months behind.", "Tracker test", "Tracker", DONE),
    I("Mission kits", "M1 and M3 read .env, so the chosen industry works outside Docker. M2 uses MERGE WITH SCHEMA EVOLUTION and duplicate exports keep the same customer. M3 now runs day 14, and sla.md has the real table name. M4 uses the AI Search client.",
      "Found by running the kits end to end.", "Kit tests, 23 Dec 2026", "missions/", DONE),
    I("Spelling and tidy-up", "British spelling on the page (Customise, modelling). The layoffs Short is removed. Code left over from the AI map is removed.",
      "House style, and no fear-based motivation.", "Codebasics house style", "Whole map"),
  ]},
  {"date": "17 Dec 2026", "title": "A new mission map for AI-enabled data engineers, built the same way as the AI engineer map", "items": [
    I("Format", "The week-by-week roadmap becomes a Mission Map: an offline page with Customize, 4 missions with starter kits, a weekly job pulse, an Excel tracker and Sync with GitHub. Same design and code as the AI Engineer Mission Map.",
      "Hem: do a mission map for the AI-enabled data engineer, similar to the AI engineer one.", "Hem", "Whole map", DONE),
    I("Structure", "30 weeks in 4 phases become 6 phases, each closed by a mission: Foundations; Data modeling and your first pipeline (Mission 1); Spark, Databricks and the lakehouse (Mission 2); Orchestrate, test and stream (Mission 3); The AI layer (Mission 4); Interviews and the job hunt. Plus an optional Advanced phase.",
      "Missions after every phase keep learners building, not only watching. The order follows the roadmap doc.", "Roadmap doc order; AI map pattern", "Phases"),
    I("Time", "About 250 hours for a fresher (about 13 weeks at 20 hours a week) instead of 6 to 8 months. Software engineers and data professionals get about 11 to 12 weeks after Customize.",
      "Same promise as the AI map: just enough, then build. The roadmap's 30 weeks assume about 10 hours a week; the map lets the learner set hours.", "AI map pattern", "Customize, hero line"),
    I("SQL", "SQL is a full 12-hour block in Phase 1 with window functions, CTEs, MERGE and reading query plans, plus DataLemur practice from week 2.",
      "SQL is the most asked skill in data engineer posts (SQL 45.2% and Python 42.7% in the rebrand research). Interviews start with a live SQL round.", "Rebrand plan stats; job pulse", "Phase 1"),
    I("Python", "Python basics and Python for DE (weeks 1 to 3) merge into one 10-hour block focused on files, logging, paged APIs with retries, and Pandas to Parquet. pytest moves to the first pipeline block.",
      "Less theory, more of what a pipeline needs.", "Roadmap weeks 1 to 3", "Phase 1"),
    I("Linux", "Linux moves from week 7 to Phase 1, together with Git.", "You need the terminal from the first pipeline.", "Roadmap week 4 and 7", "Phase 1"),
    I("Docker", "Docker moves from week 11 to Phase 2, before the first mission.", "Mission 1 ships with docker compose.", "Roadmap week 11", "Phase 2"),
    I("Cloud", "Batch ETL on cloud (weeks 9 to 10) becomes 'One cloud, well': storage, Data Factory or Glue, IAM, secrets, cost, and what Fabric is. Placed with Spark in Phase 3.",
      "Mission 2 lands files from S3 or ADLS. Azure first for India, AWS for the US.", "Roadmap weeks 9 to 10; job pulse", "Phase 3"),
    I("Snowflake", "Snowflake moves from core (weeks 16 to 17) to the optional Advanced phase as 'A second platform: Snowflake or Fabric'.",
      "Databricks is the main platform in our bootcamp and videos. One platform deep beats two shallow ones for freshers. Experienced learners still get it.", "Bootcamp plan", "Advanced phase"),
    I("Streaming", "Kafka stays core but moves into Phase 4 with Spark Structured Streaming. Flink moves to Go deeper.",
      "Streaming appears in many posts, but freshers rarely build Flink. Mission 3's stretch is a streaming leg.", "Roadmap weeks 18 to 19", "Phase 4, Go deeper"),
    I("Data quality", "Data quality and reliability (weeks 22 to 23) and CI/CD (weeks 24 to 26) merge into one block in Phase 4, before the production mission.",
      "Mission 3 needs them together: contracts, tests, CI on every pull request, runbooks.", "Roadmap weeks 22 to 26", "Phase 4"),
    I("AI layer (new)", "A new Phase 5: AI inside pipelines (ai_query, ai_classify, ai_extract, checking AI output), semantic layer and governance (metric views, Genie, agents and MCP with read-only access), and embeddings, vector search and RAG pipelines.",
      "This is what makes the map 'AI-enabled'. It mirrors sessions S08, S13 and S18 of the Live AI Data Engineering Bootcamp plan.", "Session_Plan_AI_DE.xlsx (8 Dec)", "Phase 5"),
    I("AI coding tools (new)", "A block on Claude Code and Cursor in Phase 1: plan first, review every diff, never ship code you cannot explain.",
      "Harun's workflow video shows this is now daily work for data engineers.", "AI Era Data Engineer video (30 Nov)", "Phase 1"),
    I("Missions", "OpsPulse (the roadmap's running project) becomes 4 missions with kits: Batch Pipeline (API and files into a Postgres star schema with SCD Type 2), Lakehouse (two merged companies on Databricks), Production Pipeline (dbt, Airflow, contracts, CI, backfills), AI-Ready Data (AI enrichment checked against people, Genie, synced vector index).",
      "Each mission is one hireable portfolio project, with data for 6 industries and checks the learner can run.", "Roadmap OpsPulse thread; FMCG and Lakebase projects", "missions/"),
    I("Career", "LinkedIn checklist and 'Build your network from week 1' move to day 1. Cold email, referral method, mentoring and Toastmasters are kept and grouped in the job hunt phase.",
      "Same Approach pattern as the AI map.", "Roadmap weeks 1, 4, 5, 27 to 30", "Before you start, Phase 6"),
    I("Resources", "Codebasics videos first (Databricks tutorial, FMCG and Spark Declarative Pipelines projects, DE fundamentals, Lakebase, Harun's workflow). Best free outside videos where we have none: Luke Barousse (SQL for DE, dbt), Data with Baraa (warehouse project), coder2j (Airflow), Hello Interview (Kafka), freeCodeCamp. Each long video has chapters marked watch or skip by skill level.",
      "Free and specific, as in the AI map.", "vidIQ search of the Codebasics channel", "All blocks"),
    I("DSA", "DSA is lighter than in the AI map: 2 hours a week for big product companies, 1 for both, 0 for service companies and startups. SQL problems count more.",
      "Data engineer interviews lead with SQL.", "Roadmap interview section", "Customize"),
    I("Job pulse", "A weekly scan of the latest 1,000 data engineer posts in 8 countries (search terms: Data Engineer, Azure Data Engineer, AWS Data Engineer, Big Data Engineer, Databricks Data Engineer). Counts required skills only, as in the AI map.",
      "Keeps the map honest about what jobs ask for.", "AI map method", "data/, Job pulse section", Q),
  ]},
]

QUESTIONS = [
  "Mission 3 and its video use Airflow 2. Airflow 3 is the current version. Do we move the kit to Airflow 3 now or later?",
  "Is Snowflake optional OK, or should it stay core next to Databricks?",
  "Is the Phase 5 AI layer the right depth for freshers, or should part of it be Advanced?",
  "Who owns this map's content on GitHub: Harun, Kirandeep or the content team?",
  "The first job pulse needs the APIFY_TOKEN secret in the new repo. OK to run it weekly at the same budget as the AI map?",
]

CSS = """
body{font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f6f8fb;color:#1b2433;margin:0;line-height:1.55}
.w{max-width:980px;margin:0 auto;padding:32px 20px 60px}
h1{font-size:30px;margin:0 0 6px}h2{font-size:20px;margin:34px 0 10px}
.lede{color:#4a5568;margin:0 0 18px}
.sum{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0 6px}
.chip{background:#fff;border:1px solid #dfe5ee;border-radius:999px;padding:6px 12px;font-size:14px}
.chip b{color:#2563eb}
.batch{background:#fff;border:1px solid #e3e8f0;border-radius:14px;margin:16px 0;overflow:hidden}
.bh{padding:14px 18px;border-bottom:1px solid #eef1f6;display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
.bh h3{margin:0;font-size:17px}.bh .d{color:#718096;font-size:14px}
.it{padding:14px 18px;border-bottom:1px solid #f0f3f8;display:grid;grid-template-columns:120px 1fr;gap:6px 16px}
.it:last-child{border-bottom:0}
.ar{font-weight:700;font-size:13px;color:#2563eb;text-transform:uppercase;letter-spacing:.03em}
.wh{font-weight:600}.mt{font-size:14px;color:#4a5568}.mt b{color:#1b2433}
.st{display:inline-block;font-size:12px;font-weight:700;border-radius:6px;padding:2px 8px;margin-top:6px}
.s-ok{background:#fff4e5;color:#b45309}.s-done{background:#e7f8ef;color:#15803d}.s-q{background:#eef2ff;color:#4338ca}
ol{background:#fff;border:1px solid #e3e8f0;border-radius:14px;padding:16px 16px 16px 40px}ol li{margin:6px 0}
.ft{color:#718096;font-size:13px;margin-top:30px}
@media(max-width:640px){.it{grid-template-columns:1fr}}
@media print{body{background:#fff}.batch,ol{break-inside:avoid}}
"""

def e(x): return html.escape(str(x))

def build(out):
    n = sum(len(b["items"]) for b in CHANGES)
    need = sum(1 for b in CHANGES for i in b["items"] if i["status"] == "Needs team OK")
    q = sum(1 for b in CHANGES for i in b["items"] if i["status"] == "Question")
    cls = {"Needs team OK": "s-ok", "Done": "s-done", "Question": "s-q"}
    h = [f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Data Engineer Mission Map: changes</title><style>{CSS}</style></head><body><div class='w'>",
         "<h1>AI-Enabled Data Engineer Mission Map: changes</h1>",
         f"<p class='lede'>Everything in this Mission Map that differs from the data engineering roadmap doc, <i>{e(DOC)}</i>, with why we changed it and where it came from. Newest first. This page is updated with every change.</p>",
         f"<div class='sum'><span class='chip'><b>{n}</b> changes</span><span class='chip'><b>{need}</b> need the team's OK</span><span class='chip'><b>{q}</b> open questions</span><span class='chip'>Updated {e(datetime.date.today().strftime('%d %b %Y'))}</span></div>",
         "<h2>Questions for our call</h2><ol>" + "".join(f"<li>{e(x)}</li>" for x in QUESTIONS) + "</ol>",
         "<h2>All changes</h2>"]
    for b in CHANGES:
        h.append(f"<section class='batch'><div class='bh'><h3>{e(b['title'])}</h3><span class='d'>{e(b['date'])}</span></div>")
        for i in b["items"]:
            meta = f"<b>Why:</b> {e(i['why'])}"
            if i.get("source"): meta += f"<br><b>Source:</b> {e(i['source'])}"
            meta += f"<br><b>Where:</b> {e(i['where'])}"
            h.append(f"<div class='it'><div class='ar'>{e(i['area'])}</div><div><div class='wh'>{e(i['what'])}</div><div class='mt'>{meta}</div><span class='st {cls.get(i['status'],'s-q')}'>{e(i['status'])}</span></div></div>")
        h.append("</section>")
    h.append("<p class='ft'>Source of this page: docs/changes.py in the GitHub repo. Content edits go in content/mission-map.yaml on GitHub (codebasics/data-engineer-mission-map).</p></div></body></html>")
    open(out, "w", encoding="utf-8").write("".join(h))
    print(f"{n} changes, {need} need OK, {q} questions ->", out)

if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "Mission Map changes.html"))
