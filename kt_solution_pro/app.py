"""
KT Solution (Kairox Tech Solution) - professional company website
Run:  pip install flask
      python app.py
Open: http://127.0.0.1:5000

Visitor opinions are saved in feedback.json next to this file.
Enquiries are saved in enquiries.json.
"""
import json
from datetime import datetime
from pathlib import Path

from flask import Flask, abort, redirect, render_template_string, request, url_for

app = Flask(__name__)
BASE = Path(__file__).parent
FEEDBACK_FILE = BASE / "feedback.json"
ENQUIRY_FILE = BASE / "enquiries.json"

COMPANY = "KT Solution"
FULL_NAME = "Kairox Tech Solution"

SERVICES = [
    {"icon": "</>", "title": "Software development",
     "text": "Custom web and desktop software built around how your team actually works.", "tags": []},
    {"icon": "◎", "title": "CRM system",
     "text": "Track leads, deals and customers in one place, shaped to your sales process.", "tags": []},
    {"icon": "▭", "title": "Website development",
     "text": "Fast, responsive websites that explain what you do and bring in enquiries.", "tags": []},
    {"icon": "⟳", "title": "Automation",
     "text": "Replace repeated manual work like reports, follow-ups and data entry.", "tags": []},
    {"icon": "✦", "title": "AI integration",
     "text": "Add chatbots, document search and smart assistants to the tools you already use.", "tags": []},
    {"icon": "▤", "title": "MIS and data analytics",
     "text": "Turn scattered data into reports and dashboards you can decide from.",
     "tags": ["MIS", "SQL", "MS Access", "Excel", "Power BI", "Data analytics"]},
    {"icon": "₹", "title": "Accounting and compliance",
     "text": "Keep your books clean and your filings on time, without last-minute stress.",
     "tags": ["Tally Prime", "GST filing", "IT filing", "Annual returns"]},
]

WHY = [
    ("Technology and finance under one roof",
     "Most vendors build software or handle accounts. We do both, so your systems and your numbers always agree."),
    ("Built for your process",
     "We start with how you work today, then build around it instead of forcing you into a generic tool."),
    ("Clear plans, no surprises",
     "You get a written scope, regular demos and honest timelines before and during the project."),
    ("Data you can trust",
     "Clean SQL databases, tidy Excel and Access files, and Power BI dashboards that match your books."),
    ("Compliance handled properly",
     "GST, income tax and annual returns are filed on schedule, with records ready if you are asked."),
    ("Support after launch",
     "We train your team, fix issues quickly and keep improving the system as your business grows."),
]

STEPS = [
    ("Discover", "We learn your goals, team and current tools."),
    ("Design", "You review screens and a clear plan before we build."),
    ("Build", "Regular demos so you see progress at every stage."),
    ("Launch and support", "We deploy, train your team and stay available."),
]


from demos import DEMOS, DEMO_BODIES, DEMO_SCRIPTS, DEMO_SHELL


def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save(path, items):
    path.write_text(json.dumps(items, indent=2, ensure_ascii=False), encoding="utf-8")


from home import HOME as PAGE


@app.route("/")
def home():
    opinions = load(FEEDBACK_FILE)[-6:][::-1]
    return render_template_string(
        PAGE, company=COMPANY, full_name=FULL_NAME, services=SERVICES,
        why=WHY, steps=STEPS, demos=DEMOS, opinions=opinions, year=datetime.now().year,
        sent=request.args.get("sent"), thanks=request.args.get("thanks"),
    )


@app.route("/demo/<slug>")
def demo(slug):
    d = next((x for x in DEMOS if x["slug"] == slug), None)
    if d is None:
        abort(404)
    return render_template_string(DEMO_SHELL, d=d, company=COMPANY,
                                  body=DEMO_BODIES[slug], script=DEMO_SCRIPTS[slug])


@app.route("/opinion", methods=["POST"])
def opinion():
    name = request.form.get("name", "").strip()[:60] or "Guest"
    comment = request.form.get("comment", "").strip()[:600]
    try:
        rating = min(5, max(1, int(request.form.get("rating", 5))))
    except ValueError:
        rating = 5
    if comment:
        items = load(FEEDBACK_FILE)
        items.append({"name": name, "rating": rating, "comment": comment,
                      "date": datetime.now().strftime("%d %b %Y")})
        save(FEEDBACK_FILE, items)
    return redirect(url_for("home", thanks=name) + "#opinion")


@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()[:60] or "friend"
    items = load(ENQUIRY_FILE)
    items.append({
        "name": name,
        "email": request.form.get("email", "").strip()[:120],
        "service": request.form.get("service", "").strip()[:80],
        "message": request.form.get("message", "").strip()[:1500],
        "date": datetime.now().isoformat(timespec="seconds"),
    })
    save(ENQUIRY_FILE, items)
    return redirect(url_for("home", sent=name) + "#contact")


if __name__ == "__main__":
    app.run(debug=True)
