"""Weekly data engineer job pulse for the Data Engineer Mission Map.

Scrapes the latest data engineer job posts from LinkedIn (8 countries), Naukri, Indeed and Glassdoor with Apify,
cleans them the same way as Dhaval's Naukri analysis, and finds which skills the jobs ACTUALLY REQUIRE:
a skill counts only when it appears outside the nice-to-have parts of the job description
(preferred, good to have, bonus, "is a plus"). Then writes two small files the Mission Map page reads:

  data/job-pulse.json           required-skill shares (all, by region, by experience), counts, dates
  data/data-engineer-jobs.csv   one row per job: title, company, location, country, source, date, years, link, skills

Search terms: Data Engineer, Azure Data Engineer, AWS Data Engineer, Big Data Engineer, Databricks Data Engineer.
Cleaning: 1) one row per job link, 2) one row per job title and company, 3) only data engineer, ETL, big data,
data platform and analytics engineer titles (managers, interns, analysts, scientists and test roles are left out).
Final list: the latest 1,000 posts, split across 8 countries by a fixed share.

Full job descriptions are only read to find skills. They are never stored in this repo.

Needs the APIFY_TOKEN environment variable (a GitHub Actions secret). A scan makes 60 Apify calls; each is capped at $1 and a full scan costs about $1 in total.
Usage:
  python scripts/jobs_pulse.py                 # scrape fresh and write data/
  python scripts/jobs_pulse.py --no-scrape     # rebuild from data/seed only (for testing)
"""
import json, re, csv, os, sys, glob, math, datetime, html, urllib.request, urllib.parse
OUT = os.environ.get("OUT_DIR", "data")
CSV_NAME = "data-engineer-jobs.csv"
from concurrent.futures import ThreadPoolExecutor

TOKEN = os.environ.get("APIFY_TOKEN", "")
API = "https://api.apify.com/v2"
KEYWORDS = [k.strip() for k in os.environ.get("JOB_KEYWORDS", "Data Engineer,Azure Data Engineer,AWS Data Engineer,Big Data Engineer,Databricks Data Engineer").split(",") if k.strip()]
# (source, country, actor, input builder, posts to fetch in total across all keywords).
# The 4 search terms return many of the same posts, so fetch about 3x each country's share.
LI = lambda loc: (lambda kw, n: {"keywords": kw, "location": loc, "datePosted": "r2592000", "limit": n})
SOURCES = [
    ("LinkedIn", "India", "valig~linkedin-jobs-scraper", LI("India"), 240),
    ("LinkedIn", "United States", "valig~linkedin-jobs-scraper", LI("United States"), 450),
    ("LinkedIn", "United Kingdom", "valig~linkedin-jobs-scraper", LI("United Kingdom"), 320),
    ("LinkedIn", "Germany", "valig~linkedin-jobs-scraper", LI("Germany"), 200),
    ("LinkedIn", "Canada", "valig~linkedin-jobs-scraper", LI("Canada"), 220),
    ("LinkedIn", "Singapore", "valig~linkedin-jobs-scraper", LI("Singapore"), 110),
    ("LinkedIn", "UAE", "valig~linkedin-jobs-scraper", LI("United Arab Emirates"), 160),
    ("LinkedIn", "Australia", "valig~linkedin-jobs-scraper", LI("Australia"), 130),
    ("Naukri", "India", "valig~naukri-jobs-scraper", lambda kw, n: {"keywords": kw, "jobAge": "30", "sort": "f", "limit": n}, 240),
    ("Indeed", "India", "valig~indeed-jobs-scraper", lambda kw, n: {"title": kw, "country": "in", "datePosted": "14", "limit": n}, 120),
    ("Indeed", "United States", "valig~indeed-jobs-scraper", lambda kw, n: {"title": kw, "country": "us", "datePosted": "14", "limit": n}, 220),
    ("Glassdoor", "United States", "valig~glassdoor-jobs-scraper", lambda kw, n: {"keywords": kw, "location": "United States", "daysOld": 30, "sortBy": "date_desc", "limit": n}, 180),
]
QUOTA = {"India": 300, "United States": 300, "United Kingdom": 130, "Germany": 70, "Canada": 70, "Singapore": 45, "UAE": 45, "Australia": 40}
KEEP = sum(QUOTA.values())   # 1,000
MAX_AGE_DAYS = 45
MIN_JOBS = 300
MIN_TEXT = 200               # posts with a shorter description are listed but not used for skill shares

