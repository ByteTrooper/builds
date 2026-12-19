#!/usr/bin/env python3
"""Build the hub page. Reads data/*.json (real hirist MCP output) and writes index.html.

No key is used at build time or page load: the JSON files are the pull, committed.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
junior = json.loads((ROOT / "data/junior.json").read_text())
testbar = json.loads((ROOT / "data/testbar.json").read_text())

BANDS = [
    {
        "label": b["label"],
        "postings": b["postings"],
        "avg_apps": b["avg_apps"],
        "floor_lpa": b["floor_lpa"],
        "top_lpa": b["top_lpa"],
        "avg_ask_lpa": b["avg_ask_lpa"],
        "candidates": b["candidates"],
        "candidates_per_posting": b["candidates_per_posting"],
        "gap_lpa": b["gap_lpa"],
    }
    for b in junior["bands"]
]
POSTINGS = [
    {
        "id": p["id"],
        "title": p["title"],
        "company": p["company"],
        "band_lpa": p.get("band_lpa"),
        "applied": p["applied"],
        "tokens": p["tokens"],
        "questions": [
            {"question": q["question"], "jd_line": q["jd_line"], "listen_for": q["listen_for"]}
            for q in p["questions"]
        ],
    }
    for p in testbar["postings"]
]

L = "https://bytetrooper.github.io"


FINDINGS = [
    (
        "68.6%",
        "of the 5,472 companies with 50 or more applications shortlisted nobody: 3,756 of them",
        "4,424 shortlisted under one percent. By band: 80.2% of the 1,823 taking 50 to 99 shortlisted nobody, vs "
        "27.8% of the 36 taking 2,000 or more. Volume tracks employer type, not queue quality; band thresholds are in the query.",
        "run_sql, companies by application volume, replyodds/fixtures/hirist.json company_shortlists, 2026-12-19T09:48:09Z",
        f"{L}/replyodds/",
        "replyodds",
    ),
    (
        "4",
        "median applications per active posting. Across 95,715: mean 11.65, 90th percentile 25, 99th 116",
        "A long tail: the 2,376 application posting everyone quotes sits above 99.98% of the market. Quote median and "
        "mean together, never an average alone.",
        "run_sql, 95,715 active postings, percentile offsets and CASE buckets, 2026-12-19",
        f"{L}/replyodds/",
        "distribution",
    ),
    (
        "14.42",
        "candidates per posting at a year of experience or less: 31,789 for 2,205 postings",
        "Those postings average 98.4 applications and publish a 10.0 LPA floor; the average candidate asks 6.1. "
        "Another file's 96.5 mean covers only the 2,090 that publish a band, so this page uses 2,205; floor and top "
        "are computed over those 2,090. Expected CTC is self reported: 6.1 is what candidates say, not what they are "
        "offered. The gap narrows with experience: 2.6 LPA at 6 to 8 years and 0.1 LPA at 9 plus.",
        "run_sql, postings and candidates by experience band, 2026-12-19T09:57:38Z",
        f"{L}/labs/junior.html",
        "pricing page",
    ),
    (
        "96.6%",
        "of active postings publish a salary band",
        "Not a transparency problem: the band is there; juniors still ask 3.9 lakh under it. hirist does not hide pay.",
        "run_sql, disclosed min and max salary, 95,715 active postings, 2026-12-19",
        f"{L}/jobtruth/",
        "jobtruth",
    ),
    (
        "12,575",
        "active postings never got an application; 8,337 have been live over a year",
        "Unopened is not the same as would read you. The ghost check sorts by fit; it promises no answer.",
        "run_sql, applications_count = 0 by age, 2026-12-19",
        f"{L}/labs/ghost.html",
        "ghost check",
    ),
    (
        "0.93% to 19.39%",
        "shortlist rate, postings taking 1 to 50 applications vs 1,000 or more",
        "Volume likely means employer type: 1,000 plus postings are mass hiring funnels. A correlation, "
        "not advice to apply only to the busiest.",
        "run_sql, applications joined to jobs, bucketed on applications_count, 1,413,004 rows, 2026-12-19",
        f"{L}/replyodds/",
        "funnel",
    ),
    (
        "24 of 318",
        "Bangalore python or backend java postings mention a notice period at all",
        "One role, one city: a sample, not the platform. Honest size is part of the finding; platform totals "
        "sit in the same file.",
        "search_jobs, get_job per posting, run_sql for totals, 2026-12-19T10:05:40Z",
        f"{L}/labs/notice.html",
        "notice filter, evidence",
    ),
    (
        "5.75% vs 0.53%",
        "shortlist rate, Pune vs Chennai. Bengaluru, with most applications: 1.71%",
        "Mostly employer mix, not the candidate. Supply is lopsided too: Delhi 1,218 active jobs for 19,577 "
        "candidates; Bengaluru 31,942 for 49,694 and 543,149 of the 1,413,004 applications. A correlation, not a "
        "claim that a city changes your odds.",
        "run_sql, applications to jobs to cities, HAVING more than 20,000 applications, 2026-12-19",
        f"{L}/replyodds/",
        "replyodds",
    ),
]

BUILDS = [
    ("Apply Window", "https://bytetrooper.github.io/applywindow/", "https://github.com/ByteTrooper/applywindow",
     "The live half. Six panels computed live from the hirist MCP with your own key: five jobs to apply to today and "
     "the ones to skip, your edge, ghost index, career GPS, skill radar, remote edge. No backend, no model; the key "
     "stays in the tab."),
    ("replyodds", f"{L}/replyodds/", "https://github.com/ByteTrooper/replyodds",
     "After you apply, across all 1,413,004 applications: 81.8% still marked Applied, no recruiter action recorded; 18.2% got one, 1.6% shortlisted. "
     "Last twelve months: 85.6% of 787,378 still marked Applied, no recruiter action recorded (recent ones had less time). Of 692 companies with 300 or more, "
     "91 opened none; at 500 or more, 19 of 293. Counts move by one or two at the window edge. Plus top jobs with "
     "funnels, band vs ask."),
    ("hireproof", f"{L}/hireproof/", "https://github.com/ByteTrooper/hireproof",
     "A profile built from artifacts you can open; each claim verified, unverified or contradicted. Demo: TypeScript "
     "claimed as primary vs a public record that is 0.1% TypeScript."),
    ("rejectme", f"{L}/rejectme/", "https://github.com/ByteTrooper/rejectme",
     "Why you'd be rejected, before you apply: nine deterministic rules, each citing the posting line and the smallest fix."),
    ("sixtysecond", f"{L}/sixtysecond/", "https://github.com/ByteTrooper/sixtysecond",
     "A 60 second voice screen: three role questions, five criteria incl. pace and structure, a recruiter card naming "
     "the deciding answer."),
    ("jobtruth", f"{L}/jobtruth/", "https://github.com/ByteTrooper/jobtruth",
     "Inferred salary bands from comparable postings (evidence shown, labelled an inference), whether the job is still "
     "open, title vs requirements. Its four Lever boards are our only real company names; the rest is fictional."),
]

EXTRA = [
    ("sixtysecond voice", f"{L}/sixtysecond-voice/", "https://github.com/ByteTrooper/sixtysecond-voice",
     "Scores a real recording, each score linked to its second of audio; a noise table shows the transcript survives a "
     "busy cafe. The ElevenLabs prize entry."),
    ("labs", f"{L}/labs/", "https://github.com/ByteTrooper/labs",
     "Eight one-screen ideas: junior pricing, test me on the real job, who answers, ghost check, one line fix, fit "
     "without the title, counter offer card, notice filter (evidence)."),
]

SURVEY = [
    ("Test Me On The Real Job", 6),
    ("ReplyOdds", 4),
    ("GhostCheck", 4),
    ("The One-Line Fix", 4),
    ("RejectMe", 3),
    ("HireProof", 3),
    ("JobTruth", 3),
    ("SixtySecond", 3),
    ("Fit Without The Title", 0),
    ("Counter-Offer Card", 0),
]
SURVEY_N = 11

QUOTES = [
    ("P", "Round-by-round signal tracker: what each stage actually tests (coding vs. system design vs. product sense) "
          "and the exact prep gap that caused rejections in past loops.", True),
    ("no name given",
     "Sometimes, even after preparing well and performing confidently in an interview, I still get rejected. This makes "
     "me question whether I actually performed poorly or whether the company overlooked my potential. What if I had an "
     "interview performance score backed by evidence from my actual answers? I could confidently share that report with "
     "others and have something objective to support my experience instead of silently blaming myself.", True),
    ("S", "Auto follow up, trackboard for all my own application it's statuses.", False),
    ("V", "Know more about the company kind of one.", False),
    ("no name given", "Psychology analysis of recruiter and candidate.", False),
]

APPS_PATH = ROOT / "data/applications.json"
APPS = json.loads(APPS_PATH.read_text()) if APPS_PATH.exists() else None

STATIC_LINKS = [
    ("Who actually answers", f"{L}/labs/answers.html",
     "Companies with 50 or more applications, ranked by shortlist share. Names fictional, as in the source."),
    ("The notice period filter", f"{L}/labs/notice.html",
     "What 318 postings say about notice. Evidence, not a product: 24 of 318 is small."),
    ("The counter offer card", f"{L}/labs/counter.html",
     "A counter offer against the published band for your years."),
    ("The ghost check", f"{L}/labs/ghost.html",
     "Never-opened postings, best shots first. 12,575 active postings have zero applications."),
]


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg_bars(items, unit="", fmt=None, w=640, rowh=42, labelw=210):
    fmt = fmt or (lambda v: f"{v:g}{unit}")
    mx = max(v for _, v in items) or 1
    h = rowh * len(items) + 6
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="{h}" role="img">']
    for i, (lab, v) in enumerate(items):
        y = i * rowh + 4
        bw = max(3, round((w - labelw - 74) * (v / mx)))
        out.append(f'<text x="0" y="{y+15}" class="svg-lab">{esc(lab)}</text>')
        out.append(f'<rect x="{labelw}" y="{y+3}" width="{bw}" height="15" rx="3" class="svg-bar"/>')
        out.append(f'<text x="{labelw+bw+8}" y="{y+15}" class="svg-val">{esc(fmt(v))}</text>')
    out.append("</svg>")
    return "".join(out)


def svg_pairs(items, unit=" LPA", w=640, rowh=50, labelw=170):
    mx = max(max(a, b) for _, a, b in items) or 1
    h = rowh * len(items) + 22
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="{h}" role="img">']
    out.append(f'<rect x="{labelw}" y="2" width="10" height="8" rx="2" class="svg-bar"/>'
               f'<text x="{labelw+16}" y="10" class="svg-lab">published floor</text>'
               f'<rect x="{labelw+130}" y="2" width="10" height="8" rx="2" class="svg-bar2"/>'
               f'<text x="{labelw+146}" y="10" class="svg-lab">average ask</text>')
    for i, (lab, floor, ask) in enumerate(items):
        y = i * rowh + 18
        bw1 = max(2, round((w - labelw - 80) * floor / mx))
        bw2 = max(2, round((w - labelw - 80) * ask / mx))
        out.append(f'<text x="0" y="{y+12}" class="svg-lab">{esc(lab)}</text>')
        out.append(f'<rect x="{labelw}" y="{y+2}" width="{bw1}" height="11" rx="3" class="svg-bar"/>')
        out.append(f'<rect x="{labelw}" y="{y+15}" width="{bw2}" height="11" rx="3" class="svg-bar2"/>')
        out.append(f'<text x="{labelw+max(bw1,bw2)+8}" y="{y+18}" class="svg-val">{floor:g} / {ask:g}</text>')
    out.append("</svg>")
    return "".join(out)


def html_funnel(steps):
    mx = steps[0][1]
    rows = []
    for lab, v, note in steps:
        pct = max(4, round(100.0 * v / mx))
        rows.append(
            f'<div class="frow"><div class="lhs"><div class="barwrap">'
            f'<div class="bar" style="width:{pct}%"></div></div>'
            f'<div class="vcol"><b>{v}</b><span>{esc(lab)}</span></div></div>'
            f'<div class="note">{esc(note)}</div></div>'
        )
    return '<div class="funnel">' + "".join(rows) + "</div>"


CHART_VOLUME = svg_bars([("1 to 50 applications", 0.93), ("51 to 200", 1.14),
                         ("201 to 1,000", 2.82), ("1,000 or more", 19.39)], unit="%",
                        fmt=lambda v: f"{v:g}%")
CHART_DIST = svg_bars([("median", 4), ("mean", 11.65), ("90th percentile", 25),
                       ("99th percentile", 116)], unit=" apps", fmt=lambda v: f"{v:g}")
CHART_BANDS = svg_pairs([("0 to 1", 10.0, 6.1), ("2 to 3", 12.7, 9.5), ("4 to 5", 16.6, 13.7),
                         ("6 to 8", 23.1, 20.5), ("9 or more", 35.1, 35.0)])
def svg_hero_bands(w=480, rowh=38, labelw=74):
    items = [("0 to 1", 10.0, 6.1), ("2 to 3", 12.7, 9.5), ("4 to 5", 16.6, 13.7),
             ("6 to 8", 23.1, 20.5), ("9 or more", 35.1, 35.0)]
    mx = 35.1
    h = rowh * len(items) + 32
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="{h}" role="img">']
    out.append('<rect x="0" y="0" width="9" height="8" rx="2" class="svg-bar"/>'
               '<text x="14" y="8" class="svg-lab">published floor</text>')
    out.append('<rect x="152" y="0" width="9" height="8" rx="2" class="svg-bar2"/>'
               '<text x="166" y="8" class="svg-lab">average ask</text>')
    for i, (lab, fl, ask) in enumerate(items):
        y = i * rowh + 22
        bw = max(2, round((w - labelw - 86) * fl / mx))
        bw2 = max(2, round((w - labelw - 86) * ask / mx))
        out.append(f'<text x="0" y="{y+17}" class="svg-lab">{esc(lab)}</text>')
        out.append(f'<rect x="{labelw}" y="{y+4}" width="{bw}" height="10" rx="3" class="svg-bar"/>')
        out.append(f'<rect x="{labelw}" y="{y+16}" width="{bw2}" height="10" rx="3" class="svg-bar2"/>')
        out.append(f'<text x="{labelw+max(bw,bw2)+8}" y="{y+18}" class="svg-val">{fl:g} / {ask:g}</text>')
    out.append("</svg>")
    return "".join(out)


HERO_BANDS = svg_hero_bands()


def svg_hero_outcomes(w=480, rowh=40, labelw=96):
    items = [("no action", 1156091, "81.8%"), ("rejected", 101080, "7.2%"),
             ("viewed", 94560, "6.7%"), ("shortlisted", 22144, "1.6%")]
    mx = 1156091
    h = rowh * len(items) + 8
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="{h}" role="img">']
    for i, (lab, v, pct) in enumerate(items):
        y = i * rowh + 6
        bw = max(3, round((w - labelw - 96) * v / mx))
        cls = "svg-bar" if lab == "shortlisted" else "svg-bar2"
        out.append(f'<text x="0" y="{y+18}" class="svg-lab">{esc(lab)}</text>')
        out.append(f'<rect x="{labelw}" y="{y+7}" width="{bw}" height="13" rx="3" class="{cls}"/>')
        out.append(f'<text x="{labelw+bw+8}" y="{y+18}" class="svg-val">{pct}</text>')
    out.append("</svg>")
    return "".join(out)


HERO_OUTCOMES = svg_hero_outcomes()

CHART_QUEUE = svg_bars([("0 to 1 yrs", 14.42), ("2 to 3", 1.24), ("4 to 5", 0.59),
                        ("6 to 8", 0.39), ("9 or more", 1.08)], fmt=lambda v: f"{v:g}")

CHART_FOR = {1: CHART_DIST, 2: CHART_QUEUE, 3: CHART_BANDS, 5: CHART_VOLUME}

MARKET = [
    ("Developers describe the same thing in their own words: a 2.5-year .NET developer, one month of applying, "
     "no responses at all.",
     "https://www.reddit.com/r/developersIndia/comments/1mcestd/job_hunt_turned_into_a_nightmare_net_dev_25_yoe_0/",
     "r/developersIndia, 29 July 2025"),
    ("Applicants per open role in India more than doubled since early 2022; 84% of Indian professionals feel "
     "unprepared to job hunt in 2026.",
     "https://www.peoplematters.in/news/recruiting-and-onboarding/applicants-per-job-double-in-india-intensifying-job-search-pressure-linkedin-47949",
     "People Matters, 8 January 2026, LinkedIn research"),
    ("63% of candidates are left in the dark after interviews; 61% have been ghosted after one. 2,200 job seekers, "
     "US, UK and Ireland.",
     "https://www.prnewswire.com/news-releases/only-7-of-candidates-say-the-job-market-favors-them-amidst-challenges-of-ageism-ai-cheating-and-ghosting-302507370.html",
     "Greenhouse 2025 Workforce and Hiring Report, 17 July 2025"),
    ("Boards show listings, never what happened after you applied. hirist holds that number.",
     "",
     "our reading of Naukri, LinkedIn, Indeed and Wellfound; why we built on hirist"),
]

def market_html():
    items = []
    for claim, url, label in MARKET:
        link = f'<a href="{url}">{label}</a>' if url else f'<i>{label}</i>'
        items.append(f"<li>{claim} {link}</li>")
    return '<ul class="bullets market">' + "".join(items) + "</ul>"


def survey_html():
    rows = []
    for name, n in SURVEY:
        pct = round(100.0 * n / SURVEY_N, 1)
        width = max(pct, 0.6)
        rows.append(
            f'<div class="srow"><div class="sname">{name}</div>'
            f'<div class="sbar"><i style="width:{width}%"></i></div>'
            f'<div class="snum">{n} of {SURVEY_N} &middot; {pct:g}%</div></div>'
        )
    return "".join(rows)


def quotes_html():
    out = []
    for who, text, post in QUOTES:
        tag = '<span class="qtag">after a rejection</span>' if post else ""
        out.append(f'<div class="quote"><div class="qtext">"{text}"</div>'
                   f'<div class="qwho">{who} {tag}</div></div>')
    return "".join(out)


def apps_html():
    if not APPS:
        return ""
    cells = "".join(
        f'<div class="cell"><div class="n">{c["count"]}</div><div class="l">{c["label"]}</div></div>'
        for c in APPS["counts"]
    )
    funnel = html_funnel([
        ("applications", 677, "since 3 December"),
        ("rejections", 20, "about 3 percent"),
        ("real conversations", 6, "about 0.9 percent"),
        ("still live", 3, "named by stage only"),
    ])
    prow = "".join(
        f'<tr><td>{r["portal"]}</td><td class="money">{r["applied"]}</td><td class="money">{r["outcomes"]}</td></tr>'
        for r in APPS["by_portal"]
    )
    portal_bars = svg_bars([(r["portal"], r["applied"]) for r in APPS["by_portal"]],
                           fmt=lambda v: f"{v:g} apps")
    ch = APPS["rejections"]["by_channel"]
    sy = APPS["rejections"]["by_system"]
    stages = "; ".join(APPS["steps"]["live"])
    caveats = "".join(f"<li>{c}</li>" for c in APPS["caveats"])
    cells_work = "".join(
        f'<div class="cell"><div class="n">{w["count"]}</div><div class="l">{w["label"]}</div></div>'
        for w in APPS.get("work", []))
    methods = "".join(f"<li>{m}</li>" for m in APPS.get("work_methods", []))
    counters = ('<div class="calc-grid">' + cells_work + '</div>'
                + (f'<ul class="caveats">{methods}</ul>' if methods else ""))
    return f"""
  <h3 class="track" id="mine">Harshith, sixteen days, 677 applications <span>Track 4 &middot; Harshith's own mail</span></h3>
  <p class="sub">{APPS["headline"]}</p>
  <div class="chart">{funnel}</div>
  <p class="sub">{APPS["method"]}</p>
  <div class="calc-grid">{cells}</div>
  <p class="sub" style="margin-top:14px">{APPS["rejections"]["total"]} rejections: {ch[0]["count"]} employer mail,
  {ch[1]["count"]} LinkedIn notifications only. By sender: {", ".join(f'{x["system"]} {x["count"]}' for x in sy)}.</p>
  <p class="sub">{APPS["steps"]["total"]} real next steps, by stage only: {stages}. The other
  {APPS["steps"]["ended_or_waiting"]} ended or wait on him.</p>
  <h4 class="sub2">Where they went</h4>
  <div class="chart">{portal_bars}</div>
  <table><thead><tr><th>portal</th><th>applications</th><th>any outcome</th></tr></thead><tbody>{prow}</tbody></table>
  <h4 class="sub2">The rest of the work</h4>
  {counters}
  <h4 class="sub2">Caveats</h4>
  <ul class="caveats">{caveats}</ul>
  <p class="sub">{APPS["finding"]}</p>"""


def finding_html(idx, num, claim, caveat, src, href, label):
    chart = CHART_FOR.get(idx, "")
    chart_html = f'<div class="chart">{chart}</div>' if chart else ""
    return f"""
    <div class="finding">
      <div class="num">{num}</div>
      <div>
        <div class="claim">{claim}</div>
        <div class="caveat">{caveat}</div>
        {chart_html}
        <div class="src">{src} &middot; <a href="{href}">{label}</a></div>
      </div>
    </div>"""


def build_card(name, href, source, text):
    return f"""
    <div class="build">
      <div class="row"><a class="name" href="{href}">{name}</a></div>
      <p>{text}</p>
      <div class="links"><a href="{href}">demo</a> &middot; <a href="{source}">source</a></div>
    </div>"""


def static_card(name, href, text):
    return f"""
    <a class="toolcard" href="{href}">
      <div class="tname">{name}</div>
      <div class="ttext">{text}</div>
      <div class="tgo">open</div>
    </a>"""


HTML = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png">
<meta name="theme-color" content="#0a0e14">
<title>Almost nobody is shortlisted: 1.6% of 1,413,004 applications</title>
<meta property="og:title" content="Almost nobody is shortlisted: 1.6% of 1,413,004 applications">
<meta property="og:description" content="1.6% of 1,413,004 real hirist applications were shortlisted. The findings, the builds and six tools that need no key.">
<meta property="og:url" content="{L}/builds/">
<meta name="twitter:card" content="summary">
<meta name="description" content="Almost nobody is shortlisted: 1.6% of 1,413,004 real applications. The findings, the builds and six tools that need no key.">
<style>
  :root {{ --bg:#08090b; --panel:#0e1116; --panel-2:#131820; --line:#1d232d; --text:#eef2f6;
          --muted:#a7b1bd; --accent:#4c8dff; --green:var(--accent); --amber:var(--muted); }}
  * {{ box-sizing: border-box; }}
  html {{ scroll-behavior: smooth; }}
  body {{ margin:0; background:var(--bg); color:var(--text);
         font:1rem/1.65 ui-sans-serif,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
         -webkit-font-smoothing:antialiased; }}
  .wrap {{ max-width:960px; margin:0 auto; padding:72px 24px 130px; }}

  /* sticky section nav */
  .snav {{ position:sticky; top:0; z-index:20; display:flex; gap:22px; padding:12px 0 11px;
          background:#08090b; box-shadow:0 1px 0 var(--line); border-bottom:1px solid var(--line);
          font:600 .72rem/1 ui-monospace,Menlo,monospace; letter-spacing:.13em; text-transform:uppercase; }}
  .snav a.on {{ color:#eef4fb; }}
  .snav a {{ color:#7d8899; text-decoration:none; }}
  .snav a:hover {{ color:var(--text); }}
  .snav .brand {{ color:var(--text); margin-right:auto; letter-spacing:.16em; display:inline-flex;
                  align-items:center; gap:8px; }}
  .snav .mark {{ width:22px; height:22px; border-radius:4px; display:block; }}

  .eyebrow {{ font:600 .72rem/1 ui-monospace,Menlo,monospace; letter-spacing:.18em; text-transform:uppercase;
             color:var(--accent); }}
  h1 {{ font-size:clamp(2.2rem,5.4vw,3.4rem); line-height:1.04; letter-spacing:-.03em; margin:18px 0 0; }}
  h2 {{ font-size:clamp(1.55rem,3.2vw,2.4rem); line-height:1.12; letter-spacing:-.022em; margin:0; }}
  h2.lead-h {{ font-size:clamp(1.7rem,3.6vw,2.5rem); line-height:1.06; letter-spacing:-.03em; margin:18px 0 0; }}
  h3 {{ font-size:1.15rem; line-height:1.3; letter-spacing:-.01em; margin:0 0 6px; }}

  /* hero figures */
  .hero-screen {{ min-height:0; display:flex; flex-direction:column; justify-content:center; gap:8px;
                  position:relative; padding:20px 0 22px; }}
  .hero-grid {{ margin-block:0; display:grid; align-items:center; grid-template-columns:minmax(0,1.06fr) minmax(0,.94fr); gap:clamp(20px,4vw,54px);
                align-items:center; }}
  .hl {{ font:800 clamp(1.3rem,2.3vw,2rem)/1.2 ui-monospace,Menlo,monospace; letter-spacing:-.025em;
         margin:0; color:#f4f8fc; max-width:26ch; }}
  .setup {{ margin:18px 0 0; font-size:1rem; line-height:1.5; color:#cfdae6; max-width:520px; }}
  .hero-screen .figs {{ display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:clamp(18px,3vw,36px);
                       margin-top:24px; align-items:start; }}
  .hero-screen .fig {{ min-width:0; }}
  .hero-screen .fig .l {{ max-width:none; font-size:.6rem; letter-spacing:.07em; line-height:1.45;
                          overflow-wrap:break-word; }}
  .hero-screen .fig .n {{ white-space:nowrap; }}
  .hero-screen .fig .n {{ font-size:clamp(1.45rem,2.5vw,2.2rem); letter-spacing:-.04em; }}
  .hero-screen .cta {{ margin-top:26px; }}
  .say.invalid {{ border-left-color:#f0b45a; color:#f3d9b0; }}
  .caveat-line {{ color:var(--muted); font-size:.8rem; line-height:1.5; margin:10px 0 0; max-width:520px; }}
  .chartcard {{ margin:0; border:1px solid var(--line); border-radius:12px; background:#0a0e14;
                padding:18px 18px 16px; }}
  .chartcard .cap {{ margin:0 0 16px; font:.68rem/1.5 ui-monospace,Menlo,monospace; letter-spacing:.08em;
                     text-transform:uppercase; color:#6f7b8a; }}
  .chartcard .chart {{ margin:0; max-width:none; }}
  .chartcard .foot {{ margin:16px 0 0; font:.68rem/1.5 ui-monospace,Menlo,monospace; color:#5f6b7a; }}
  .hero-screen .chart svg rect.svg-bar, .hero-screen .chart svg rect.svg-bar2 {{
      transform-box:fill-box; transform-origin:left center;
      animation:grow .85s cubic-bezier(.2,.85,.25,1) both; }}
  .hero-screen .chart svg rect.svg-bar2 {{ animation-delay:.09s; }}
  @keyframes grow {{ from {{ transform:scaleX(0); opacity:.25; }} to {{ transform:scaleX(1); opacity:1; }} }}
  @media (prefers-reduced-motion:reduce) {{ .hero-screen .chart svg rect {{ animation:none; }} }}
  .cue {{ margin-top:18px; padding-top:0; font:.7rem/1 ui-monospace,Menlo,monospace; letter-spacing:.18em;
          text-transform:uppercase; color:#6f7b8a; }}
  @media (max-width:900px) {{ .hero-grid {{ grid-template-columns:1fr; gap:20px; }} .hl {{ max-width:none; }} }}
  @media (max-width:700px) {{ .hero-screen {{ min-height:0; padding:10px 0 18px; }}
      .hero-screen .chart svg {{ height:auto; max-height:150px; }} .hl {{ font-size:1.12rem; }}
      .chartcard .cap, .chartcard .foot {{ font-size:.6rem; }} .chartcard {{ padding:12px 12px 8px; }}
      .setup {{ font-size:.88rem; margin-top:10px; }}
      .hero-screen .fig .n {{ font-size:1.45rem; }} .hero-screen .fig .l {{ font-size:.55rem; }}
      .hero-screen .figs {{ gap:14px; }} .chartcard {{ padding:14px 14px 12px; }}
      .hero-screen .figs {{ margin-top:18px; }} .caveat-line {{ font-size:.86rem; }} }}
  .figs {{ display:flex; align-items:flex-end; gap:clamp(18px,5vw,56px); flex-wrap:wrap; margin:34px 0 6px; }}
  .fig .n {{ font:800 clamp(2.6rem,8vw,4rem)/.92 ui-monospace,Menlo,monospace; letter-spacing:-.045em; }}
  .fig .l {{ overflow-wrap:break-word; margin-top:10px; font:600 .72rem/1.35 ui-monospace,Menlo,monospace; letter-spacing:.1em;
            text-transform:uppercase; color:var(--muted); max-width:170px; }}
  .fig.gap .n {{ color:var(--accent); }}
  .fig.gap .l {{ color:#8fb6ff; }}
  .lead {{ font-size:1.25rem; line-height:1.5; color:#dbe3ec; max-width:640px; margin:26px 0 0; }}
  .sub {{ color:var(--muted); max-width:660px; font-size:1rem; margin:12px 0 0; }}
  .sub b {{ color:#e7eef6; }}
  code {{ font:.8rem/1.5 ui-monospace,Menlo,monospace; background:#141a22; border:1px solid var(--line);
         border-radius:4px; padding:1px 5px; color:#c9d6e3; }}
  .cta {{ display:flex; flex-wrap:wrap; gap:10px; margin-top:30px; }}
  .btn {{ display:inline-flex; align-items:center; min-height:44px; text-decoration:none; font-weight:600;
         font-size:.9rem; padding:0 18px; border-radius:9px; background:var(--accent); color:#04080f; border:0;
         cursor:pointer; }}
  .btn.ghost {{ background:transparent; border:1px solid var(--line); color:#d5dde6; }}
  .btn:hover {{ filter:brightness(1.08); }}
  .btn.small {{ min-height:38px; font-size:.8rem; padding:0 13px; }}

  /* bands */
  .band {{ margin-top:34px; border-left:2px solid var(--accent); background:#0b0f16; color:#c4d2e2;
          border-radius:0 8px 8px 0; padding:16px 20px; font-size:.95rem; line-height:1.65; max-width:720px; }}
  .band b {{ color:#eaf2fb; }}
  .band a {{ color:#8fb6ff; }}

  /* sections */
  .sec {{ margin-top:96px; }}
  #research, #static, #builds, #live, .sec, .track, .findings {{ scroll-margin-top:76px; }}
  .sechead {{ display:flex; align-items:baseline; gap:16px; }}
  .sechead .no {{ font:700 .85rem/1 ui-monospace,Menlo,monospace; color:var(--accent); letter-spacing:.1em; }}
  .sechead h2 {{ flex:1; }}
  .secsub {{ margin:12px 0 0; font:.78rem/1.6 ui-monospace,Menlo,monospace; color:#6f7b8a; max-width:660px; }}
  .track {{ margin:64px 0 0; font-size:clamp(1.3rem,2.4vw,1.7rem); letter-spacing:-.02em; }}
  .track span {{ display:block; margin-top:8px; font:.78rem/1.55 ui-monospace,Menlo,monospace; color:#6f7b8a;
                letter-spacing:0; text-transform:none; font-weight:400; }}
  .sub2 {{ margin:32px 0 4px; font:600 .72rem/1.4 ui-monospace,Menlo,monospace; letter-spacing:.13em;
          text-transform:uppercase; color:#8b96a5; }}

  /* findings: hairlines, not boxes */
  .findings {{ margin-top:26px; }}
  .finding {{ display:grid; grid-template-columns:150px 1fr; gap:26px; align-items:start;
             border-top:1px solid var(--line); padding:26px 0 8px; }}
  .finding .num {{ font:700 2rem/1 ui-monospace,Menlo,monospace; letter-spacing:-.04em; color:#fff; }}
  .finding .claim {{ font-size:1.05rem; color:#e9eff6; }}
  .finding .caveat {{ margin-top:10px; color:var(--muted); font-size:.92rem; }}
  .finding .src {{ margin-top:12px; font:.72rem/1.6 ui-monospace,Menlo,monospace; color:#5f6b7a; }}
  .finding .src a {{ color:var(--accent); text-decoration:none; }}

  /* charts */
  .chart {{ margin:28px 0 10px; max-width:880px; }}
  .meta a, .sub a, .band a, .hint a {{ color:var(--accent); }}
  .svg-lab {{ fill:#8b96a5; font:13px ui-monospace,Menlo,monospace; }}
  .svg-val {{ fill:#f2f6fa; font:700 13px ui-monospace,Menlo,monospace; }}
  .svg-bar {{ fill:var(--accent); }}
  .svg-bar2 {{ fill:#2f3945; }}

  /* funnel: bar, then the value and its label in their own column */
  .funnel {{ margin:26px 0 6px; max-width:760px; border-top:1px solid var(--line); }}
  .frow {{ display:grid; grid-template-columns:minmax(0,1fr) auto; gap:24px; align-items:center;
           padding:15px 0; border-bottom:1px solid var(--line); }}
  .frow .lhs {{ display:flex; align-items:center; gap:18px; min-width:0; }}
  .frow .barwrap {{ flex:1 1 auto; max-width:300px; min-width:40px; }}
  .frow .bar {{ height:16px; border-radius:3px; background:var(--accent); }}
  .frow .vcol {{ display:grid; gap:4px; min-width:0; }}
  .frow .vcol b {{ font:700 1.15rem/1 ui-monospace,Menlo,monospace; letter-spacing:-.02em; }}
  .frow .vcol span {{ font-size:.9rem; line-height:1.3; color:var(--muted); }}
  .frow .note {{ font:.72rem/1.4 ui-monospace,Menlo,monospace; color:#6f7b8a; text-align:right; white-space:nowrap; }}
  @media (max-width:700px) {{ .frow {{ grid-template-columns:1fr; gap:8px; }}
      .frow .note {{ text-align:left; }} .frow .barwrap {{ max-width:none; }} }}

  /* lists */
  ul.bullets {{ margin:20px 0 0; padding-left:20px; color:var(--muted); font-size:1rem; max-width:700px; }}
  ul.bullets li {{ margin-bottom:12px; }}
  ul.bullets b {{ color:#e7eef6; }}
  ul.bullets a {{ color:var(--accent); text-decoration:none; }}
  ul.caveats {{ margin:12px 0 0; padding-left:20px; color:var(--muted); font-size:.92rem; max-width:700px; }}
  ul.caveats li {{ margin-bottom:8px; }}

  /* survey */
  .survey {{ margin-top:24px; display:grid; gap:12px; }}
  .srow {{ display:grid; grid-template-columns:220px 1fr 150px; gap:16px; align-items:center; }}
  .sname {{ font-size:.95rem; color:#dde5ee; }}
  .sbar {{ height:12px; background:#12161d; border-radius:6px; overflow:hidden; }}
  .sbar i {{ display:block; height:100%; background:var(--accent); border-radius:6px; }}
  .snum {{ font:.76rem/1.4 ui-monospace,Menlo,monospace; color:#8b96a5; text-align:right; }}
  .quotes {{ margin-top:24px; display:grid; gap:14px; }}
  .quote {{ border-left:2px solid var(--line); padding:4px 0 4px 18px; }}
  .quote .qtext {{ font-size:1rem; color:#dfe7ef; }}
  .quote .qwho {{ margin-top:8px; font:.74rem/1.4 ui-monospace,Menlo,monospace; color:#7d8899; }}
  .qtag {{ display:inline-block; margin-left:8px; padding:2px 7px; border-radius:4px;
          background:transparent; color:var(--green); font-size:.62rem; letter-spacing:.09em; text-transform:uppercase; }}

  /* tables */
  table {{ width:100%; border-collapse:collapse; margin-top:20px; font-size:.92rem; }}
  th, td {{ text-align:left; padding:11px 8px; border-bottom:1px solid var(--line); }}
  th {{ font:600 .72rem/1.4 ui-monospace,Menlo,monospace; letter-spacing:.09em; text-transform:uppercase; color:#8b96a5; }}
  td.money {{ font-family:ui-monospace,Menlo,monospace; }}

  /* tools */
  .lane {{ margin-top:22px; border-radius:10px; padding:16px 20px; font-size:.9rem; line-height:1.65; }}
  .lane.static {{ background:#0a1a12; color:#a8d8b9; }}
  .lane.live {{ background:#191407; color:#e8cf9a; }}
  .lane b {{ color:#f2f7f4; }}
  .lane .chip {{ display:inline-block; font:600 .62rem/1 ui-monospace,Menlo,monospace; letter-spacing:.13em;
                text-transform:uppercase; padding:4px 8px; border-radius:4px; margin-right:10px; }}
  .lane.static .chip {{ background:transparent; border:1px solid var(--line); color:var(--green); }}
  .lane.live .chip {{ background:transparent; border:1px solid var(--line); color:var(--amber); }}
  .runbar {{ margin-top:22px; border:1px solid var(--line); background:var(--panel); border-radius:10px;
            padding:14px 16px; display:flex; flex-wrap:wrap; gap:10px; align-items:center;
            color:var(--muted); font-size:.9rem; }}
  .tool {{ margin-top:22px; border-top:1px solid var(--line); padding-top:24px; }}
  .tool h3 {{ font-size:1.15rem; }}
  .tool .hint {{ color:var(--muted); font-size:.95rem; margin:6px 0 18px; max-width:700px; }}
  .calc-row {{ display:flex; gap:18px; flex-wrap:wrap; align-items:flex-end; }}
  label {{ display:block; font:600 .7rem/1 ui-monospace,Menlo,monospace; letter-spacing:.11em; text-transform:uppercase;
          color:#8b96a5; }}
  select, input[type=number], textarea {{ margin-top:8px; background:#0b0f15; color:var(--text);
        border:1px solid #29313c; border-radius:8px; padding:11px 12px; font:.95rem/1.45 inherit; min-height:44px; }}
  select, input[type=number] {{ min-width:170px; }}
  textarea {{ width:100%; resize:vertical; }}
  .calc-out {{ margin-top:20px; }}
  .calc-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(160px,1fr)); gap:14px; }}
  .cell {{ padding:2px 0 2px 14px; border-left:2px solid var(--line); }}
  .cell .n {{ font:700 1.5rem/1.1 ui-monospace,Menlo,monospace; color:#fff; }}
  .cell .n.bad {{ color:#f85149; }}
  .cell .n.mid {{ color:var(--green); }}
  .cell .n.dim {{ color:#4b5563; }}
  .cell .l {{ margin-top:6px; font-size:.78rem; color:var(--muted); }}
  .say {{ margin-top:18px; border-left:2px solid var(--accent); padding:12px 0 12px 16px; color:#cfe3fb; font-size:.98rem; }}
  .say b {{ color:#fff; }}
  .meta {{ margin-top:12px; font:.76rem/1.6 ui-monospace,Menlo,monospace; color:#7d8899; }}
  .q {{ margin-top:20px; border-top:1px solid var(--line); padding-top:16px; }}
  .qh {{ font-size:.98rem; color:#e9eff6; }}
  .listen {{ margin:8px 0 10px; font:.75rem/1.6 ui-monospace,Menlo,monospace; color:#6f7b8a; }}
  .grid4 {{ margin-top:26px; display:grid; grid-template-columns:repeat(auto-fit,minmax(250px,1fr)); gap:26px; }}
  .toolcard {{ display:block; text-decoration:none; padding-top:14px; border-top:1px solid var(--line); }}
  .toolcard .tname {{ font-size:1.02rem; font-weight:600; color:var(--text); }}
  .toolcard .ttext {{ margin-top:8px; color:var(--muted); font-size:.9rem; }}
  .toolcard .tgo {{ margin-top:12px; font:.72rem/1 ui-monospace,Menlo,monospace; color:var(--accent); }}
  audio {{ width:100%; margin-top:10px; }}
  .audio-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(210px,1fr)); gap:20px; margin-top:18px; }}
  .audio-cell {{ padding-top:12px; border-top:1px solid var(--line); }}
  .audio-cell .lang {{ font:600 .72rem/1 ui-monospace,Menlo,monospace; letter-spacing:.12em; text-transform:uppercase;
                      color:#d5dde6; }}
  .audio-cell .line {{ margin-top:10px; font-size:.85rem; color:var(--muted); }}

  /* builds */
  .list {{ margin-top:26px; }}
  .build {{ border-top:1px solid var(--line); padding:26px 0 10px; }}
  .build .row {{ display:flex; justify-content:space-between; align-items:baseline; gap:14px; }}
  .build .name {{ font-size:1.15rem; font-weight:600; letter-spacing:-.01em; color:var(--text); text-decoration:none; }}
  .build .name:hover {{ color:var(--accent); }}
  .build .tag {{ font:600 .6rem/1 ui-monospace,Menlo,monospace; letter-spacing:.12em; text-transform:uppercase;
                color:var(--green); }}
  .build p {{ margin:10px 0 0; color:var(--muted); font-size:.95rem; max-width:700px; }}
  .build .links {{ margin-top:12px; font:.74rem/1.5 ui-monospace,Menlo,monospace; color:#5f6b7a; }}
  .build .links a {{ color:var(--accent); text-decoration:none; }}

  footer {{ margin-top:96px; padding-top:24px; border-top:1px solid var(--line);
           font:.76rem/1.9 ui-monospace,Menlo,monospace; color:#6f7b8a; }}
  footer a {{ color:var(--accent); text-decoration:none; }}

  /* motion */
  @keyframes rise {{ from {{ opacity:0; transform:translateY(8px); }} to {{ opacity:1; transform:none; }} }}
  .sec, .findings, .track, .runbar, .list, .tool {{ animation:rise .15s ease both; }}
  @media (prefers-reduced-motion: reduce) {{
    .sec, .findings, .track, .runbar, .list, .tool {{ animation:none; }}
    html {{ scroll-behavior:auto; }}
  }}

  @media (max-width:700px) {{
    .wrap {{ padding:44px 18px 80px; }}
    .snav {{ display:none; }}
    .btn.small {{ min-height:44px; }}
    .build .name {{ display:inline-flex; align-items:center; min-height:44px; }}
    .sec {{ margin-top:56px; }}
    .track {{ margin-top:44px; }}
    .finding {{ grid-template-columns:1fr; gap:10px; padding:22px 0 6px; }}
    .finding .num {{ font-size:1.7rem; }}
    .srow {{ grid-template-columns:1fr; gap:6px; }}
    .snum {{ text-align:left; }}
    .figs {{ gap:22px; }}
    .fig .l {{ max-width:none; }}
    .grid4 {{ grid-template-columns:1fr; gap:22px; }}
    .calc-row {{ display:block; }}
    .calc-row label {{ margin-bottom:16px; }}
    select, input[type=number] {{ min-width:0; width:100%; max-width:100%; }}
    .audio-grid {{ grid-template-columns:1fr; }}
    .build .row {{ flex-direction:column; gap:6px; }}
  }}
  /* motion: everything below is additive and every rule falls back to the final state */
  html.js-motion .sec.reveal, html.js-motion .sechead.reveal {{ opacity:0; transform:translateY(16px); }}
  html.js-motion .sec.reveal.in, html.js-motion .sechead.reveal.in {{ opacity:1; transform:none;
      transition:opacity .55s ease, transform .55s cubic-bezier(.2,.85,.25,1); }}
  .chart svg.grow rect.svg-bar, .chart svg.grow rect.svg-bar2,
  .chartcard svg.grow rect.svg-bar, .chartcard svg.grow rect.svg-bar2 {{
      transform-box:fill-box; transform-origin:left center; transform:scaleX(0);
      transition:transform .85s cubic-bezier(.2,.85,.25,1); }}
  .chart svg.grow.in rect.svg-bar, .chart svg.grow.in rect.svg-bar2,
  .chartcard svg.grow.in rect.svg-bar, .chartcard svg.grow.in rect.svg-bar2 {{ transform:scaleX(1); }}
  @keyframes flash {{ from {{ opacity:.15; transform:translateY(5px); }} to {{ opacity:1; transform:none; }} }}
  .flash {{ animation:flash .38s ease both; }}
  .build, .toolcard {{ transition:transform .18s ease, border-color .18s ease, box-shadow .18s ease; }}
  .build:hover, .toolcard:hover {{ transform:translateY(-2px); border-color:#31404f;
      box-shadow:0 8px 24px rgba(0,0,0,.35); }}
  .btn {{ transition:transform .15s ease, filter .15s ease, background .15s ease, border-color .15s ease; }}
  .btn:hover {{ transform:translateY(-1px); }}
  .btn:active {{ transform:translateY(0) scale(.99); }}
  .finding .num, .sbar i {{ transition:width .8s cubic-bezier(.2,.85,.25,1); }}
  @media (prefers-reduced-motion:reduce) {{
    html.js-motion .sec.reveal, html.js-motion .sechead.reveal {{ opacity:1; transform:none; }}
    .chart svg.grow rect.svg-bar, .chart svg.grow rect.svg-bar2,
    .chartcard svg.grow rect.svg-bar, .chartcard svg.grow rect.svg-bar2 {{ transform:none; transition:none; }}
    .flash {{ animation:none; }} .build:hover, .toolcard:hover, .btn:hover {{ transform:none; }}
  }}
</style>
</head>
<body>
<div class="wrap">
  <nav class="snav">
    <span class="brand"><img class="mark" src="helmet.png" alt="Harshith C, helmet mark" width="22" height="22">Builds</span>
    <a href="#research">Research</a>
    <a href="#static">Tools</a>
    <a href="#builds">Builds</a>
    <a href="#live">Spoken</a>
  </nav>
  <section class="hero-screen">
    <div class="hero-grid">
      <div>
        <h1 class="hl">Almost nobody is shortlisted: 1.6% of 1,413,004 applications</h1>
        <div class="figs">
          <div class="fig"><div class="n">22,144</div><div class="l">shortlisted, out of 1,413,004 applications. 1.6%</div></div>
          <div class="fig gap"><div class="n">68.6%</div><div class="l">of the 5,472 companies with 50 or more applications shortlisted nobody</div></div>
          <div class="fig"><div class="n">651</div><div class="l">of Harshith's 677 applications got no reply at all</div></div>
        </div>
        <p class="setup">Hirist already knows what happens to every application. Nobody shows the candidate.</p>
        <p class="caveat-line">Jobs, skills, salaries and application outcomes are real hirist data. Company, institute and
        person names are fictional. The salary gap has its own section below.</p>
        <div class="cta">
          <a class="btn" href="https://bytetrooper.github.io/applywindow/">Open Apply Window</a>
          <a class="btn ghost" href="#research">Read the evidence</a>
        </div>
      </div>
      <figure class="chartcard">
        <div class="cap">hirist MCP, 19 December 2026 &middot; every recorded application, by what the employer did next</div>
        {HERO_OUTCOMES}
        <div class="foot">1,413,004 applications: 1,156,091 no action, 101,080 rejected, 94,560 viewed, 22,144 shortlisted. The rest are saved, downloaded or another status.</div>
      </figure>
    </div>
    <div class="cue" aria-hidden="true">&darr; scroll</div>
  </section>

  <div class="eyebrow">hirist techground &middot; 19 December 2026</div>
  <h2 class="lead-h">The fresher number nobody is asking for.</h2>
  <p class="lead">Under a year of experience, candidates ask 6.1 LPA. Their postings publish a 10.0 floor.</p>
  <p class="sub">Nobody loses 3.9 lakh here. On average, candidates ask below a floor the employer already published.
  This data cannot tell us whether a low ask hurts.</p>
  <div class="cta">
    <a class="btn" href="https://bytetrooper.github.io/applywindow/">Open Apply Window</a>
    <a class="btn ghost" href="#research">Research</a>
    <a class="btn ghost" href="#static">No-key tools</a>
  </div>
  <div class="band live-half">
    <b>Apply Window is the live half:</b> six panels, live hirist MCP, your key stays in the tab. Below is the
    offline half; it works with the MCP down.
    <a href="https://bytetrooper.github.io/applywindow/">open Apply Window</a>
  </div>

  <div class="band">
    <b>Built to survive 6pm:</b> no model, server or key in the six no-key tools; MCP numbers are committed JSON.
  </div>

  <section class="sec reveal" id="research">
  <div class="sechead"><span class="no">01</span><h2>The market, measured</h2></div>
  <p class="lead" style="font-size:1.1rem">Four tracks: the platform's own data, the public web, a survey, and one candidate's mail.</p>
  <ul class="bullets">
    <li><b>hirist MCP scan:</b> 95,715 active postings, 1,413,004 applications, 100,000 candidates, pulled 19 December 2026.</li>
    <li><b>Reddit threads and Google research:</b> what candidates say in r/developersIndia and r/Indiajobs, plus
    published reports, every claim linked.</li>
    <li><b>Survey:</b> eleven friends and classmates, one form, quoted as written. Eleven people, not a sample.</li>
    <li><b>Harshith's own mail:</b> sixteen days, 677 applications, what actually came back.</li>
  </ul>

  <h3 class="track">Almost nobody is shortlisted: 1.6% of 1,413,004 applications <span>Track 1 &middot; hirist MCP scan: run_sql and get_job, 19 December 2026</span></h3>
  <p class="sub foot">Seven platform-wide aggregates; the eighth is a 318-posting sample. Jobs, skills, salaries and
  outcomes are real hirist data; company, institute and person names are fictional, as returned. Only real names:
  jobtruth's four Lever boards.</p>
  <div class="findings">{''.join(finding_html(i, *f) for i, f in enumerate(FINDINGS))}
  </div>
  <h3 class="track">Every board shows listings, none shows outcomes <span>Track 2 &middot; Reddit threads and Google research, every claim linked</span></h3>
  {market_html()}
  <p class="sub"><b>Told, not measured:</b> hirist's product head says other platforms scrape listings off the web, so
  they are not always real openings. His claim, not our finding.</p>

  <h3 class="track" id="friends">Eleven people, one clear pick <span>Track 3 &middot; survey of eleven, one form, quoted as written</span></h3>
  <p class="sub">One question: which would you use, pick up to three. Eleven answered; two ticked four.</p>
  <div class="survey">{survey_html()}
  </div>
  <p class="sub">Only Test Me On The Real Job got more than half; two got nothing. Free text asked for help after the rejection, not before applying.</p>
  <div class="quotes">{quotes_html()}
  </div>
  <p class="sub">Not built: feedback after a rejection. The employer holds the only evidence and has no reason to share it.</p>
  {apps_html()}

  <div class="sechead" id="builds"><span class="no">02</span><h2>Eight builds</h2></div>
  <p class="sub">Public under <a href="https://github.com/ByteTrooper">ByteTrooper</a>, MIT: a live page, offline tests, a README saying what is real and what is mocked.</p>
  <div class="list">{''.join(build_card(*b) for b in BUILDS)}
  </div>

  <h3 class="track">Two more, kept separate </h3>
  <div class="list">{''.join(build_card(*e) for e in EXTRA)}
  </div>

  <div class="sechead" id="static"><span class="no">03</span><h2>Six tools, LLM down</h2></div>
  <div class="lane static"><span class="chip">no key</span><b>No model, no API, no server.</b> Reads committed JSON; works with the LLM down, a key expired or wifi off.</div>

  <div class="runbar">
    <b>Run one:</b>
    <button class="btn small" id="run-calc" type="button">Pricing calculator, 0 to 1 years at 6.1 LPA</button>
    <button class="btn small ghost" id="run-test" type="button">Keyword test, a sample answer on the Selaverse posting</button>
  </div>

  <div class="tool">
    <h3>1. The junior pricing calculator</h3>
    <p class="hint">Your years and salary give the published band, the queue, your gap to the floor, and a line to say.</p>
    <div class="calc-row">
      <label>Years of experience
        <select id="yrs">{''.join(f'<option value="{b["label"]}">{b["label"]}</option>' for b in BANDS)}
        </select>
      </label>
      <label>The salary you are asking for, LPA
        <input id="cur" type="number" min="0" step="0.5" value="6.1" inputmode="decimal">
      </label>
    </div>
    <div class="calc-out" id="out"></div>
    <div class="meta">The floor is an average over 2,090 postings at this level, not this posting; check the posting you apply to. hirist MCP, 2026-12-19T09:57:38Z. Full table: <a href="{L}/labs/junior.html">pricing page</a>.</div>
  </div>

  <div class="tool">
    <h3>2. Test me on the real job</h3>
    <p class="hint">Eight real postings; questions from each one's own lines, scored on its words. A keyword floor,
    not hirist's filter, which hirist says does more than match words.</p>
    <label>Posting
      <select id="job"></select>
    </label>
    <div class="meta" id="meta"></div>
    <div id="qs"></div>
    <div class="calc-row" style="margin-top:14px">
      <button class="btn" id="score" type="button">Score my answers against this posting</button>
    </div>
    <div class="calc-out" id="tout"></div>
    <div class="meta">get_job, 2026-12-19T09:30:44Z. Questions by rules in <code>tools/questions.py</code>, no model.</div>
  </div>

  <div class="grid4">{''.join(static_card(*s) for s in STATIC_LINKS)}
  </div>

  <div class="sechead" id="live"><span class="no">04</span><h2>The same posting, spoken</h2></div>
  <div class="lane live"><span class="chip">uses a key</span><b>The only thing made with a key.</b> ElevenLabs clips, committed: no call out, they play whether the key
  works or not. No key in page, repo or commit. Visitor-typed lines would need a capped proxy; not built.</div>

  <div class="tool">
    <h3>3. The posting, spoken in Hindi, Tamil and Kannada</h3>
    <p class="hint">Band vs ask, read aloud. Postings are English-only; a Tamil reader without English cannot use them.</p>
    <div class="audio-grid">
      <div class="audio-cell"><div class="lang">Hindi</div>
        <audio controls preload="auto" src="audio/spoken-hub-hi.mp3"></audio>
        <div class="line">Transcribed back twice, identical: 0.99; 10 to 16.9 lakh vs an average ask of 6.1.</div></div>
      <div class="audio-cell"><div class="lang">Tamil</div>
        <audio controls preload="auto" src="audio/spoken-hub-ta.mp3"></audio>
        <div class="line">Transcribed back twice, identical: 1.00; both figures intact.</div></div>
      <div class="audio-cell"><div class="lang">Kannada</div>
        <audio controls preload="auto" src="audio/spoken-hub-kn.mp3"></audio>
        <div class="line">Transcribed back twice, identical: 1.00. Says 16 lakh 90 thousand and 6 lakh 10 thousand: 16.9 and 6.1, the Kannada way.</div></div>
    </div>
    <p class="hint" style="margin-top:12px">Telugu dropped: its figures failed the check. A Telugu speaker recording it beats a machine reading it wrong.</p>
    <p class="hint">Short lines survive; summaries do not. <a href="https://bytetrooper.github.io/sixtysecond-voice/spoken.html">Spoken
    postings</a>: three postings, five languages, 9 of 14 clips pass; Telugu and Kannada marked unverified with
    reasons. Failures are in figures and verbs, not language detection.</p>
    <div class="meta">ElevenLabs, 19 December 2026, committed with the page. An earlier four-clip set was pulled after
    the same check: Telugu figures mangled, Kannada pay not matching its caption.</div>
  </div>

  <footer>
    Built 19 December 2026, hirist techground hackathon. Each repo MIT. hirist data is real; names in it are fictional.
    <br>Harshith C, <a href="https://github.com/ByteTrooper">@ByteTrooper</a>.
    <br><a href="{L}/labs/">labs</a> &middot; <a href="https://github.com/ByteTrooper/builds">this site's source</a>
  </footer>
</div>
<script>
(function () {{
  var BANDS = {json.dumps(BANDS)};
  var POSTINGS = {json.dumps(POSTINGS)};
  var yrs = document.getElementById('yrs');
  var cur = document.getElementById('cur');
  var out = document.getElementById('out');
  function money(v) {{ return (Math.round(v * 10) / 10).toFixed(1); }}
  function render() {{
    var b = BANDS.filter(function (x) {{ return x.label === yrs.value; }})[0];
    var raw = (cur.value || '').trim();
    var you = Number(raw);
    if (raw === '' || !isFinite(you) || you < 0) {{
      out.innerHTML = '<div class="say invalid">Type the salary you are asking for as a number of LPA, 0 or more.' +
        ' Nothing below is calculated from a value that is not a number. At ' + b.label + ' years the postings publish ' +
        b.floor_lpa + ' to ' + b.top_lpa + ' LPA.</div>';
      return;
    }}
    var ask = Math.min(b.top_lpa, Math.max(b.floor_lpa, Math.round(you * 1.15 * 10) / 10));
    var sentence = 'I am at ' + money(you) + ' LPA on ' + b.label + ' years. The postings at this level publish a floor of ' +
      b.floor_lpa + ' LPA and a top of ' + b.top_lpa + '. I am asking for ' + money(ask) + ', which is inside the band you already published.';
    var side = you < b.floor_lpa ? 'below' : (you > b.floor_lpa ? 'above' : 'at');
    var gap = you < b.floor_lpa ? money(b.floor_lpa - you) : money(you - b.floor_lpa);
    var gapClass = you < b.floor_lpa ? 'bad' : 'mid';
    var gapLabel = side === 'at' ? 'LPA exactly at the floor you are currently at'
      : 'LPA ' + side + ' the floor you are currently at';
    out.innerHTML =
      '<div class="calc-grid">' +
      '<div class="cell"><div class="n">' + b.floor_lpa + ' to ' + b.top_lpa + '</div><div class="l">published band at ' + b.label + ' years, LPA</div></div>' +
      '<div class="cell"><div class="n">' + b.candidates_per_posting + '</div><div class="l">candidates per posting at this level</div></div>' +
      '<div class="cell"><div class="n">' + b.avg_apps + '</div><div class="l">applications on an average posting here</div></div>' +
      '<div class="cell"><div class="n ' + gapClass + '">' + gap + '</div><div class="l">' + gapLabel + '</div></div>' +
      '</div>' +
      '<div class="say"><b>Say this:</b> ' + sentence + '</div>';
  }}
  yrs.addEventListener('change', render);
  cur.addEventListener('input', render);
  render();

  var job = document.getElementById('job');
  var meta = document.getElementById('meta');
  var qs = document.getElementById('qs');
  var tout = document.getElementById('tout');
  POSTINGS.forEach(function (p, i) {{
    var o = document.createElement('option');
    o.value = i; o.textContent = p.title + ' / ' + p.company;
    job.appendChild(o);
  }});
  function esc(s) {{ return String(s).replace(/[&<>"]/g, function (c) {{ return ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}})[c]; }}); }}
  function renderQ() {{
    var p = POSTINGS[job.value];
    var band = (p.band_lpa && p.band_lpa[0] != null) ? (p.band_lpa[0] + ' to ' + p.band_lpa[1] + ' LPA') : 'no band published';
    meta.textContent = 'real posting, ' + p.applied.toLocaleString() + ' applications, ' + band + ' / this posting names: ' + p.tokens.join(', ');
    qs.innerHTML = p.questions.map(function (q, i) {{
      return '<div class="q"><div class="qh">' + (i + 1) + '. ' + esc(q.question) + '</div>' +
        '<div class="listen">from the posting: ' + esc(q.jd_line.slice(0, 180)) + ' / listen for: ' + esc(q.listen_for) + '</div>' +
        '<textarea class="ans" rows="2" placeholder="Answer in your own words. A number and a result count for more than a long answer."></textarea></div>';
    }}).join('');
    tout.innerHTML = '';
  }}
  function score() {{
    var p = POSTINGS[job.value];
    var text = Array.prototype.slice.call(document.querySelectorAll('.ans')).map(function (t) {{ return t.value; }}).join(' ').toLowerCase();
    var clean = ' ' + text.replace(/[^a-z0-9]+/g, ' ').replace(/\\s+/g, ' ').trim() + ' ';
    var hit = p.tokens.filter(function (t) {{ return clean.indexOf(' ' + t + ' ') !== -1; }});
    var missing = p.tokens.filter(function (t) {{ return hit.indexOf(t) === -1; }});
    var words = text.trim() ? text.trim().split(/\\s+/).length : 0;
    var hasNumber = /\\d/.test(text);
    var hasResult = /(reduced|cut|improved|increased|shipped|saved|from \\d|to \\d|%|percent|seconds|ms|latency)/.test(text);
    var coverage = p.tokens.length ? hit.length / p.tokens.length : 0;
    var s = Math.round(60 * coverage + (hasNumber ? 20 : 0) + (hasResult ? 20 : 0));
    var verdict = s >= 75 ? 'strong for this posting'
      : s >= 45 ? 'partly answers this posting'
      : s >= 25 ? 'names part of what this posting asks for, and leaves most of it unanswered'
      : 'does not answer this posting yet';
    tout.innerHTML = '<div class="calc-grid">' +
      '<div class="cell"><div class="n ' + (s >= 75 ? 'mid' : s >= 45 ? '' : 'bad') + '">' + s + '</div><div class="l">out of 100 against this posting</div></div>' +
      '<div class="cell"><div class="n">' + hit.length + ' of ' + p.tokens.length + '</div><div class="l">requirement words you named</div></div>' +
      '<div class="cell"><div class="n ' + (hasNumber ? 'mid' : 'bad') + '">' + (hasNumber ? 'yes' : 'no') + '</div><div class="l">gave a number</div></div>' +
      '<div class="cell"><div class="n ' + (hasResult ? 'mid' : 'bad') + '">' + (hasResult ? 'yes' : 'no') + '</div><div class="l">named a result</div></div>' +
      '</div>' +
      '<div class="say"><b>' + verdict + '.</b> ' + words + ' words.' +
      (missing.length ? ' You never mentioned: <b>' + missing.join(', ') + '</b>. Those are the words this posting uses, so say them or say why they do not apply to you.' : ' You named every requirement this posting uses.') +
      '</div>' +
      '<div class="meta" style="margin-top:8px">A keyword check, not a judgement: it cannot tell a good answer from a well worded empty one. It can tell you what this posting asks for that you did not say.</div>';
  }}
  job.addEventListener('change', renderQ);
  document.getElementById('score').addEventListener('click', score);
  renderQ();

  var touched = false;
  yrs.addEventListener('change', function () {{ touched = true; }});
  cur.addEventListener('input', function () {{ touched = true; }});
  var runCalc = document.getElementById('run-calc');
  if (runCalc) runCalc.addEventListener('click', function () {{
    if (!touched) {{ yrs.value = '0 to 1'; cur.value = '6.1'; }}
    render();
    out.scrollIntoView({{ block: 'center', behavior: 'smooth' }});
  }});
  var runTest = document.getElementById('run-test');
  if (runTest) runTest.addEventListener('click', function () {{
    job.value = 0; renderQ();
    var boxes = document.querySelectorAll('.ans');
    if (boxes[0]) boxes[0].value = 'I cut retrieval latency from 2.1s to 0.87s on a postgres query, with sql indexes and a before and after measurement.';
    if (boxes[1]) boxes[1].value = 'I wrote a group by over the applications table, filtered on status, and found 12,575 postings nobody has applied to.';
    score();
    tout.scrollIntoView({{ block: 'center', behavior: 'smooth' }});
  }});

}})();

</script>
<script>
(function () {{
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.add('js-motion');

  // The three headline figures are never animated: a card or link preview screenshot must not catch them mid-count.
  var nums = [].slice.call(document.querySelectorAll('.finding .num'));
  var charts = [].slice.call(document.querySelectorAll('.chart svg, .chartcard svg'));
  var secs = [].slice.call(document.querySelectorAll('.sec, .sechead'));

  function fmtFor(el) {{
    var raw = el.getAttribute('data-count') || el.textContent.trim();
    var m = raw.match(/^([^0-9]*)([0-9][0-9,]*(?:\.[0-9]+)?)(.*)$/);
    if (!m) return null;
    var dec = (m[2].split('.')[1] || '').length;
    var target = parseFloat(m[2].replace(/,/g, ''));
    var comma = m[2].indexOf(',') > -1;
    return {{ target: target, dec: dec, comma: comma, pre: m[1], suf: m[3], raw: raw }};
  }}
  function fmt(v, f) {{
    var s = v.toFixed(f.dec);
    if (f.comma) s = Number(s).toLocaleString('en-US', {{minimumFractionDigits: f.dec, maximumFractionDigits: f.dec}});
    return f.pre + s + f.suf;
  }}
  function countUp(el) {{
    var f = fmtFor(el);
    if (!f || el.dataset.counted) return;
    el.dataset.counted = '1';
    if (reduce) {{ el.textContent = f.raw; return; }}
    var t0 = null, dur = 600;
    setTimeout(function () {{ el.textContent = f.raw; }}, 700);
    function step(t) {{
      if (t0 === null) t0 = t;
      var p = Math.min(1, (t - t0) / dur);
      el.textContent = fmt(f.target * (1 - Math.pow(1 - p, 3)), f);
      if (p < 1) requestAnimationFrame(step); else el.textContent = f.raw;
    }}
    el.textContent = fmt(0, f);
    requestAnimationFrame(step);
  }}

  charts.forEach(function (svg) {{
    svg.classList.add('grow');
    [].forEach.call(svg.querySelectorAll('rect'), function (r, i) {{
      r.style.transitionDelay = (i * 18) + 'ms';
    }});
  }});
  secs.forEach(function (sec, i) {{ sec.classList.add('reveal'); }});

  function settleAll() {{
    charts.forEach(function (c) {{ c.classList.add('in'); }});
    secs.forEach(function (s) {{ s.classList.add('in'); }});
    nums.forEach(function (n) {{ var f = fmtFor(n); if (f && !n.dataset.counted) n.textContent = f.raw; }});
  }}

  if (reduce) {{ settleAll(); nums.forEach(function (n) {{ n.dataset.counted = '1'; }}); }}
  else if ('IntersectionObserver' in window) {{
    var io = new IntersectionObserver(function (entries) {{
      entries.forEach(function (en) {{
        if (!en.isIntersecting) return;
        var el = en.target;
        if (el.classList.contains('grow') || el.classList.contains('reveal')) el.classList.add('in');
        else countUp(el);
        io.unobserve(el);
      }});
    }}, {{ threshold: 0.15, rootMargin: '0px 0px -30px 0px' }});
    nums.forEach(function (n) {{ io.observe(n); }});
    charts.forEach(function (c) {{ io.observe(c); }});
    secs.forEach(function (s) {{ io.observe(s); }});
    setTimeout(settleAll, 2500);
  }} else {{ settleAll(); }}

  function bump(el) {{
    if (!el || reduce) return;
    el.classList.remove('flash');
    void el.offsetWidth;
    el.classList.add('flash');
  }}
  ['out', 'tout'].forEach(function (id) {{
    var el = document.getElementById(id);
    if (!el) return;
    new MutationObserver(function () {{ bump(el); }}).observe(el, {{ childList: true, subtree: true }});
  }});
  var calcBtn = document.getElementById('run-calc');
  if (calcBtn) calcBtn.addEventListener('click', function () {{ bump(document.getElementById('out')); }});
  var testBtn = document.getElementById('run-test');
  if (testBtn) testBtn.addEventListener('click', function () {{ bump(document.getElementById('tout')); }});

  // nav: mark the section you are in, so the top bar tells you where you are
  var links = [].slice.call(document.querySelectorAll('.snav a[href^="#"]'));
  var marks = links.map(function (a) {{ return document.querySelector(a.getAttribute('href')); }});
  function markNav() {{
    var at = 0;
    marks.forEach(function (m, i) {{ if (m && m.getBoundingClientRect().top <= 140) at = i; }});
    links.forEach(function (a, i) {{
      var here = i === at;
      a.classList.toggle('on', here);
      if (here) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
    }});
  }}
  window.addEventListener('scroll', markNav, {{ passive: true }});
  window.addEventListener('hashchange', markNav);
  markNav();
}})();
</script>
</body>
</html>
"""

(ROOT / "index.html").write_text(HTML)
print("wrote", ROOT / "index.html", len(HTML), "bytes")
