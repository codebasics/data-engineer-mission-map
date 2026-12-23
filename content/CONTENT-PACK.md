# AI-Enabled Data Engineer Mission Map: content pack

Version 2026.12.23.1233 · 23 Dec 2026 · generated from `content/mission-map.yaml`. Edit the YAML, not this file.

## Before you start

### Is data engineering for you? Pick your weekly study slot  (3 h, skill: none, id: `start`)

Check the role fits you before you invest months in it. Data engineers build the pipes that every dashboard and every AI feature drinks from. In the AI era the job is less typing SQL and more designing, checking and owning the data.

- [Is AI replacing data engineers? A senior data engineer shows his workflow](https://www.youtube.com/watch?v=4xUdRSf5Vs0) (video, 0:36:01)
  - 0:00:00 Intro · skip at level 1+
  - 0:00:53 Meet Harun: tools and daily work · always watch
  - 0:01:36 A data engineer digital twin · skip at level 2+
  - 0:08:16 From meeting transcript to spec and SQL · skip at level 2+
  - 0:12:54 Why AI still needs human context · always watch
  - 0:17:36 Breaking a pipeline on purpose · skip at level 2+
  - 0:25:10 Can business users replace data engineers? · always watch
  - 0:26:38 Why you must verify AI output · always watch
  - 0:33:08 Keeping your critical thinking sharp · always watch
- [Data engineering fit test (Codebasics)](https://codebasics.io/survey/find-your-match-de) (tool) · 5 minutes. Be honest with yourself
- [Codebasics Discord](https://discord.gg/r42Kbuk) (tool) · Ask questions and find a study partner
- [Datakata: a free game where you build data pipelines](https://resources.codebasics.io/Ahkp3O) (tool) · Optional. A fun way to feel the job before you start

Done when: Take the fit test, watch the senior data engineer video, fix your weekly study slot and join the Discord.

### LinkedIn profile checklist  (2 h, skill: comms, id: `linkedin`)

LinkedIn is the busy street where recruiters walk. Set up the shop on day 1; your credibility builds week by week as you post what you build.

Focus: Headline, Featured section

- [LinkedIn and ATS resume checklists (Codebasics)](https://codebasics.io/resources/data-engineering-resume-template) (tool) · Data engineering resume template and checklists
- [How to build a professional network as a student or new grad](https://careerservices.fas.harvard.edu/blog/2025/12/01/building-a-professional-network-in-a-digital-world-a-guide-for-college-students-and-new-grads/) (article)

Done when: Tick every item on the checklist today. Then comment meaningfully on 3 data engineering posts every week.

### Build your network from week 1  (2 h, skill: none, id: `network`)

Most jobs come through people, and you cannot build a network the week you need it. Start now, with peers on the same path, and you will refer each other later.

Focus: A study group that refers each other, 5 new connections every week

- [Codebasics Discord: find a study group partner](https://discord.gg/r42Kbuk) (tool) · Use the partner and group finder channel
- [Indian Data Club Discord](https://discord.com/invite/SQ3rU3ddFq) (tool) · A large community of data engineers
- [Developer communities: long-term and short-term networking strategy (freeCodeCamp)](https://www.freecodecamp.org/news/developer-community-guide/) (article)
- [How to build a tech network when you know no one (Cisco)](https://talentbridge.cisco.com/blog/candidates/how-build-tech-network-when-you-know-no-one) (article)

Done when: Join or start a study group of 5 on Discord this week, and send 5 personal connection notes. Repeat the 5 notes every week.

## Phase 1: Foundations (Python, SQL, Git, Linux)

### Python for data engineering  (10 h, skill: python, id: `python`)

Python is the glue of every pipeline: pull from an API, clean a file, load a table, test it. You do not need to be a software engineer, but your code must run every night without you.

Focus: Exceptions and logging, APIs with paging and retries, Pandas merge and groupby

- [Python crash course](https://www.youtube.com/watch?v=6GuyMZ-cSzE) (video, 2:02:53)
  - 0:00:00 Introduction · skip at level 1+
  - 0:04:14 Installation · skip at level 1+
  - 0:07:01 Data types, lists, for loop · skip at level 2+
  - 0:21:29 Dicts and tuples · skip at level 2+
  - 0:31:24 Functions · skip at level 2+
  - 0:39:02 Classes · skip at level 3+
  - 0:47:23 Call an LLM · skip at level 2+ in llm
  - 0:59:09 Error handling · skip at level 3+
  - 1:05:39 Chatbot with memory · skip at level 1+ in llm
  - 1:10:15 Structured output · skip at level 2+ in llm
  - 1:14:34 File handling · skip at level 2+
  - 1:19:42 API calls with requests · skip at level 3+
  - 1:26:26 FastAPI · skip at level 1+
  - 1:33:03 Database interactions · skip at level 3+ in sql
  - 1:39:36 Project · skip at level 2+
- [Codebasics Pandas playlist](https://www.youtube.com/playlist?list=PLeo1K3hjS3uuASpe-1LjfG5f14Bnozjwy) (video) · Read and write files, missing data, merge, group by
- [Practice exercises](https://bit.ly/3k1mof5) (tool)

Done when: Write a script that pulls 3 pages from a public API, cleans the result with Pandas, logs every step and writes Parquet. Push it to GitHub.

### SQL for data engineering  (12 h, skill: sql, id: `sql`)

SQL is the most required skill in data engineer job posts. Interviews start with a live SQL round, so go deep: joins, window functions, CTEs, and reading a query plan.

Focus: Window functions, CTEs, MERGE and upserts

- [SQL for data engineering: full course](https://www.youtube.com/watch?v=UjhFbq4uU2Y) (video, 14:45:12) · External, by Luke Barousse. Long, so use the chapters: most people skip half of it
  - 0:00:00 Course intro · skip at level 1+
  - 0:06:11 What is SQL · skip at level 1+
  - 0:12:15 Data and pipeline intro · skip at level 2+
  - 0:18:39 SQL and dataset setup · skip at level 1+
  - 0:32:39 Basic keywords · skip at level 1+
  - 0:52:06 Comparison and logical operators · skip at level 1+
  - 1:14:52 Wildcards and aliases · skip at level 1+
  - 1:26:10 Arithmetic operators · skip at level 1+
  - 1:38:10 Aggregate functions · skip at level 2+
  - 1:55:01 Terminal intro · skip at level 2+ in git
  - 2:28:32 Local DuckDB intro · skip at level 2+
  - 3:06:24 VS Code intro · skip at level 2+
  - 3:28:56 Data modeling part 1 · skip at level 2+ in modeling
  - 3:49:10 JOINs · skip at level 2+
  - 4:11:34 Order of execution · skip at level 3+
  - 4:30:51 Project 1 · skip at level 3+
  - 5:27:27 Git and GitHub part 1 · skip at level 2+ in git
  - 6:10:27 Data types · skip at level 2+
  - 6:27:17 DDL and DML · skip at level 3+
  - 7:30:28 Subqueries and CTEs · skip at level 3+
  - 8:06:07 DDL and DML part 3 · skip at level 3+
  - 8:44:55 Data modeling part 2 · skip at level 3+ in modeling
  - 9:08:07 CASE expressions · skip at level 3+
  - 9:28:54 Date functions · skip at level 3+
  - 9:51:19 Set operators · skip at level 3+
  - 10:08:04 Text and NULL functions · skip at level 3+
  - 10:26:16 Window functions · skip at level 3+
  - 11:00:04 Nested functions · skip at level 3+
  - 11:50:17 Git and GitHub part 2 · skip at level 3+ in git
  - 12:32:36 Project 2: build a data warehouse · skip at level 3+ in modeling
- [SQLBolt (interactive)](https://sqlbolt.com/) (tool)
- [DataLemur SQL interview questions](https://datalemur.com/questions) (tool) · Do 2 a day from week 2
- [SQL interview practice: 3 best websites](https://www.youtube.com/watch?v=T-rAYiNjvbk) (video, 0:02:42)

Done when: Solve 30 SQL problems on DataLemur or SQLBolt, at least 10 with window functions. Keep your solutions on GitHub.

### Data engineering fundamentals: how data moves  (4 h, skill: modeling, id: `defund`)

Before tools, the ideas: where data is created, where it is analysed, and how it gets from one to the other. Every tool you learn later is one answer to these questions.

Focus: ETL vs ELT, Why columnar formats are fast

- [Data engineering fundamentals](https://www.youtube.com/watch?v=V1HRrdi4nOs) (video, 1:07:44)
  - 0:00:00 Intro · skip at level 1+
  - 0:00:32 OLAP vs OLTP vs ETL vs data warehouse · skip at level 2+
  - 0:10:02 Data lake vs warehouse vs lakehouse · skip at level 2+
  - 0:16:53 ETL vs ELT · skip at level 2+
  - 0:22:51 Medallion architecture · skip at level 3+
  - 0:28:53 Row-based formats: CSV, JSON · skip at level 2+
  - 0:37:09 Column-based formats: Parquet · skip at level 3+
  - 0:40:51 Normalisation and denormalisation · skip at level 2+ in modeling
  - 0:46:46 Data modeling · skip at level 2+ in modeling
  - 0:49:54 Star and snowflake schema · skip at level 3+ in modeling
  - 0:58:43 Dimensional modeling · skip at level 3+ in modeling
  - 1:01:27 Slowly changing dimensions · skip at level 3+ in modeling
  - 1:07:15 Outro · skip at level 1+
- [Data warehouse vs data lake vs lakehouse](https://www.youtube.com/watch?v=yRerKDM1h74) (video, 0:16:18)

Done when: Draw (on paper or Excalidraw) how an order on a food delivery app becomes a row on a sales dashboard. Label every system it passes through.

### Git, GitHub and the Linux command line  (4 h, skill: git, id: `gitlinux`)

Pipelines run on Linux servers and live in Git. You need enough of both to deploy, debug a failed job from a terminal, and review a teammate's change.

Focus: Branches and pull requests, Pipes, grep and cron

- [Codebasics Git and GitHub playlist](https://bit.ly/3SECQQ7) (video)
- [The Missing Semester (MIT): the shell and command line](https://missing.csail.mit.edu/2020/course-shell/) (course)
- [Linux Journey (free, interactive)](https://linuxjourney.com/) (course)

Done when: Push your Python and SQL work to GitHub with a profile README. Then find the 5 most common errors in a log file using only the terminal.

### Coding with AI agents: Claude Code and Cursor  (3 h, skill: genai, id: `aicoding`)

Data engineers now describe pipelines to coding agents and review what they write. Use them well, and never ship SQL or code you cannot explain.

Focus: Plan before code, Review every diff

- [Claude Code crash course for beginners](https://www.youtube.com/watch?v=HpnISrNvo0U) (video, 0:28:27)
  - 0:00:00 Introduction · skip at level 1+
  - 0:00:52 Install Claude Code · skip at level 1+
  - 0:01:49 Build a finance app · always watch
  - 0:09:53 Migrate the app · always watch
  - 0:13:42 Modes in Claude Code · always watch
  - 0:15:18 Fixing bugs · always watch
  - 0:18:38 The claude.md file · always watch
  - 0:20:57 Structured logging · always watch
  - 0:22:35 Git commands via Claude · always watch
  - 0:25:21 Skills in Claude Code · always watch
- [Cursor crash course: AI coding on a large codebase](https://www.youtube.com/watch?v=5tvsM6l7TiU) (video, 0:45:04) · Watch one of the two, whichever tool you use
  - 0:00:00 Introduction · skip at level 1+
  - 0:00:52 Install Cursor · skip at level 1+
  - 0:01:36 Plan and agent mode · always watch
  - 0:02:50 Build a website · skip at level 2+
  - 0:14:26 Fix a bug in a large codebase · always watch
  - 0:22:36 Implement a feature · always watch
  - 0:24:38 Git commits for context · always watch
  - 0:28:14 Cursor commands · always watch
  - 0:31:05 Cursor rules · always watch
  - 0:34:17 Context7 MCP server · always watch
  - 0:36:25 Humans as orchestrators · always watch

Done when: Use a coding agent to add retries and logging to your API script, then explain every changed line out loud.

### CS fundamentals: OOP, databases, operating systems and networking  (5 h, skill: cs, id: `csfund`)

Engineers are now paid to debug, secure and scale AI-written code. That needs the basics: how databases store and index data, processes and memory, and how the network moves bytes. Product-company interviews still ask them.

Focus: Indexes and transactions, Processes vs threads, HTTP and DNS

- [Codebasics Python playlist: OOP videos](https://bit.ly/3X6CCC7) (video) · Classes, inheritance and the rest of OOP
- [Operating Systems: Three Easy Pieces (free book)](https://pages.cs.wisc.edu/~remzi/OSTEP/) (article)
- [Harvard CS50 (free)](https://cs50.harvard.edu/x/) (course)

Done when: Explain processes vs threads, a database index, and what happens when you call an API, in 3 lines each, out loud.

## Phase 2: Data modeling and your first pipeline

### Data modeling and warehousing  (6 h, skill: modeling, id: `modeling`)

A good model makes every downstream question easy; a bad one makes every dashboard wrong. Interviewers ask you to design one live, so learn to defend your choices.

Focus: Choosing the grain, SCD Type 2

- [Data modeling, star schema and slowly changing dimensions](https://www.youtube.com/watch?v=V1HRrdi4nOs) (video, 1:07:44)
  - 0:00:00 Intro · skip at level 1+
  - 0:00:32 OLAP vs OLTP vs ETL vs data warehouse · skip at level 2+
  - 0:10:02 Data lake vs warehouse vs lakehouse · skip at level 2+
  - 0:16:53 ETL vs ELT · skip at level 2+
  - 0:22:51 Medallion architecture · skip at level 3+
  - 0:28:53 Row-based formats: CSV, JSON · skip at level 2+
  - 0:37:09 Column-based formats: Parquet · skip at level 3+
  - 0:40:51 Normalisation and denormalisation · skip at level 2+ in modeling
  - 0:46:46 Data modeling · skip at level 2+ in modeling
  - 0:49:54 Star and snowflake schema · skip at level 3+ in modeling
  - 0:58:43 Dimensional modeling · skip at level 3+ in modeling
  - 1:01:27 Slowly changing dimensions · skip at level 3+ in modeling
  - 1:07:15 Outro · skip at level 1+
- [Star vs snowflake schema, fact vs dimension tables](https://www.youtube.com/watch?v=hQvCOBv_-LE) (video, 0:06:59)
- [SQL data warehouse from scratch: a full project](https://www.youtube.com/watch?v=9GVqKuTVANE) (video, 4:23:09) · External, by Data with Baraa. Build along: it is the best free warehouse project
  - 0:00:00 Intro · skip at level 1+
  - 0:02:50 What is a data warehouse · skip at level 2+
  - 0:09:41 What is ETL · skip at level 2+
  - 0:30:54 Analyzing requirements · skip at level 2+
  - 0:34:10 Design the data architecture · skip at level 2+
  - 0:56:56 Naming conventions · skip at level 2+
  - 1:13:14 Bronze layer · skip at level 3+
  - 1:50:31 Silver layer · skip at level 3+
  - 3:28:09 Gold layer: data modeling · skip at level 3+
  - 3:39:04 Dimensions and the fact table · skip at level 3+
  - 4:13:58 Data catalog and data flow · skip at level 2+

Done when: Design a star schema for your chosen industry: one fact table, 3 dimensions, one SCD Type 2. Draw it and write the CREATE TABLE statements.

### Your first ETL pipeline in Python  (6 h, skill: python, id: `pipelines`)

Real pipelines fail: an API times out, a file arrives late, the same row comes twice. Build one that survives all three and can be run again safely.

Focus: Incremental loads, Idempotency, Tests on your data, not only your code

- [Data engineering course for beginners (freeCodeCamp)](https://www.youtube.com/watch?v=PHsC_t0j1dU) (video, 3:03:43) · External. Watch up to dbt now; the rest comes in Phase 4
  - 0:00:00 Introduction · skip at level 1+
  - 0:00:36 Why data engineering · skip at level 1+
  - 0:03:14 Docker · skip at level 2+ in cloud
  - 0:30:38 SQL · skip at level 2+ in sql
  - 1:04:32 Build a data pipeline from scratch · always watch
  - 1:31:03 dbt · skip at level 3+ in pipelines
  - 2:04:11 Cron job · skip at level 3+
  - 2:07:54 Airflow · skip at level 3+ in pipelines
  - 2:41:14 Airbyte · skip at level 3+
  - 3:01:54 Outro · skip at level 1+
- [pytest: get started](https://docs.pytest.org/en/stable/getting-started.html) (docs)

Done when: Make your API script load into Postgres incrementally. Run it twice for the same day and prove the row count does not change.

### Docker for data pipelines  (3 h, skill: cloud, id: `docker`)

If it only runs on your laptop it does not run. Docker makes your pipeline start the same way on any machine, including the one in production.

Focus: Dockerfile, docker compose

- [Docker tutorial for beginners](https://www.youtube.com/watch?v=_YEUMen_khg) (video, 2:18:38)
  - 0:00:00 Introduction · skip at level 1+
  - 0:06:42 .venv vs container vs VM · skip at level 2+
  - 0:12:54 Install Docker · skip at level 1+
  - 0:14:42 Docker commands · skip at level 2+
  - 0:28:58 Docker architecture · skip at level 3+
  - 0:34:11 Your first container · skip at level 2+
  - 0:49:15 Docker layers · skip at level 3+
  - 0:57:01 Volumes · skip at level 3+
  - 1:04:10 Multi-stage builds · skip at level 3+
  - 1:18:28 Networking · skip at level 3+
  - 1:40:20 Docker Compose · always watch
  - 2:13:49 Dockerize an app · skip at level 3+
  - 2:18:00 The end · skip at level 1+

Done when: Run your pipeline and Postgres together with one docker compose command.

### Build: Mission 1: Batch Pipeline (28 h)

{co} runs on CSV exports and a creaky API. Every Monday an analyst spends 6 hours stitching {txn} together by hand, and the numbers never match finance. Build a batch pipeline that pulls the data, cleans it and loads a star schema that answers the business questions in seconds.

Build:
- Extract the daily files and the paged API, with retries and logging
- Validate and clean: types, duplicates, late-arriving rows; reject bad rows to a quarantine table
- Design a star schema: one fact table and 3 dimensions, with SCD Type 2 on customers
- Load incrementally and make reruns safe: the same day twice gives the same result
- Answer the 10 business questions in SQL and match the expected answers
- pytest tests and docker compose so anyone can run it with one command

## Phase 3: Spark, Databricks and the lakehouse

### Spark and Databricks  (10 h, skill: spark, id: `spark`)

When data stops fitting on one machine, Spark spreads the work. Databricks is where most companies run it, and the free edition gives you the real thing.

Focus: Shuffles, Partitions, Reading the Spark plan

- [What is Apache Spark?](https://www.youtube.com/watch?v=KAuIvccwbPY) (video, 0:07:22)
- [What is Databricks?](https://www.youtube.com/watch?v=P5-A60xmAbw) (video, 0:07:16)
- [Databricks tutorial: free edition, with an end-to-end data and AI project](https://www.youtube.com/watch?v=761SQ9Hxbic) (video, 3:35:31)
  - 0:00:00 Intro and project · skip at level 1+
  - 0:05:19 Sign up for the free edition · skip at level 1+
  - 0:06:03 Explore the Databricks UI · skip at level 2+
  - 0:11:12 DataFrame basics · skip at level 2+
  - 0:27:54 Distributed computing, Spark and Databricks · skip at level 2+
  - 0:34:51 SQL and joins in Spark · skip at level 2+
  - 0:49:48 Reading Spark plans with explain · skip at level 3+
  - 1:02:37 Spark architecture · skip at level 3+
  - 1:07:43 Transformations, actions, lazy evaluation · skip at level 3+
  - 1:16:03 Narrow vs wide transformations · skip at level 3+
  - 1:19:55 Partitions: repartition · skip at level 3+
  - 1:34:00 Partitions: coalesce · skip at level 3+
  - 1:39:37 Managed vs external tables · skip at level 3+
  - 1:43:26 Medallion architecture · skip at level 3+
  - 1:49:18 Unity Catalog · skip at level 3+
  - 1:59:21 ACID and time travel · skip at level 3+
  - 2:09:05 AWS account and Delta Lake · skip at level 2+
  - 2:11:39 Delta Lake and the Delta format · skip at level 3+
  - 2:25:09 Project: architecture and catalog · skip at level 3+
  - 2:36:20 Project: dimension processing · skip at level 3+
  - 3:00:45 Project: fact processing · skip at level 3+
  - 3:14:25 Insights with Genie · skip at level 3+ in llm
  - 3:18:02 BI dashboard · skip at level 3+
  - 3:28:15 Orchestration · skip at level 3+ in pipelines
  - 3:33:27 Stakeholder review and next steps · skip at level 2+
- [Databricks Free Edition](https://bit.ly/4nK0NTN) (tool) · Sign up free. No credit card

Done when: Load a large public dataset into Databricks Free Edition, run 5 transformations, and explain the Spark plan of the slowest one.

### Delta Lake, medallion and Unity Catalog  (6 h, skill: spark, id: `lakehouse`)

The lakehouse is how most new platforms are built: cheap storage, warehouse reliability. Learn the layers, the table format and the governance that holds it together.

Focus: MERGE and incremental loads, Schema evolution, Permissions in Unity Catalog

- [Build a production pipeline live: raw files to a medallion lakehouse](https://www.youtube.com/watch?v=s5gv46DcRSs) (video, 0:52:00)
- [End-to-end data engineering project on Databricks: FMCG domain](https://www.youtube.com/watch?v=U6ZUKWdfSLY) (video, 2:56:49)
  - 0:00:00 Intro · skip at level 1+
  - 0:00:57 Project and stakeholder discussion · skip at level 2+
  - 0:04:40 Tech architecture · skip at level 2+
  - 0:09:47 Data model · skip at level 2+ in modeling
  - 0:16:42 Setup, catalog and data import · skip at level 2+
  - 0:27:36 AWS account and S3 · skip at level 2+ in cloud
  - 0:34:34 Dimension processing · skip at level 3+
  - 1:40:23 Fact processing: historical load · skip at level 3+
  - 2:02:11 Fact processing: incremental load · skip at level 3+
  - 2:25:51 Orchestration · skip at level 3+ in pipelines
  - 2:38:07 Denormalized table and Genie · skip at level 3+ in llm
  - 2:43:24 Dashboarding · skip at level 3+
  - 2:54:46 Stakeholder review · skip at level 2+
- [End-to-end project with Lakeflow Spark Declarative Pipelines](https://www.youtube.com/watch?v=bIIC44n2Dss) (video, 1:35:02) · Optional second project. Watch after the FMCG one
  - 0:00:00 Intro and project · skip at level 1+
  - 0:05:32 Architecture and data · skip at level 2+
  - 0:09:10 Catalog, schemas and S3 · skip at level 2+
  - 0:16:41 Declarative vs imperative · skip at level 2+
  - 0:18:19 Bronze and silver layers · skip at level 3+
  - 0:35:53 Key concepts · skip at level 3+
  - 0:51:03 Trips table · skip at level 3+
  - 1:10:53 Gold layer · skip at level 3+
  - 1:19:46 Incremental load · skip at level 3+
  - 1:25:20 Access management · skip at level 3+
  - 1:32:42 Stakeholder overview · skip at level 2+

Done when: Build the FMCG project along with the video, then add one change of your own: a new source column handled with schema evolution.

### One cloud, well: storage, ingestion, security, cost  (6 h, skill: cloud, id: `cloud`)

Every data engineer job names a cloud. Azure leads in India, AWS in the US. Learn one well; the ideas carry over to the others.

Focus: Storage and access, Cost

- [Fundamentals of data engineering masterclass: cloud chapters](https://www.youtube.com/watch?v=hf2go3E2m8g) (video, 3:02:26) · External, by Darshil Parmar. Start at 1:52:01
  - 0:00:00 Introduction · skip at level 3+
  - 1:52:01 Data lake · skip at level 3+
  - 2:01:41 Big data landscape · skip at level 2+
  - 2:03:16 Cloud computing · always watch
  - 2:09:00 AWS data engineering services · always watch
  - 2:17:33 AWS case study · always watch
  - 2:25:57 GCP data engineering · always watch
  - 2:27:07 Azure data engineering · always watch
  - 2:32:32 Modern data architecture · always watch
  - 2:37:32 Skills for data engineering · skip at level 2+
- [Microsoft Learn: Azure Data Fundamentals (DP-900 path)](https://learn.microsoft.com/en-us/credentials/certifications/azure-data-fundamentals/) (course) · Free. Pick Azure if you target India
- [AWS Skill Builder: data analytics and engineering](https://skillbuilder.aws/) (course) · Free tier. Pick AWS if you target the US
- [Microsoft Learn: Get started with Microsoft Fabric](https://learn.microsoft.com/en-us/training/paths/get-started-fabric/) (course)

Done when: Land your Mission 1 files in cloud storage, give one identity read-only access, and set a budget alert at a small amount.

### Build: Mission 2: Lakehouse (30 h)

{co} has just bought a smaller rival. Two companies, two systems, two formats for the same {txn}. Leadership wants one view by the end of the quarter. Build a medallion lakehouse on Databricks that lands both companies' files from cloud storage, conforms them, and serves gold tables a dashboard and Genie can trust.

Build:
- Land raw files in bronze with a load date and source
- Clean, deduplicate and conform both companies in silver, with schema checks
- Build gold fact and dimension tables, and one wide table for BI
- Load the new month incrementally with MERGE, and handle the new column with schema evolution
- Set Unity Catalog permissions: analysts read gold only
- Find your slowest query in the Spark plan and make it faster with partitioning or clustering

## Phase 4: Orchestrate, test and stream (Airflow, dbt, Kafka)

### dbt: transform with SQL like an engineer  (6 h, skill: pipelines, id: `dbt`)

dbt brings software engineering to SQL: version control, tests, documentation and lineage. It is how most analytics and data engineering teams build their models.

Focus: Incremental models, Tests, Snapshots

- [dbt for data analytics and engineering: full course with 2 projects](https://www.youtube.com/watch?v=1Bf049kXV2g) (video, 8:28:36) · External, by Luke Barousse. Use the chapters
  - 0:00:00 Course intro · skip at level 1+
  - 0:06:11 What is dbt · skip at level 1+
  - 0:13:21 Data and project intro · skip at level 2+
  - 0:22:12 Tool setup · skip at level 1+
  - 0:40:41 dbt setup · skip at level 1+
  - 1:21:42 Models · skip at level 2+
  - 1:38:31 Dependencies and Jinja · skip at level 2+
  - 1:59:45 Properties · skip at level 2+
  - 2:13:53 Docs and the DAG · skip at level 2+
  - 2:34:06 Materializations · skip at level 2+
  - 2:46:21 Tests part 1 · skip at level 2+
  - 2:59:44 Ship and automate · skip at level 3+
  - 3:16:33 Showcase · skip at level 2+
  - 3:30:38 To the cloud · skip at level 3+
  - 3:46:18 Local setup · skip at level 2+
  - 4:05:59 Data modeling · skip at level 3+ in modeling
  - 4:34:26 Jinja part 2 · skip at level 3+
  - 5:02:36 Macros part 1 · skip at level 2+
  - 5:25:38 Macros part 2 · skip at level 2+
  - 5:43:14 The star schema · skip at level 3+ in modeling
  - 6:05:54 Analyses · skip at level 2+
  - 6:18:32 Tests part 2 · skip at level 3+
  - 6:44:48 Tests part 3 · skip at level 3+
  - 7:01:02 Snapshots · skip at level 3+
  - 7:37:06 Incremental models · skip at level 3+
  - 8:02:28 Production orchestration · skip at level 3+
  - 8:16:06 Capstone · skip at level 2+
- [dbt Fundamentals (free course by dbt Labs)](https://learn.getdbt.com/courses/dbt-fundamentals) (course)

Done when: Rebuild your Mission 1 warehouse as dbt models with at least 10 tests and the docs site.

### Airflow and orchestration  (5 h, skill: pipelines, id: `airflow`)

A pipeline is only useful if it runs on time, in the right order, and tells you when it does not. Orchestrators do that; Airflow is the most asked for.

Focus: Backfill, Retries and alerts

- [What is Apache Airflow?](https://www.youtube.com/watch?v=P6gsMOoXFLU) (video, 0:08:41)
- [Airflow tutorial for beginners: full course](https://www.youtube.com/watch?v=K9AnJ9_ZAXE) (video, 2:01:13) · External, by coder2j
  - 0:00:00 Airflow introduction · skip at level 1+
  - 0:03:06 Run Airflow in Python env · skip at level 2+
  - 0:10:44 Run Airflow in Docker · skip at level 1+
  - 0:17:55 Basics and core concepts · skip at level 2+
  - 0:21:55 Task lifecycle · skip at level 2+
  - 0:26:19 Architecture · skip at level 3+
  - 0:28:14 DAG with Bash operator · skip at level 2+
  - 0:40:09 DAG with Python operator · skip at level 2+
  - 0:45:04 XComs · skip at level 3+
  - 0:52:53 TaskFlow API · skip at level 3+
  - 0:57:56 Catch-up and backfill · skip at level 3+
  - 1:02:09 Scheduling with cron · skip at level 3+
  - 1:07:25 Postgres connection and operator · skip at level 3+
  - 1:19:30 Install Python packages · skip at level 3+
  - 1:29:34 S3 sensor · skip at level 3+
  - 1:42:37 Hooks: S3 and Postgres · skip at level 3+
  - 2:00:43 Bonus · skip at level 1+

Done when: Schedule your Mission 1 pipeline in Airflow with retries and a failure alert. Backfill 7 days and prove nothing was counted twice.

### Data quality, CI/CD and reliability  (4 h, skill: pipelines, id: `quality`)

Bad data that looks fine is worse than a failed job. Companies hire data engineers they can trust: checks before data reaches people, and alerts that say what to fix.

Focus: Freshness and volume checks, CI on every pull request

- [dbt data tests](https://docs.getdbt.com/docs/build/data-tests) (docs)
- [Great Expectations docs](https://docs.greatexpectations.io/docs/home/) (docs)
- [Databricks: manage data quality with pipeline expectations](https://docs.databricks.com/aws/en/ldp/expectations) (docs)
- [GitHub Actions docs](https://docs.github.com/actions) (docs)

Done when: Add freshness, volume and uniqueness checks to your pipeline, and a GitHub Actions workflow that runs dbt tests on every pull request.

### Kafka and streaming  (6 h, skill: streaming, id: `streaming`)

Fraud checks, delivery tracking and live dashboards cannot wait for a nightly batch. Learn when streaming is worth it, and the basics of building one.

Focus: Partitions and consumer groups, Watermarks and late data

- [Kafka deep dive for system design](https://www.youtube.com/watch?v=DU8o-OTeoCc) (video, 0:43:31) · External, by Hello Interview
  - 0:00:00 Intro · skip at level 1+
  - 0:01:53 Motivating example · skip at level 2+
  - 0:08:09 Overview · skip at level 2+
  - 0:18:41 When to use Kafka · skip at level 3+
  - 0:23:43 Deep dives · skip at level 3+
  - 0:41:54 Conclusion · skip at level 2+
- [Apache Kafka 101 (free course by Confluent)](https://developer.confluent.io/courses/apache-kafka/events/) (course)
- [Spark Structured Streaming programming guide](https://spark.apache.org/docs/latest/streaming/index.html) (docs)

Done when: Send events to a Kafka topic (or Event Hubs) and update one table every minute with Spark Structured Streaming. Handle one late event.

### Build: Mission 3: Production Pipeline (28 h)

Your {co} pipeline works on your laptop. Now it has to run every night without you. Last month a broken file silently zeroed the revenue dashboard and nobody noticed for 3 days. Make it production grade: scheduled, tested, version controlled, and loud when something is wrong.

Build:
- dbt models for staging, intermediate and marts, with docs and lineage
- Tests and contract checks: nulls, uniqueness, accepted values, freshness and row counts
- An Airflow DAG that runs ingest, dbt build and checks, with retries and backfill
- Alert on failure with a clear message: what broke, where, and how to fix it
- GitHub Actions: lint and run dbt tests on every pull request
- A runbook in the README: how to rerun a day and backfill a month

## Phase 5: The AI layer (AI in pipelines, semantic layer, vector search)

### AI inside your pipelines  (6 h, skill: llm, id: `aipipe`)

Most company data is text: tickets, reviews, emails, PDFs. LLMs can turn it into tables, but only a data engineer can make that reliable, cheap and checked.

Focus: Structured output, Checking AI output

- [AI basics in one video](https://www.youtube.com/watch?v=VGFpV3Qj4as) (video, 1:00:44)
  - 0:00:00 Introduction · skip at level 1+
  - 0:00:16 AI family tree · skip at level 2+
  - 0:03:02 Machine learning · skip at level 2+
  - 0:15:55 Deep learning · skip at level 2+
  - 0:34:18 Generative AI · skip at level 3+
  - 0:36:50 Traditional AI vs Gen AI · skip at level 2+
  - 0:39:21 Large language models · skip at level 3+
  - 0:44:06 AI agents and agentic AI · skip at level 3+
  - 0:56:02 Agent vs agentic AI vs Gen AI · skip at level 3+
- [Databricks AI Functions](https://docs.databricks.com/aws/en/large-language-models/ai-functions) (docs)
- [AI-written reasons inside a pipeline (Lakebase project)](https://www.youtube.com/watch?v=2BkUARkg85Q) (video, 1:52:48)
  - 1:21:30 AI-written fraud reasons in plain English · always watch
  - 1:24:38 Recap: Lakehouse to model · skip at level 2+

Done when: Classify 200 rows of free text with an AI function or an LLM API, compare with 50 labels you wrote yourself, and report the accuracy and cost.

### Semantic layer, governance and AI agents  (5 h, skill: llm, id: `semantic`)

Business users now ask data questions in plain English through Genie or Copilot. The answers are only right if the data engineer defined the metrics, the names and the permissions first.

Focus: One definition per metric, Agents with read-only access

- [Genie on governed tables (Lakebase project)](https://www.youtube.com/watch?v=2BkUARkg85Q) (video, 1:52:48)
  - 1:46:50 Genie: ask questions in plain English · always watch
  - 1:49:54 Full project recap · skip at level 2+
- [Databricks Genie: set up a space](https://docs.databricks.com/aws/en/genie/) (docs)
- [Unity Catalog metric views](https://docs.databricks.com/aws/en/metric-views/) (docs)
- [How to manage AI agents in production (a Databricks engineer explains)](https://www.youtube.com/watch?v=vpuOkeuCjhU) (video, 0:40:00)
  - 0:00:00 An AI agent deleted a production database · always watch
  - 0:03:42 How the game works · skip at level 2+
  - 0:04:20 Level 1: what agents may touch · always watch
  - 0:17:25 Level 2: disasters · always watch
  - 0:22:15 Terms every data engineer must know · always watch
  - 0:25:40 Careers in the AI era · skip at level 2+
  - 0:28:00 Q and A · skip at level 2+
  - 0:37:17 Next and wrap-up · skip at level 1+

Done when: Write descriptions for every gold table and column, define 3 metrics once, and build a Genie space you score on 10 questions.

### Embeddings, vector search and RAG pipelines  (5 h, skill: llm, id: `vector`)

AI assistants answer from company documents through RAG. Someone has to parse, chunk, embed and keep that index fresh and secure. That someone is increasingly the data engineer.

Focus: Index sync, Access control

- [RAG explained (Codebasics)](https://www.youtube.com/watch?v=dDkynerzV-Q) (video)
- [Databricks Vector Search](https://docs.databricks.com/aws/en/vector-search/vector-search) (docs)
- [pgvector: vector search inside Postgres](https://github.com/pgvector/pgvector) (docs) · If you are not on Databricks

Done when: Parse and chunk 10 PDFs, build a vector index, change one PDF, and prove the index updated.

### Build: Mission 4: AI-Ready Data (30 h)

{co} sits on thousands of {ticket} and PDFs nobody can query. Leadership wants two things: dashboards on what customers complain about, and an internal assistant that answers from the {docs}. Both fail if the data under them is wrong. Build the data layer for both, and prove it is right.

Build:
- Turn free-text tickets into a table with AI functions or an LLM API: category, product, sentiment, urgency
- Check the AI against 200 human labels; send low-confidence rows to a review table
- Define governed metrics and table descriptions, then a Genie space scored on the 30 questions
- Parse and chunk the PDFs, embed them, and build a vector index that updates when a document changes
- Access control: who can query which tables and documents
- Track cost per 1,000 rows and decide where a rule beats the AI

## Advanced data engineering (optional)

Optional for freshers, recommended for experienced engineers. A second platform and performance tuning: strong material for senior roles and system design interviews.

### A second platform: Snowflake or Microsoft Fabric  (4 h, skill: cloud, id: `platform2`)

Many companies run Snowflake or Fabric instead of (or next to) Databricks. Knowing two platforms shows you learn tools, not just one tool.

Focus: Cost model, Loading data

- [What is Snowflake? Learn Snowflake in 30 minutes](https://www.youtube.com/watch?v=h78-o40MnRM) (video, 0:31:16)
- [Microsoft Learn: Fabric Data Engineer (DP-700 path)](https://learn.microsoft.com/en-us/credentials/certifications/fabric-data-engineer-associate/) (course)

Done when: Load your Mission 1 data into Snowflake or Fabric and rebuild one gold table there.

### Performance and cost tuning  (4 h, skill: spark, id: `perf`)

Senior interviews ask why a job is slow and why the bill is high. Learn to read the evidence and fix the cause, not the symptom.

Focus: Skew, File sizes

- [Databricks: comprehensive guide to optimize workloads](https://www.databricks.com/discover/pages/optimize-data-workloads-guide) (docs)
- [Designing Data-Intensive Applications (book)](https://dataintensive.net/) (article) · The book senior data engineers recommend most

Done when: Make your slowest Mission 2 query at least 2 times faster and write down what changed and why.

## Phase 6: Interviews and the job hunt

### Resume and a LinkedIn post for every project  (3 h, skill: none, id: `resume`)

By now you have four shipped projects: a batch pipeline, a lakehouse, a production pipeline and an AI-ready data layer. This phase turns them into offers.

Focus: One number in every bullet

- [Resume tips and templates](https://www.youtube.com/watch?v=buQSI8NLOMw) (video, 0:24:02)
- [Data engineering resume template (Codebasics)](https://codebasics.io/resources/data-engineering-resume-template) (tool)

Done when: A one-page resume with one quantified bullet per project, and a LinkedIn post for every project you shipped.

### SQL, Python and data system design interviews  (8 h, skill: none, id: `interview`)

Data engineer interviews have a pattern: a live SQL round, a Python round, a data modeling or system design round, and the story of your projects.

Focus: Live SQL, Data system design

- [DataLemur SQL interview questions](https://datalemur.com/questions) (tool)
- [StrataScratch: data engineer interview questions](https://www.stratascratch.com/) (tool)
- [Kafka and streaming in system design interviews](https://www.youtube.com/watch?v=DU8o-OTeoCc) (video, 0:43:31)
  - 0:18:41 When to use Kafka · always watch
  - 0:23:43 Deep dives · always watch
- [Interview practice skill (free, for Claude)](https://github.com/codebasics/data-engineer-mission-map/tree/main/skills/interview-practice) (tool)

Done when: Solve 20 interview SQL problems out loud. Answer 3 questions per project and record yourself once. Run 2 mock system design interviews with an AI assistant or a study partner.

### Cold emails, cold messages, cold calls and referrals  (4 h, skill: none, id: `outreach`)

Do not wait for replies to job ads. Reach the people who hire, with proof: short, personal, one project link, one polite follow-up. Then ask your network pool for referrals.

Focus: One project link in every email, Follow up once, politely

- [This week's data engineer jobs (from the job pulse)](https://github.com/codebasics/data-engineer-mission-map/blob/main/data/data-engineer-jobs.csv) (tool)
- [How to write a cold email (Codebasics)](https://youtu.be/tD_sQSzq6uY) (video)
- [The referral method (Codebasics)](https://bit.ly/3tezRFi) (video)
- [Cold email templates for job seekers (Hunter)](https://hunter.io/templates/networking/job) (tool)
- [How to ace a cold email, according to hiring experts (CNBC)](https://www.cnbc.com/2023/07/03/how-to-ace-a-cold-email-according-to-hiring-experts.html) (article)
- [Data engineer jobs on LinkedIn](https://www.linkedin.com/jobs/search/?keywords=Data%20Engineer) (tool)
- [Data engineer jobs on Naukri](https://www.naukri.com/data-engineer-jobs) (tool)
- [Codebasics Discord (ask for referrals)](https://discord.gg/r42Kbuk) (tool)

Done when: This week: 10 cold emails or messages, 3 cold calls, 3 referral requests from your network pool and 10 matched applications. Track every one.

### Mentoring and leadership (core skill)  (3 h, skill: none, id: `mentoring`)

Job posts ask for mentoring and ownership even at junior levels, and helping others is how you get noticed. You learn twice by teaching once.

Focus: Teach what you learn, Run one study session

- [Mentoring software engineers (The Pragmatic Engineer)](https://blog.pragmaticengineer.com/mentoring/) (article)
- [StaffEng: guides to technical leadership](https://staffeng.com/guides/) (article)
- [Toastmasters: find a club](https://www.toastmasters.org/find-a-club) (tool)
- [Codebasics Discord: help others](https://discord.gg/r42Kbuk) (tool)

Done when: Answer 10 questions on Discord, run one study session for your group, and write one post teaching what you built.

## Career guidance Shorts

- [2027 Layoffs: Think Before You Take any Debt](https://www.youtube.com/shorts/mcS0smQHxww)
- [Skills alone won't get you HIRED!](https://www.youtube.com/shorts/SJeFX5ypW2g)
- [How can freshers break into Swiggy?](https://www.youtube.com/shorts/OVuOPNQk4MQ)
- [Do hiring managers care about your degree?](https://www.youtube.com/shorts/QH30081LoOY)
- [Do Soft Skills Matter in the AI Era?](https://www.youtube.com/shorts/-5dbsFxY6vg)
- [Service Company vs Product Company](https://www.youtube.com/shorts/b2xvgDIccSc)
- [The one thing that decides your coding interview](https://www.youtube.com/shorts/gaATwH58LCE)
- [Some freshers are moving faster than senior engineers right now](https://www.youtube.com/shorts/DmvXzQ2w7p8)
- [LeetCode Is Dead For AI Hiring. Here's What Replaced It.](https://www.youtube.com/shorts/FHj9smIRM58)
- [What Top AI Companies Really Look For When Hiring](https://www.youtube.com/shorts/g1qaqnA8PSI)

## Optional specializations

- **Snowflake**: Your target companies run Snowflake as their warehouse. [What is Snowflake? Learn it in 30 minutes](https://www.youtube.com/watch?v=h78-o40MnRM), [Snowflake free trial and quickstarts](https://quickstarts.snowflake.com/)
- **Microsoft Fabric**: Microsoft shops, especially in India and Europe. [Fabric Data Engineer (DP-700) learning path](https://learn.microsoft.com/en-us/credentials/certifications/fabric-data-engineer-associate/)
- **Real-time at scale (Flink)**: Fraud, ads, logistics: roles where seconds matter. [Apache Flink: first steps](https://nightlies.apache.org/flink/flink-docs-stable/docs/try-flink/local_installation/)
- **Open table formats (Iceberg)**: Platform teams and multi-engine lakehouses. [Apache Iceberg: getting started](https://iceberg.apache.org/docs/latest/)
- **Certifications**: Service companies and client-facing roles often filter by them. [Databricks Certified Data Engineer Associate](https://www.databricks.com/learn/certification/data-engineer-associate), [dbt Fundamentals (free)](https://learn.getdbt.com/courses/dbt-fundamentals)
- **Books**: When you want the ideas behind every tool. [Fundamentals of Data Engineering (Reis and Housley)](https://www.oreilly.com/library/view/fundamentals-of-data/9781098108298/), [Designing Data-Intensive Applications (Kleppmann)](https://dataintensive.net/)

## What 1,000 job posts map to (skill_map)

- SQL → sql
- Python → python
- Spark and PySpark → spark
- Databricks → lakehouse
- Cloud (AWS, Azure, GCP) → cloud
- Azure data stack (ADF, Synapse, Fabric) → cloud
- AWS data stack (Glue, Redshift, EMR) → cloud
- GCP data stack (BigQuery, Dataflow) → cloud
- Snowflake → platform2
- Data modeling and warehousing → modeling
- ETL/ELT pipelines → pipelines
- Lakehouse (Delta, Iceberg) → lakehouse
- Airflow and orchestration → airflow
- dbt → dbt
- Kafka and streaming → streaming
- Data quality and observability → quality
- Governance, security, privacy → semantic
- Git and CI/CD → quality
- Docker and Kubernetes → docker
- Linux and shell → gitlinux
- Scala or Java → Optional specialization
- NoSQL (MongoDB, Cassandra) → Optional specialization
- Hadoop and Hive → Optional specialization
- BI tools (Power BI, Tableau) → Optional specialization
- AI, LLMs and GenAI → aipipe
- Vector search and RAG → vector
- Communication → linkedin
- Stakeholder management → interview
- Problem solving → interview
- Collaboration → gitlinux
- Ownership → M3
- Product thinking → M4
- Documentation and presenting → resume
- Mentoring and leadership → mentoring
- Learning agility → start
- Networking → network