TECH = {  # label: regex on lower-cased title + description (+ listed skills)
    "SQL": r"\b(sql|t-sql|pl/sql|postgres(?:ql)?|mysql|sql server)\b",
    "Python": r"\bpython\b",
    "Spark and PySpark": r"\b(spark|pyspark|spark sql|databricks)\b",
    "Databricks": r"\bdatabricks\b",
    "Cloud (AWS, Azure, GCP)": r"\b(aws|azure|gcp|google cloud|amazon web services)\b",
    "Azure data stack (ADF, Synapse, Fabric)": r"\b(azure data factory|adf|synapse|microsoft fabric|fabric|adls|azure databricks|event hubs?)\b",
    "AWS data stack (Glue, Redshift, EMR)": r"\b(glue|redshift|emr|athena|kinesis|lambda|s3)\b",
    "GCP data stack (BigQuery, Dataflow)": r"\b(bigquery|dataflow|dataproc|pub/?sub|cloud composer)\b",
    "Snowflake": r"\bsnowflake\b",
    "Data modelling and warehousing": r"\b(data model(?:l?ing)?|dimensional model\w*|star schema|snowflake schema|data warehous\w*|kimball|scd|slowly changing|fact tables?|dimension tables?)\b",
    "ETL/ELT pipelines": r"\b(etl|elt|data pipelines?|ingestion|batch processing|incremental load\w*|cdc|change data capture)\b",
    "Lakehouse (Delta, Iceberg)": r"\b(lakehouse|delta lake|delta tables?|iceberg|hudi|medallion|unity catalog|parquet)\b",
    "Airflow and orchestration": r"\b(airflow|orchestrat\w+|dagster|prefect|lakeflow|oozie|control-m|cloud composer)\b",
    "dbt": r"\bdbt\b",
    "Kafka and streaming": r"\b(kafka|streaming|flink|kinesis|event hubs?|pub/?sub|spark streaming|structured streaming)\b",
    "Data quality and observability": r"\b(data quality|data validation|great expectations|data observability|observability|data contracts?|data reliability|soda)\b",
    "Governance, security, privacy": r"\b(governance|data catalog|lineage|security|privacy|gdpr|hipaa|pii|compliance|access control|rbac)\b",
    "Git and CI/CD": r"\b(git|github|gitlab|ci/cd|azure devops|devops|jenkins|terraform|infrastructure as code)\b",
    "Docker and Kubernetes": r"\b(docker|kubernetes|k8s|containers?)\b",
    "Linux and shell": r"\b(linux|unix|shell script\w*|bash)\b",
    "Scala or Java": r"\b(scala|java)\b",
    "NoSQL (MongoDB, Cassandra)": r"\b(nosql|mongodb|cassandra|dynamodb|cosmos ?db|hbase|redis)\b",
    "Hadoop and Hive": r"\b(hadoop|hive|hdfs|mapreduce|sqoop|impala)\b",
    "BI tools (Power BI, Tableau)": r"\b(power ?bi|tableau|looker|qlik)\b",
    "AI, LLMs and GenAI": r"\b(llms?|large language models?|generative ai|gen ?ai|genai|openai|copilot|ai agents?|agentic|machine learning|ml models?|mlops|ai/ml)\b",
    "Vector search and RAG": r"\b(rag|retrieval[- ]augmented|vector (?:db|database|databases|store|search|index)|embeddings?)\b",
}
CORE = {  # core (soft) skills, as in the data engineer roadmap
    "Communication": r"\b(communication skills?|communicat\w+ (?:clearly|effectively)|written and verbal|verbal and written|excellent communication)\b",
    "Stakeholder management": r"\b(stakeholders?|business partners?|client[- ]facing|customer[- ]facing)\b",
    "Problem solving": r"\b(problem[- ]solving|analytical (?:skills|thinking|mindset)|critical thinking)\b",
    "Collaboration": r"\b(cross[- ]functional|collaborat\w+|team ?player|teamwork)\b",
    "Ownership": r"\b(ownership|self[- ]starter|self[- ]motivated|proactive|fast[- ]paced|independently)\b",
    "Product thinking": r"\b(product (?:sense|thinking|mindset)|business (?:understanding|acumen|value|impact)|user needs|customer needs)\b",
    "Documentation and presenting": r"\b(documentation|technical writing|present(?:ing|ations?) to|demos?)\b",
    "Mentoring and leadership": r"\b(mentor\w*|lead(?:ing)? (?:a )?team|leadership|coach\w*)\b",
    "Learning agility": r"\b(continuous learning|learn quickly|quick learner|stay (?:up[- ]to[- ]date|current)|keep up with)\b",
}
SKILLS = {**TECH, **CORE}
RX = {k: re.compile(v, re.I) for k, v in SKILLS.items()}

