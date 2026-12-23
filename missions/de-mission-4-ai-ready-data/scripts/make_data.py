"""Generate Mission 4 data: free-text tickets, policy PDFs, human labels and Genie questions.

Usage:  python scripts/make_data.py --domain retail      -> data/retail/   (needs: pip install reportlab)

data/<domain>/
    tickets/tickets.jsonl     5,000 tickets: id, created_at, customer_id, channel, text (free text, mixed Hinglish)
    labels_sample.csv         200 tickets labelled by a human: category, item, sentiment, urgency
    docs/*.pdf                40 policy documents; docs_changed/ has a new version of 3 of them
    questions.csv             30 business questions for Genie, with the expected answers
"""
import argparse, csv, json, random, datetime as dt, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from domains import DOMAINS, FIRST

OPEN = ["Hi team,", "Hello,", "Dear support,", "Hi,", "", "Urgent!!", "Namaste,", "hey"]
SENT = {"negative": ["This is really frustrating.", "Very disappointed.", "Worst experience so far.", "I am losing patience.", "kitna wait karna padega?"],
        "neutral": ["Please check.", "Let me know the status.", "Kindly update.", "Need some help here."],
        "positive": ["Thanks for the quick help last time.", "Usually your service is great.", "Appreciate your support."]}
URG = {"high": ["Need this fixed today.", "ASAP please.", "This is blocking me completely.", "Escalate this now."],
       "medium": ["Please resolve this week.", "Waiting for your reply."], "low": ["No rush.", "Whenever you can.", ""]}

def make(domain):
    r = random.Random(f"m4-{domain}"); D = DOMAINS[domain]; out = pathlib.Path("data") / domain
    for s in ("tickets", "docs", "docs_changed"): (out / s).mkdir(parents=True, exist_ok=True)
    topics, items = D["topics"], [i[0] for i in D["items"]]
    tickets = []
    for n in range(1, 5001):
        cat = r.choice(topics); item = r.choice(items)
        sent = r.choices(list(SENT), [55, 35, 10])[0]; urg = r.choices(list(URG), [25, 45, 30])[0]
        if sent == "negative" and r.random() < .4: urg = "high"
        day = dt.date(2026, 9, 1) + dt.timedelta(days=r.randint(0, 90))
        text = " ".join(x for x in [r.choice(OPEN), f"My issue: {cat} for {item}." if r.random() < .5 else f"{item} - {cat}, ref #{r.randint(10000, 99999)}.",
                                    r.choice(SENT[sent]), r.choice(URG[urg]), f"- {r.choice(FIRST)}"] if x)
        tickets.append(dict(ticket_id=f"TK{n:05d}", created_at=f"{day} {r.randint(0,23):02d}:{r.randint(0,59):02d}:00", customer_id=f"C{r.randint(1, 2000):04d}",
                            channel=r.choice(["email", "chat", "app", "phone transcript"]), text=text, _label=dict(category=cat, item=item, sentiment=sent, urgency=urg)))
    with open(out / "tickets" / "tickets.jsonl", "w") as f:
        for t in tickets: f.write(json.dumps({k: v for k, v in t.items() if k != "_label"}) + "\n")
    with open(out / "labels_sample.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["ticket_id", "category", "item", "sentiment", "urgency"])
        for t in r.sample(tickets, 200): w.writerow([t["ticket_id"]] + list(t["_label"].values()))
    # Genie questions with answers from the true labels
    L = [t["_label"] | {"month": t["created_at"][:7], "channel": t["channel"]} for t in tickets]
    cnt = lambda f: sum(1 for x in L if f(x))
    Q = []
    for c in topics: Q.append((f"How many tickets were about '{c}'?", cnt(lambda x: x["category"] == c)))
    for c in topics[:4]: Q.append((f"How many '{c}' tickets were high urgency?", cnt(lambda x: x["category"] == c and x["urgency"] == "high")))
    for m in ["2026-09", "2026-10", "2026-11"]: Q.append((f"How many tickets came in {dt.date.fromisoformat(m + '-01'):%B %Y}?", cnt(lambda x: x["month"] == m)))
    for ch in ["email", "chat", "app", "phone transcript"]: Q.append((f"What share of {ch} tickets were negative, in %?", round(100 * cnt(lambda x: x["channel"] == ch and x["sentiment"] == "negative") / cnt(lambda x: x["channel"] == ch), 1)))
    by_item = sorted({i: cnt(lambda x, i=i: x["item"] == i) for i in items}.items(), key=lambda x: -x[1])
    Q.append((f"Which {D['item']} has the most tickets?", by_item[0][0]))
    Q.append((f"Which {D['item']} has the fewest tickets?", by_item[-1][0]))
    by_cat = sorted({c: cnt(lambda x, c=c: x["category"] == c and x["urgency"] == "high") for c in topics}.items(), key=lambda x: -x[1])
    Q.append(("Which category has the most high-urgency tickets?", by_cat[0][0]))
    Q.append(("How many tickets were negative and high urgency?", cnt(lambda x: x["sentiment"] == "negative" and x["urgency"] == "high")))
    Q.append(("How many tickets in total?", len(L)))
    while len(Q) < 30: Q.append((f"How many positive tickets were about '{topics[len(Q) % len(topics)]}'?", cnt(lambda x, c=topics[len(Q) % len(topics)]: x["category"] == c and x["sentiment"] == "positive")))
    with open(out / "questions.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["id", "question", "expected_answer"])
        for i, (q, a) in enumerate(Q[:30], 1): w.writerow([f"G{i:02d}", q, a])
    # policy PDFs
    from reportlab.lib.pagesizes import A4
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet
    ss = getSampleStyleSheet()
    def pdf(path, title, version, days, fee):
        body = [Paragraph(f"{D['co']}: {title}", ss["Title"]), Paragraph(f"Version {version}. Applies to all {D['txn']}.", ss["Italic"]), Spacer(1, 12)]
        for sec, txt in [("Purpose", f"This policy explains how {D['co']} handles {title.lower()} for customers and staff."),
                         ("Timelines", f"Requests must be raised within {days} days. The team responds within {max(1, days // 7)} working days."),
                         ("Charges", f"A processing fee of Rs {fee} applies in some cases. Premium customers do not pay this fee."),
                         ("Escalation", "If the issue is not resolved, the customer may escalate to the grievance officer. Every escalation is logged."),
                         ("Data and privacy", "Personal data is used only to resolve the request and is never shared without consent.")]:
            body += [Paragraph(sec, ss["Heading2"]), Paragraph(txt, ss["BodyText"])]
        SimpleDocTemplate(str(path), pagesize=A4).build(body)
    docs = []
    for i in range(40):
        t = r.choice(topics).capitalize() + f" policy {i + 1:02d}"; days, fee = r.choice([7, 10, 14, 30]), r.choice([0, 49, 99, 199])
        pdf(out / "docs" / f"policy_{i + 1:02d}.pdf", t, "1.0", days, fee); docs.append((i + 1, t, days, fee))
    for i, t, days, fee in r.sample(docs, 3):
        pdf(out / "docs_changed" / f"policy_{i:02d}.pdf", t, "2.0", days + 7, fee)
    print(f"{domain}: {D['co']}, 5,000 tickets, 200 labels, 40 PDFs (+3 changed), 30 Genie questions -> {out}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--domain", default="retail"); a = ap.parse_args()
    for d in (DOMAINS if a.domain == "all" else [a.domain]): make(d)
