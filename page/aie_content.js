/* =====================================================================
   AI-ENABLED DATA ENGINEER MISSION MAP  ·  CONTENT
   Edit content here. The app below reads only from this block.
   ===================================================================== */
const CONFIG = {
  version:'2026.12.14',
  // Mission kits: one repo per mission under github.com/codebasics (see mission.repo).
  repoBase:'https://github.com/codebasics/data-engineer-mission-map/tree/main/missions/',
  discord:'https://discord.gg/r42Kbuk',
  bootcamp:'https://codebasics.io/live-bootcamp/ai-data-engineering-bootcamp',
  hashtag:'#CodebasicsMissionMap',
  // Live content: the page checks this file when online and updates playlists and links.
  skillsUrl:'https://github.com/codebasics/data-engineer-mission-map/tree/main/skills',
  pulseUrl:'https://raw.githubusercontent.com/codebasics/data-engineer-mission-map/main/data/job-pulse.json',
  jobsUrl:'https://github.com/codebasics/data-engineer-mission-map/blob/main/data/data-engineer-jobs.csv',
  contentUrl:'https://raw.githubusercontent.com/codebasics/data-engineer-mission-map/main/content/mission-map.json'
};

const DOMAINS = {
  retail: {label:'Retail & E-commerce', co:'AtliQ Mart', docs:'return, refund and delivery policies', ticket:'order complaints', txn:'orders', logs:'checkout and payment logs'},
  finance:{label:'Banking & Finance', co:'AtliQ Bank', docs:'loan, KYC and card policy documents', ticket:'customer service requests', txn:'card transactions', logs:'transaction and fraud-check logs'},
  health: {label:'Healthcare', co:'AtliQ Health', docs:'clinical SOPs and insurance policies', ticket:'patient and claim queries', txn:'claims', logs:'hospital system logs'},
  food:   {label:'Food Delivery', co:'AtliQ Eats', docs:'restaurant onboarding and refund policies', ticket:'delivery escalations', txn:'food orders', logs:'order and rider app logs'},
  mfg:    {label:'Manufacturing', co:'AtliQ Hardware', docs:'equipment manuals and maintenance SOPs', ticket:'maintenance work orders', txn:'work orders', logs:'machine and sensor logs'},
  hr:     {label:'HR & People', co:'AtliQ Technologies', docs:'HR policies and employee handbooks', ticket:'employee helpdesk tickets', txn:'leave and payroll records', logs:'HRMS access logs'}
};

const SKILLS = {
  python:{name:'Python', rx:/\b(python|pandas|numpy|jupyter|pyspark)\b/gi},
  sql:{name:'SQL & databases', rx:/\b(sql|mysql|postgres(?:ql)?|t-sql|pl\/sql|oracle|sql server|bigquery|snowflake|redshift)\b/gi},
  modeling:{name:'Data modelling & warehousing', rx:/\b(data model(?:l?ing)?|star schema|dimensional|data warehous\w*|kimball|scd|fact tables?)\b/gi},
  git:{name:'Git & Linux', rx:/\b(git|github|gitlab|version control|linux|unix|bash|shell)\b/gi},
  spark:{name:'Spark & Databricks', rx:/\b(spark|pyspark|databricks|delta lake|lakehouse|hadoop|hive)\b/gi},
  cloud:{name:'Cloud & Docker', rx:/\b(aws|azure|gcp|google cloud|docker|kubernetes|data factory|glue|fabric|s3|adls)\b/gi},
  pipelines:{name:'Airflow, dbt & data quality', rx:/\b(airflow|dbt|orchestrat\w+|etl|elt|data pipelines?|data quality|great expectations|ci\/cd)\b/gi},
  streaming:{name:'Kafka & streaming', rx:/\b(kafka|streaming|flink|kinesis|event hubs?|real[- ]time)\b/gi},
  dsa:{name:'DSA', rx:/\b(data structures|algorithms|dsa|leetcode|java|c\+\+|javascript|typescript|golang|software engineer(?:ing)?|developer|sde)\b/gi},
  cs:{name:'CS fundamentals (OOP, DBMS, OS)', rx:/\b(operating systems?|dbms|computer networks?|oops|object[- ]oriented|computer science|b\.?tech|b\.?e\.? in computer)\b/gi},
  genai:{name:'AI coding tools', rx:/\b(chatgpt|claude|gemini|copilot|cursor|notebooklm|perplexity)\b/gi},
  llm:{name:'LLMs & AI in pipelines', rx:/\b(llms?|large language models?|generative ai|genai|gen ai|prompt engineering|rag|embeddings?|vector (?:db|database|search)|ai agents?|mcp|genie)\b/gi},
  comms:{name:'Communication & LinkedIn', rx:/\b(stakeholders?|presentations?|storytelling|client[- ]facing|blog(?:ger|s)?|speaker|content creator|top voice|mentor(?:ing)?)\b/gi}
};

/* Phase names, filled from content/mission-map.yaml when the page loads. */
const CAMPS = {};
/* Job market pulse: share of recent data engineer job posts that mention each skill.
   Filled from GitHub (content/mission-map.json > market), refreshed weekly by the team. Hidden until data exists.
   Shape: {updated:'13 Dec 2026', jobs:1000, source:'LinkedIn, India + US', skills:[['Python',82],['RAG',61,'rising'], ...]} */
let MARKET = null;
// Learning blocks and missions now come from content/mission-map.yaml (built into the page at build time).
const FUND = [];
const MISSIONS = [];