# Title filter: data engineer family only.
TITLE_IN = re.compile(r"\b(data engineers?|data engineering|etl (?:developers?|engineers?)|big data (?:engineers?|developers?)|data platform engineers?|data pipeline engineers?|databricks (?:engineers?|developers?)|lakehouse engineers?|analytics engineers?|data integration engineers?|cloud data engineers?)\b", re.I)
TITLE_ROLE = re.compile(r"\b(engineers?|engineering|developers?|architects?|leads?|specialists?)\b", re.I)
TITLE_OUT = re.compile(r"\bmanager\b|director|head of|\bvp\b|intern\b|internship|sales|support engineer|trainer|tutor|\bqa\b|tester|test engineer|data scientist|data analyst|annotat|recruit", re.I)

def ai_title(t):
    return bool(TITLE_IN.search(t) and TITLE_ROLE.search(t) and not TITLE_OUT.search(t))

# Phrases that open a nice-to-have part, and phrases that open a required (or neutral) part again.
OPT_H = r"(?:nice|good|great)[- ]to[- ]have(?:\s+(?:skills?|qualifications?|experience))?|preferred(?:\s+(?:skills?|qualifications?|experience|candidate profile))?|desirable(?:\s+skills?)?|desired skills?|bonus(?: points| skills)?|added advantage|optional skills?|plus(?: points)?"
REQ_H = r"must[- ]to[- ]have(?:\s+skills?)?|must[- ]have(?:\s+skills?)?|mandatory(?:\s+skills?)?|required(?:\s+(?:skills?|qualifications?|experience))?|requirements|key responsibilities|responsibilities|roles? (?:&|and) responsibilities|qualifications?|technical skills|key skills|skills required|experience required|what you.?ll (?:do|own|need)|what we.?re looking for|who you are|your profile|job description|job summary|about the role|role overview|educational qualification|experience"
IGN_H = r"about (?:us|the company|company)|who we are|what we offer|benefits|perks|why join(?: us)?|compensation|equal opportunity|our culture|how to apply|notice period"
HEAD = re.compile(rf"(?i)(?:^|(?<=[\n.:;!?•\-–|]))\s*({OPT_H}|{REQ_H}|{IGN_H})\s*(?::|-|–|\n|(?=\s+[A-Z]))")
OPT_RX, IGN_RX = re.compile(rf"(?i)^(?:{OPT_H})"), re.compile(rf"(?i)^(?:{IGN_H})")
SENT_OPT = re.compile(r"(?i)\b(is|are|would be|will be) (?:a )?(?:plus|bonus|advantage|added advantage|nice to have|good to have|preferred)\b|\b(?:nice|good) to have\b|\bpreferred\b|\bbonus\b|\badded advantage\b|\bdesirable\b")

def split(text):
    """Split a job description into (required, optional) text.
    Text under a nice-to-have heading, and single sentences marked as a plus, are optional.
    Everything else (responsibilities, requirements, unlabelled text) counts as required.
    Company boilerplate (about us, benefits) is dropped."""
    t = str(text or "")
    # A heading in the middle of a line ("... Generative AI Good to have skills: AWS") starts a new part.
    t = re.sub(rf"(?i)\s((?:{OPT_H}|{REQ_H}|{IGN_H}))\s*:", lambda m: "\n" + m.group(1) + ":", t)
    parts, pos, state = [], 0, "req"
    for m in HEAD.finditer(t):
        parts.append((state, t[pos:m.start(1)]))
        h = m.group(1)
        state = "opt" if OPT_RX.match(h) else "ign" if IGN_RX.match(h) else "req"
        pos = m.end()
    parts.append((state, t[pos:]))
    req, opt = [], []
    for st, seg in parts:
        if st == "ign":
            continue
        for s in re.split(r"(?<=[.!?;])\s+|\n+|\s+[•·]\s+", seg):
            if not s.strip():
                continue
            (opt if st == "opt" or SENT_OPT.search(s) else req).append(s)
    return " ".join(req), " ".join(opt)


YEARS = re.compile(r"(?i)(\d{1,2})\s*(?:\+|plus)?\s*(?:-|to|–)?\s*(?:\d{1,2})?\s*\+?\s*(?:years?|yrs?)")
def years_min(text):
    ns = [int(m.group(1)) for m in YEARS.finditer(text or "") if int(m.group(1)) <= 20]
    return min(ns) if ns else None

def band(y):
    if y is None or y == "":
        return ""
    y = int(y)
    return "0-2 years" if y <= 2 else "3-5 years" if y <= 5 else "6+ years"

def find(text):
    t = (text or "").lower()
    return [k for k, rx in RX.items() if rx.search(t)]

def call(url, data=None, timeout=600):
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None,
                                 headers={"Content-Type": "application/json", "Authorization": f"Bearer {TOKEN}"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())

def scrape(actor, inp):
    # Runs the actor, waits for it, returns its items. maxTotalChargeUsd caps the spend of this one call at $1.
    q = urllib.parse.urlencode({"maxTotalChargeUsd": "1", "timeout": "540", "format": "json", "clean": "1"})
    return call(f"{API}/acts/{actor}/run-sync-get-dataset-items?{q}", inp)

def g(d, path, default=""):
    for p in path.split("."):
        if isinstance(d, dict):
            d = d.get(p)
        else:
            return default
    return d if d not in (None, "") else default

def clean_html(s):
    s = re.sub(r"(?i)<\s*(br|/p|/li|/h\d|/div)\s*/?>", "\n", str(s or ""))
    return html.unescape(re.sub("<[^>]+>", " ", s))

def norm(src, it):
    """One job, in one shape, from any of the scrapers (and both Naukri export formats)."""
    if src == "LinkedIn":
        return dict(title=g(it, "title"), company=g(it, "companyName"), location=g(it, "location"),
                    posted=g(it, "postedDate"), url=g(it, "url"), text=clean_html(g(it, "description")), years=None)
    if src == "Naukri":
        locs = it.get("locations") or []
        loc = it.get("city") or (", ".join(l if isinstance(l, str) else l.get("label", "") for l in locs) if isinstance(locs, list) else str(locs))
        desc = it.get("description")
        desc = desc.get("full", "") if isinstance(desc, dict) else desc
        comp = it.get("company")
        comp = comp.get("name", "") if isinstance(comp, dict) else comp
        text = clean_html(desc) + "\n" + str(it.get("qualifications") or "")
        y = it.get("yearsExperienceMin")
        return dict(title=g(it, "title"), company=comp or "", location=loc, posted=it.get("postedAtIso") or it.get("createdDate") or "",
                    url=g(it, "url"), text=text, years=y if isinstance(y, int) else None)
    if src == "Indeed":
        loc = ", ".join(x for x in [g(it, "location.city"), g(it, "location.countryName")] if x)
        return dict(title=g(it, "title"), company=g(it, "employer.name"), location=loc,
                    posted=g(it, "datePublished"), url=g(it, "url") or g(it, "jobUrl"), text=g(it, "description.text"), years=None)
    if src == "Glassdoor":
        age = g(it, "ageInDays", 0)
        try:
            posted = (datetime.date.today() - datetime.timedelta(days=int(age))).isoformat()
        except Exception:
            posted = ""
        return dict(title=g(it, "title"), company=g(it, "employer.name"), location=g(it, "location.name"),
                    posted=posted, url=g(it, "seoUrl") or g(it, "url"), text=clean_html(g(it, "description")), years=None)

def iso(v):
    """Dates arrive as ISO strings or epoch seconds/milliseconds. Return YYYY-MM-DD or ''."""
    v = str(v or "").strip()
    if v.isdigit():
        n = int(v)
        n = n / 1000 if n > 10**11 else n
        try:
            v = datetime.datetime.fromtimestamp(n, datetime.timezone.utc).date().isoformat()
        except Exception:
            return ""
    v = v[:10]
    return "" if v < "2020" else v

def region_of(country):
    return "India" if country == "India" else "US" if country == "United States" else "Rest of world"

def to_row(src, country, it):
    j = norm(src, it)
    title = re.sub(r"\s+", " ", str(j["title"])).strip()
    text = str(j["text"] or "")
    required, optional = split(title + "\n" + text)
    y = j["years"] if j["years"] is not None else years_min(text)
    return dict(title=title, company=re.sub(r"\s+", " ", str(j["company"])).strip(), location=str(j["location"]).strip(),
                country=country, region=region_of(country), source=src, posted=iso(j["posted"]), url=str(j["url"] or ""),
                years=y if y is not None else "", described=len(text) >= MIN_TEXT,
                required=find(required), mentioned=find(title + " " + text))

def clean(rows):
    """Dhaval's filters: one row per link, one row per title and company, data engineer titles only."""
    out, links, pairs, why = [], set(), set(), {"not a data engineer title": 0, "duplicate link": 0, "duplicate title and company": 0, "too old": 0}
    cutoff = (datetime.date.today() - datetime.timedelta(days=MAX_AGE_DAYS)).isoformat()
    for r in rows:
        if not ai_title(r["title"]):
            why["not a data engineer title"] += 1; continue
        if r["posted"] and r["posted"] < cutoff:
            why["too old"] += 1; continue
        if r["url"] and r["url"] in links:
            why["duplicate link"] += 1; continue
        key = (re.sub(r"\W+", "", r["title"].lower()), re.sub(r"\W+", "", r["company"].lower()))
        if key in pairs:
            why["duplicate title and company"] += 1; continue
        links.add(r["url"]); pairs.add(key); out.append(r)
    return out, why

def pick(rows):
    """The latest 1,000: each country's newest posts up to its share, then the newest of the rest."""
    rows = sorted(rows, key=lambda r: r["posted"], reverse=True)
    out, used = [], set()
    for c, n in QUOTA.items():
        mine = [r for r in rows if r["country"] == c][:n]
        out += mine; used.update(id(r) for r in mine)
    rest = [r for r in rows if id(r) not in used]
    out += rest[:max(0, KEEP - len(out))]
    return sorted(out, key=lambda r: r["posted"], reverse=True)

def fetch_all():
    tasks = []
    for src, country, actor, build, total in SOURCES:
        n = max(10, math.ceil(total / len(KEYWORDS)))
        for kw in KEYWORDS:
            tasks.append((src, country, actor, build(kw, n), kw))
    def run(t):
        src, country, actor, inp, kw = t
        try:
            return t, scrape(actor, inp)
        except Exception as e:
            print(f"{src} {country} '{kw}': failed ({e}), skipping")
            return t, []
    raw, rows = {}, []
    with ThreadPoolExecutor(max_workers=6) as ex:
        for (src, country, _, _, kw), items in ex.map(run, tasks):
            raw[f"{src} {country}"] = raw.get(f"{src} {country}", 0) + len(items)
            rows += [to_row(src, country, it) for it in items]
    return raw, rows

def load_seed():
    rows = []
    for f in sorted(glob.glob(os.environ.get("SEED_GLOB", "data/seed/*.json"))):
        try:
            rows += json.load(open(f, encoding="utf-8"))
        except Exception as e:
            print("seed", f, "skipped:", e)
    return rows

def main():
    scrape_now = "--no-scrape" not in sys.argv
    if scrape_now and not TOKEN:
        sys.exit("Set APIFY_TOKEN first.")
    raw, rows = fetch_all() if scrape_now else ({}, [])
    seed = load_seed()
    if seed:
        raw["Seed (Naukri export)"] = len(seed)
    rows, why = clean(seed + rows)  # seed first: Dhaval's own Naukri runs win ties
    rows = pick(rows)
    print("scraped", raw, "kept", len(rows), "left out", why)
    if len(rows) < MIN_JOBS:
        sys.exit(f"Only {len(rows)} jobs kept, keeping last week's pulse.")
    old = {}
    try:
        o = json.load(open(os.path.join(OUT, "job-pulse.json")))
        if o.get("method") == "required":  # only compare like with like
            old = {s[0]: s[1] for s in o["tech"] + o.get("core", [])}
    except Exception:
        pass
    def shares(sub, names, field="required", flag=False):
        sub = [r for r in sub if r.get("described", True)]
        m = len(sub) or 1
        out = sorted([[k, round(100 * sum(1 for r in sub if k in r[field]) / m)] for k in names], key=lambda x: -x[1])
        if flag:
            for s in out:
                if s[0] in old and s[1] - old[s[0]] >= 5:
                    s.append("rising")
        return out
    count = lambda key: dict(sorted({v: sum(1 for r in rows if r[key] == v) for v in {r[key] for r in rows}}.items(), key=lambda x: -x[1]))
    regions, countries = count("region"), count("country")
    dates = [r["posted"] for r in rows if r["posted"]]
    t = datetime.date.today()
    bands = {}
    for b in ["0-2 years", "3-5 years", "6+ years"]:
        sub = [r for r in rows if band(r["years"]) == b]
        if len(sub) >= 30:
            bands[b] = {"jobs": len(sub), "tech": shares(sub, TECH), "core": shares(sub, CORE)}
    pulse = dict(updated=f"{t.day} {t.strftime('%b %Y')}", date=t.isoformat(), method="required",
                 methodNote="A skill counts only when the job requires it. Nice-to-haves (preferred, good to have, bonus) are not counted.",
                 keywords=KEYWORDS, jobs=len(rows), described=sum(1 for r in rows if r["described"]), scraped=sum(raw.values()),
                 postedFrom=min(dates) if dates else "", postedTo=max(dates) if dates else "",
                 bySource=raw, leftOut=why, regions=regions, countries=countries,
                 source="LinkedIn, Naukri, Indeed and Glassdoor",
                 tech=shares(rows, TECH, flag=True), core=shares(rows, CORE, flag=True),
                 mentioned={"tech": shares(rows, TECH, "mentioned"), "core": shares(rows, CORE, "mentioned")},
                 byRegion={gname: {"jobs": regions.get(gname, 0), "tech": shares([r for r in rows if r["region"] == gname], TECH),
                                   "core": shares([r for r in rows if r["region"] == gname], CORE)} for gname in ["India", "US", "Rest of world"] if regions.get(gname)},
                 byExperience=bands)
    pulse["skills"] = pulse["tech"]  # older pages read "skills"
    os.makedirs(OUT, exist_ok=True)
    json.dump(pulse, open(os.path.join(OUT, "job-pulse.json"), "w", encoding="utf-8"), indent=2)
    with open(os.path.join(OUT, CSV_NAME), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["title", "company", "location", "country", "source", "posted", "years_min", "url", "required_skills", "also_mentioned"])
        for r in rows:
            w.writerow([r["title"], r["company"], r["location"], r["country"], r["source"], r["posted"], r["years"], r["url"],
                        "; ".join(r["required"]), "; ".join(k for k in r["mentioned"] if k not in r["required"])])
    print("wrote", OUT, "job-pulse.json and", CSV_NAME + ":", len(rows), "jobs", countries)
    for s in pulse["tech"][:10] + pulse["core"][:5]:
        print(" ", s)

if __name__ == "__main__":
    main()
