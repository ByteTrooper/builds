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
        "of the 5,472 companies that received applications, 3,756 never shortlisted anyone",
        "4,424 shortlisted fewer than one percent, and the 3,756 above never moved one person at all. Read the bands, "
        "not the headline: 80.2% of the 1,823 companies that took 50 to 99 applications shortlisted nobody, against "
        "27.8% of the 36 that took 2,000 or more. Volume here tracks the kind of employer, not the quality of the "
        "queue, and the threshold behind each band is in the query.",
        "run_sql, companies grouped by application volume, committed in replyodds/fixtures/hirist.json under company_shortlists, pulled 2026-12-19T09:48:09Z",
        f"{L}/replyodds/",
        "see the card on replyodds",
    ),
    (
        "4",
        "is the median number of applications an active posting receives. Over the same 95,715 active postings the "
        "mean is 11.65, the 90th percentile is 25 and the 99th is 116",
        "The mean is three times the median because the distribution is a long tail: the 2,376 application posting "
        "everyone quotes sits above 99.98% of the market. Quote the median and the mean together or the picture is "
        "wrong, and do not quote an average alone.",
        "run_sql over 95,715 active postings, percentile offsets and a CASE bucket group by, pulled 2026-12-19",
        f"{L}/replyodds/",
        "the distribution on replyodds",
    ),
    (
        "14.42",
        "candidates for every posting asking for a year of experience or less: 2,205 postings against 31,789 "
        "candidates",
        "Those 2,205 postings average 98.4 applications each and publish a floor of 10.0 LPA, while the average "
        "candidate in that band asks 6.1. A separate file reports a mean of 96.5 applications, but that mean is over "
        "the 2,090 postings that disclose a band, so the two are not interchangeable and this page uses the 2,205 "
        "figure. 2,090 of the 2,205 postings at this level publish a band, so the floor and the top are computed over "
        "those 2,090 and not over all 2,205. Expected CTC is self reported, so read 6.1 as what candidates say, not as "
        "what they are offered. At "
        "9 or more years the gap is 0.1 LPA, which is why this is a junior problem and not a market problem.",
        "run_sql, postings and candidates grouped by experience band, pulled 2026-12-19T09:57:38Z",
        f"{L}/labs/junior.html",
        "the whole table on the pricing page",
    ),
    (
        "96.6%",
        "of active postings publish a salary band",
        "So this is not a pay transparency problem. The band is on the posting, and the average junior still asks "
        "3.9 lakh below its floor. Do not use this data to claim hirist hides pay, because it does not.",
        "run_sql, disclosed min and max salary over 95,715 active postings, pulled 2026-12-19",
        f"{L}/jobtruth/",
        "jobtruth builds bands for the postings that do not",
    ),
    (
        "12,575",
        "active postings have never received a single application, and 8,337 of those have been live for more than a "
        "year",
        "An empty posting is a posting nobody opened, which is not the same as a posting that would read you. The "
        "ghost check sorts them by fit; it does not promise an answer.",
        "run_sql, active postings with applications_count = 0, bucketed by age, pulled 2026-12-19",
        f"{L}/labs/ghost.html",
        "the ghost check",
    ),
    (
        "0.93% to 19.39%",
        "is how far the shortlist rate rises between postings taking 1 to 50 applications and postings taking 1,000 "
        "or more",
        "Volume is probably standing in for employer type. The 1,000 plus postings are mass hiring funnels where "
        "shortlisting is a screening step, not a choice between people. This is a correlation to show, not advice to "
        "apply only to the busiest posting.",
        "run_sql, applications joined to jobs and bucketed on applications_count, 1,413,004 rows, pulled 2026-12-19",
        f"{L}/replyodds/",
        "the funnel on replyodds",
    ),
    (
        "24 of 318",
        "postings in Bangalore for a python or backend java role mention a notice period at all",
        "318 postings in one role in one city is a sample, not the platform. It is on the site because the honest size "
        "of a finding is part of the finding, and because the same file carries the platform totals next to it.",
        "search_jobs then get_job per posting, with run_sql for the platform totals, pulled 2026-12-19T10:05:40Z",
        f"{L}/labs/notice.html",
        "the notice filter, labelled evidence",
    ),
    (
        "5.75% vs 0.53%",
        "is the shortlist rate in Pune against Chennai. Bengaluru, where most of the applications are, sits at 1.71%",
        "Shortlist rates vary by an order of magnitude across cities, and that is mostly which employers hire there, "
        "not the candidate. Supply is lopsided in the same direction: Delhi has 1,218 active jobs for 19,577 "
        "candidates who want it, while Bengaluru has 31,942 jobs for 49,694 candidates and carries 543,149 of the "
        "1,413,004 applications. This is a correlation with employer mix, not a claim that a city changes your odds.",
        "run_sql, applications to jobs to cities, HAVING more than 20,000 applications, pulled 2026-12-19",
        f"{L}/replyodds/",
        "replyodds",
    ),
]

BUILDS = [
    (
        "Apply Window",
        "https://bytetrooper.github.io/applywindow/",
        "https://github.com/ByteTrooper/applywindow",
        "The live half: one page, six panels, every number computed live from the hirist MCP with the visitor's own key. "
        "Five jobs to apply to today and the ones to skip, your edge against the real applicants, the ghost index, a "
        "career GPS, a skill radar and a remote-edge panel. No backend, no model, key stays in the tab.",
    ),
    (
        "replyodds",
        f"{L}/replyodds/",
        "https://github.com/ByteTrooper/replyodds",
        "What actually happens after you apply, measured across all 1,413,004 applications on hirist: 81.8% have had "
        "no recruiter action since they were made, 18.2% got one, and 1.6% were shortlisted. Over the last twelve "
        "months the never-opened share is higher, 85.6% of 779,569 applications, because a recent application has had "
        "less time to be read. Of the 692 companies that took 300 or more applications in those twelve months, 91 "
        "opened none of them, and at 500 or more it is 293 companies and 19. The exact counts move by one or two with "
        "the edge of the twelve-month window. Plus the jobs with the most applicants, each with its own funnel, and the pay band "
        "against what candidates ask.",
    ),
    (
        "hireproof",
        f"{L}/hireproof/",
        "https://github.com/ByteTrooper/hireproof",
        "A candidate profile built from artifacts a reader can open. Every claim is marked verified, unverified or "
        "contradicted, and the contradicted one is the demo: a claim of TypeScript as a primary language against a "
        "public record that is 0.1% TypeScript.",
    ),
    (
        "rejectme",
        f"{L}/rejectme/",
        "https://github.com/ByteTrooper/rejectme",
        "The reasons you would be rejected, before you apply. Nine deterministic rules over a posting and a resume, "
        "each reason carrying the exact line from the posting that causes it and the smallest fix that removes it.",
    ),
    (
        "sixtysecond",
        f"{L}/sixtysecond/",
        "https://github.com/ByteTrooper/sixtysecond",
        "A 60 second voice screen: three questions generated from the role, five scored criteria including pace and "
        "structure, and a recruiter card with a verdict and the one answer that decided it.",
    ),
    (
        "jobtruth",
        f"{L}/jobtruth/",
        "https://github.com/ByteTrooper/jobtruth",
        "The market behind the posting: a salary band inferred from comparable postings that do publish one, whether "
        "the job is actually still open, and the postings whose title asks for more than their requirements do. Every "
        "band shows its evidence and says it is an inference. Its four Lever boards are the only real company names we "
        "hold; everything else in our data is fictional.",
    ),
]

EXTRA = [
    (
        "sixtysecond voice",
        f"{L}/sixtysecond-voice/",
        "https://github.com/ByteTrooper/sixtysecond-voice",
        "The voice screen scored from a real recording, with every score linked to the second of audio that caused it, "
        "and a noise table showing the transcript still survives a busy cafe. This is the ElevenLabs prize entry.",
    ),
    (
        "labs",
        f"{L}/labs/",
        "https://github.com/ByteTrooper/labs",
        "Eight smaller ideas, each on one screen: the junior pricing page, test me on the real job, who actually "
        "answers, the ghost check, the one line fix, fit without the title, the counter offer card, and the notice "
        "filter kept as evidence.",
    ),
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
    (
        "Who actually answers",
        f"{L}/labs/answers.html",
        "Every company with 50 or more applications, ranked by the share it shortlisted. Look a company up before you "
        "spend an evening on its form. Names here are fictional, as they are in the source data.",
    ),
    (
        "The notice period filter",
        f"{L}/labs/notice.html",
        "What 318 real postings say about notice, and how few say anything. Labelled as evidence, not a product, "
        "because 24 of 318 is a small finding.",
    ),
    (
        "The counter offer card",
        f"{L}/labs/counter.html",
        "What a counter offer is worth against the published band for your years, in one screen.",
    ),
    (
        "The ghost check",
        f"{L}/labs/ghost.html",
        "Postings that nobody ever opened, sorted so the ones worth a shot come first. 12,575 active postings have "
        "zero applications.",
    ),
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


def svg_funnel(steps, w=640, rowh=56, labelw=0):
    mx = steps[0][1]
    h = rowh * len(steps) + 6
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="{h}" role="img">']
    for i, (lab, v, note) in enumerate(steps):
        y = i * rowh + 4
        bw = max(24, round((w - 210) * (v / mx)))
        out.append(f'<rect x="0" y="{y}" width="{bw}" height="26" rx="4" class="svg-bar" opacity="{1 - i*0.12:.2f}"/>')
        out.append(f'<text x="{bw+10}" y="{y+11}" class="svg-val">{v}</text>')
        out.append(f'<text x="{bw+10}" y="{y+24}" class="svg-lab">{esc(lab)}</text>')
        if note:
            out.append(f'<text x="{w-4}" y="{y+17}" text-anchor="end" class="svg-lab">{esc(note)}</text>')
    out.append("</svg>")
    return "".join(out)


CHART_VOLUME = svg_bars([("1 to 50 applications", 0.93), ("51 to 200", 1.14),
                         ("201 to 1,000", 2.82), ("1,000 or more", 19.39)], unit="%",
                        fmt=lambda v: f"{v:g}%")
CHART_DIST = svg_bars([("median", 4), ("mean", 11.65), ("90th percentile", 25),
                       ("99th percentile", 116)], unit=" apps", fmt=lambda v: f"{v:g}")
CHART_BANDS = svg_pairs([("0 to 1", 10.0, 6.1), ("2 to 3", 12.7, 9.5), ("4 to 5", 16.6, 13.7),
                         ("6 to 8", 23.1, 20.5), ("9 or more", 35.1, 35.0)])
CHART_QUEUE = svg_bars([("0 to 1 yrs", 14.42), ("2 to 3", 1.24), ("4 to 5", 0.59),
                        ("6 to 8", 0.39), ("9 or more", 1.08)], fmt=lambda v: f"{v:g}")

CHART_FOR = {1: CHART_DIST, 2: CHART_QUEUE, 3: CHART_BANDS, 5: CHART_VOLUME}

MARKET = [
    ("Applicants per open role in India have more than doubled since early 2022, according to LinkedIn research, "
     "while 84% of Indian professionals say they feel unprepared to look for a new job in 2026.",
     "https://www.peoplematters.in/news/recruiting-and-onboarding/applicants-per-job-double-in-india-intensifying-job-search-pressure-linkedin-47949",
     "People Matters, 8 January 2026, on LinkedIn's research"),
    ("63% of candidates say they are left in the dark after interviews, and 61% report being ghosted after an "
     "interview at some point, across 2,200 job seekers in the US, UK and Ireland.",
     "https://www.prnewswire.com/news-releases/only-7-of-candidates-say-the-job-market-favors-them-amidst-challenges-of-ageism-ai-cheating-and-ghosting-302507370.html",
     "Greenhouse 2025 Workforce and Hiring Report, 17 July 2025"),
    ("Every board shows listings. None of them shows what happened after someone applied, which is the number a "
     "candidate actually needs, and which hirist holds in its own database.",
     "",
     "our own reading of Naukri, LinkedIn, Indeed and Wellfound, and the reason we built on hirist"),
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
    funnel = svg_funnel([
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
  <h3 class="track" id="mine">One candidate, sixteen days, 677 applications <span>Track 4, the candidate. Method: his own mail and portal notifications.</span></h3>
  <p class="sub">{APPS["headline"]}</p>
  <div class="chart">{funnel}</div>
  <p class="sub">{APPS["method"]}</p>
  <div class="calc-grid">{cells}</div>
  <p class="sub" style="margin-top:14px">Of the {APPS["rejections"]["total"]} rejections, {ch[0]["count"]} came as
  employer mail and {ch[1]["count"]} only through LinkedIn notifications. By the system that sent them: {", ".join(f'{x["system"]} {x["count"]}' for x in sy)}.</p>
  <p class="sub">The {APPS["steps"]["total"]} real next steps are named by stage only: {stages}. The other
  {APPS["steps"]["ended_or_waiting"]} have ended or are waiting on him.</p>
  <h4 class="sub2">Where they went</h4>
  <div class="chart">{portal_bars}</div>
  <table><thead><tr><th>portal</th><th>applications</th><th>any outcome</th></tr></thead><tbody>{prow}</tbody></table>
  <h4 class="sub2">The rest of the work</h4>
  {counters}
  <h4 class="sub2">The caveats, next to the numbers</h4>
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
      <div class="row"><a class="name" href="{href}">{name}</a><span class="tag">live</span></div>
      <p>{text}</p>
      <div class="links"><a href="{href}">open the demo</a> &nbsp;/&nbsp; <a href="{source}">source</a></div>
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
<title>Builds | Harshith C</title>
<meta property="og:title" content="A fresher asks 6.1 LPA. The postings that want them publish a floor of 10.">
<meta property="og:description" content="Every finding we pulled out of the hirist platform in one afternoon, every build we made from it, and six tools that need no key at all.">
<meta property="og:url" content="{L}/builds/">
<meta name="twitter:card" content="summary">
<meta name="description" content="The hiring problem, measured: 1,413,004 real applications, 95,715 postings, and the tools built on them. No key needed for the tools.">
<style>
  :root {{ --bg:#08090b; --panel:#0e1116; --panel-2:#131820; --line:#1d232d; --text:#eef2f6;
          --muted:#a7b1bd; --accent:#4c8dff; --green:#3fb950; --amber:#d29922; }}
  * {{ box-sizing: border-box; }}
  html {{ scroll-behavior: smooth; }}
  body {{ margin:0; background:var(--bg); color:var(--text);
         font:1rem/1.65 ui-sans-serif,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
         -webkit-font-smoothing:antialiased; }}
  .wrap {{ max-width:960px; margin:0 auto; padding:72px 24px 130px; }}

  /* sticky section nav */
  .snav {{ position:sticky; top:0; z-index:20; display:flex; gap:22px; padding:12px 0 11px;
          background:rgba(8,9,11,.86); backdrop-filter:blur(10px); border-bottom:1px solid var(--line);
          font:600 .72rem/1 ui-monospace,Menlo,monospace; letter-spacing:.13em; text-transform:uppercase; }}
  .snav a {{ color:#7d8899; text-decoration:none; }}
  .snav a:hover {{ color:var(--text); }}
  .snav .brand {{ color:var(--text); margin-right:auto; letter-spacing:.16em; }}

  .eyebrow {{ font:600 .72rem/1 ui-monospace,Menlo,monospace; letter-spacing:.18em; text-transform:uppercase;
             color:var(--accent); }}
  h1 {{ font-size:clamp(2.2rem,5.4vw,3.4rem); line-height:1.04; letter-spacing:-.03em; margin:18px 0 0; }}
  h2 {{ font-size:clamp(1.55rem,3.2vw,2.4rem); line-height:1.12; letter-spacing:-.022em; margin:0; }}
  h3 {{ font-size:1.15rem; line-height:1.3; letter-spacing:-.01em; margin:0 0 6px; }}

  /* hero figures */
  .figs {{ display:flex; align-items:flex-end; gap:clamp(18px,5vw,56px); flex-wrap:wrap; margin:34px 0 6px; }}
  .fig .n {{ font:800 clamp(2.6rem,8vw,4rem)/.92 ui-monospace,Menlo,monospace; letter-spacing:-.045em; }}
  .fig .l {{ margin-top:10px; font:600 .72rem/1.35 ui-monospace,Menlo,monospace; letter-spacing:.1em;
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
  .chart {{ margin:20px 0 6px; max-width:720px; }}
  .svg-lab {{ fill:#8b96a5; font:13px ui-monospace,Menlo,monospace; }}
  .svg-val {{ fill:#f2f6fa; font:700 13px ui-monospace,Menlo,monospace; }}
  .svg-bar {{ fill:var(--accent); }}
  .svg-bar2 {{ fill:#2f3945; }}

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
          background:#0d2317; color:var(--green); font-size:.62rem; letter-spacing:.09em; text-transform:uppercase; }}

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
  .lane.static .chip {{ background:#0f2a1a; color:var(--green); }}
  .lane.live .chip {{ background:#2a2109; color:var(--amber); }}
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
  .reveal {{ opacity:0; transform:translateY(8px); transition:opacity .15s ease, transform .15s ease; }}
  .reveal.in {{ opacity:1; transform:none; }}
  @media (prefers-reduced-motion: reduce) {{ .reveal {{ opacity:1; transform:none; transition:none; }}
    html {{ scroll-behavior:auto; }} }}

  @media (max-width:700px) {{
    .wrap {{ padding:44px 18px 80px; }}
    .snav {{ display:none; }}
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
</style>
</head>
<body>
<div class="wrap">
  <nav class="snav">
    <span class="brand">Builds</span>
    <a href="#research">Research</a>
    <a href="#static">Tools</a>
    <a href="#builds">Builds</a>
    <a href="#live">Spoken</a>
  </nav>
  <div class="eyebrow">hirist techground &middot; 19 December 2026</div>
  <h1>The fresher number nobody is asking for.</h1>
  <div class="figs">
    <div class="fig"><div class="n">6.1</div><div class="l">lakh a year, what a fresher asks</div></div>
    <div class="fig gap"><div class="n">3.9</div><div class="l">lakh a year left on the table</div></div>
    <div class="fig"><div class="n">10.0</div><div class="l">lakh, the floor the postings publish</div></div>
  </div>
  <p class="lead">On hirist, candidates with under a year of experience ask 6.1 LPA. The postings that want them publish
  a floor of 10.0. That gap is 3.9 lakh a year, and it is widest at the bottom.</p>
  <p class="sub">Four tracks of research, eight tools, nine public repos. Two of the tools run in this page with one
  click and no key.</p>
  <div class="cta">
    <a class="btn" href="https://bytetrooper.github.io/applywindow/">Open Apply Window, the live half</a>
    <a class="btn ghost" href="{L}/labs/junior.html">The pricing page</a>
    <a class="btn ghost" href="#research">The research</a>
    <a class="btn ghost" href="#static">The no-key tools</a>
    <a class="btn ghost" href="#live">The keyed tools</a>
  </div>
  <div class="band live-half" style="border-color:#2b4a6f;background:#0e1a2b">
    <b>Apply Window is the live half.</b> One page, six panels, and every number on it computed live from the hirist
    MCP with the visitor's own key: five jobs to apply to today and the ones to skip, your edge against the real
    applicants on a job, the ghost index of employers that never open an application, a career GPS, a skill radar and a
    remote-edge panel. No backend and no model: the page calls the MCP straight from the browser and the key stays in
    that tab. Everything below is the offline half, and it still works when the MCP is down.
    <a href="https://bytetrooper.github.io/applywindow/" style="color:#9cc7ff">open Apply Window</a>
  </div>

  <div class="band">
    <b>Built to survive 6pm.</b> No model call in any of the six no-key tools, no server, no key. Every number came
    from the hirist MCP through a script run locally, was saved as JSON, and is rendered from that file. The key is not
    in this page, this repo or any commit. The one keyed tool plays audio committed next to the page, so it works whether
    the key does or not.
  </div>

  <section class="sec reveal" id="research">
  <div class="sechead"><span class="no">01</span><h2>The market is measurable, so we measured it</h2></div>
  <p class="lead" style="font-size:1.1rem">We scanned the platform, read the public market, asked eleven people he
  knows, and then watched what happened to his own 677 applications. No other team in the room has the fourth one.</p>
  <ul class="bullets">
    <li><b>Track 1, the platform.</b> 95,715 active postings, 1,413,004 applications and 100,000 candidate profiles,
    queried through the hirist MCP on 19 December 2026.</li>
    <li><b>Track 2, the market.</b> Public research on what boards show and what candidates say is missing, each claim
    linked to what we actually read.</li>
    <li><b>Track 3, the people.</b> Eleven answers from friends and classmates, which is eleven people and not a sample
    of anything larger.</li>
    <li><b>Track 4, the candidate.</b> His own sixteen days of applications, counted from his mail.</li>
  </ul>

  <h3 class="track">Nobody is shortlisting <span>Track 1, the platform. Method: run_sql and get_job over the hirist MCP, 19 December 2026.</span></h3>
  <p class="sub">Eight findings, each with its number, the caveat that belongs next to the number, and the query that
  produced it. Seven are platform-wide aggregates over 95,715 postings, 1,413,004 applications and 100,000 candidate
  profiles. The eighth is a 318-posting read and is labelled as a sample. <b>Jobs, skills, salaries and application
  outcomes are real hirist data. Company, institute and person names in that dataset are fictional</b> and are shown as
  they came back. The only real company names we hold are jobtruth's four Lever boards.</p>
  <div class="findings">{''.join(finding_html(i, *f) for i, f in enumerate(FINDINGS))}
  </div>
  <h3 class="track">Every board shows listings, none shows outcomes <span>Track 2, the market. Method: public reports we read today, each one linked.</span></h3>
  {market_html()}
  <p class="sub"><b>One thing we were told, not measured.</b> The hirist product head said
  today, in conversation, that other platforms pull job listings off the web rather than from employers, so the
  postings a candidate compares are not always real openings. That is his claim about the market, not one of our
  findings, and it is the reason a candidate-side tool belongs on hirist's own data.</p>

  <h3 class="track" id="friends">Eleven people, one clear pick <span>Track 3, the people. Method: one form, eleven answers, quoted as written.</span></h3>
  <p class="sub">He sent one question to friends and classmates: which of these would you actually use, pick up to three.
  Eleven answered. Two ticked four anyway, which is its own kind of answer.</p>
  <div class="survey">{survey_html()}
  </div>
  <p class="sub">Test Me On The Real Job is the only idea more than half of them picked, and two ideas got nothing at
  all. The free text is where the surprise is: what people asked for most was something after the rejection, not
  something before the application.</p>
  <div class="quotes">{quotes_html()}
  </div>
  <p class="sub">That is the one thing they asked for that we have not built: feedback after a rejection, in any form.
  It is also the hardest, because the employer holds the only evidence and has no reason to share it. Everything else
  on this page is what we could build without asking an employer for anything.</p>
  {apps_html()}

  <div class="sechead" id="builds"><span class="no">03</span><h2>Nine repos you can open right now</h2></div>
  <p class="sub">Each one is a public repo under <a href="https://github.com/ByteTrooper" style="color:var(--accent)">ByteTrooper</a>,
  MIT, with a live page, tests that run without a network, and a README that says plainly what is real and what is mocked.</p>
  <div class="list">{''.join(build_card(*b) for b in BUILDS)}
  </div>

  <h3 class="track">Two more, kept separate <span>the voice build and the labs</span></h3>
  <div class="list">{''.join(build_card(*e) for e in EXTRA)}
  </div>

  <div class="sechead" id="static"><span class="no">02</span><h2>Six tools you can run with the LLM down</h2></div>
  <div class="lane static"><span class="chip">no key</span><b>Nothing here calls out to anything.</b> No model, no API,
  no server: the page reads a JSON file that was committed with it. These work when the LLM is down, when a key
  expires, and when the wifi is off with the page already open. Two of them run right here.</div>

  <div class="runbar">
    <b>Run one now, no typing:</b>
    <button class="btn small" id="run-calc" type="button">Pricing calculator, 0 to 1 years at 6.1 LPA</button>
    <button class="btn small ghost" id="run-test" type="button">Keyword test, a sample answer on the Selaverse posting</button>
  </div>

  <div class="tool">
    <h3>1. The junior pricing calculator</h3>
    <p class="hint">Set your years and your salary. It gives you the published band for that level, the queue you are
    joining, how far under the floor you are, and the sentence to say on the call.</p>
    <div class="calc-row">
      <label>Years of experience
        <select id="yrs">{''.join(f'<option value="{b["label"]}">{b["label"]}</option>' for b in BANDS)}
        </select>
      </label>
      <label>Your current salary, LPA
        <input id="cur" type="number" min="0" step="0.5" value="6.1" inputmode="decimal">
      </label>
    </div>
    <div class="calc-out" id="out"></div>
    <div class="meta">Real hirist MCP data, pulled 2026-12-19T09:57:38Z. The full table, and who actually hires at each
    level, is on <a href="{L}/labs/junior.html" style="color:var(--accent)">the pricing page</a>.</div>
  </div>

  <div class="tool">
    <h3>2. Test me on the real job</h3>
    <p class="hint">Pick one of eight real postings. The questions come from that posting's own requirement lines, and
    the score is against the words that posting uses. It is a keyword check and the page says so: a keyword floor, not a
    model of hirist's filter. hirist says their own screening does more than match words, and we take them at their
    word. What this tells you is whether you have addressed what the posting explicitly asks for.</p>
    <label>Posting
      <select id="job"></select>
    </label>
    <div class="meta" id="meta"></div>
    <div id="qs"></div>
    <div class="calc-row" style="margin-top:14px">
      <button class="btn" id="score" type="button">Score my answers against this posting</button>
    </div>
    <div class="calc-out" id="tout"></div>
    <div class="meta">Postings and requirement lines pulled with get_job, 2026-12-19T09:30:44Z. Questions come from the
    posting's own lines through the rules in <code>tools/questions.py</code>; no model generates them.</div>
  </div>

  <div class="grid4">{''.join(static_card(*s) for s in STATIC_LINKS)}
  </div>

  <div class="sechead" id="live"><span class="no">04</span><h2>The same posting, spoken</h2></div>
  <div class="lane live"><span class="chip">uses a key</span><b>The one thing on this site made with an API key.</b>
  The clips were generated with ElevenLabs before the page shipped and are committed next to it, so nothing calls out
  when the page loads and they play whether the key works or not. The key is not in this page, this repo or any commit.
  If we ever let a visitor type a line and hear it, that path needs a proxy with a cap, and it is not here.</div>

  <div class="tool">
    <h3>3. The posting, spoken in Hindi, Tamil and Kannada</h3>
    <p class="hint">The same line, read out with ElevenLabs: what these postings publish against what candidates ask.
    Most of the board is English-only text, and a candidate who reads Tamil but not English cannot use a posting at
    all.</p>
    <div class="audio-grid">
      <div class="audio-cell"><div class="lang">Hindi</div>
        <audio controls preload="none" src="audio/spoken-hub-hi.mp3"></audio>
        <div class="line">Transcribed back twice, identical both runs: Hindi at 0.99, and it says 10 to 16.9 lakh against
        an average ask of 6.1.</div></div>
      <div class="audio-cell"><div class="lang">Tamil</div>
        <audio controls preload="none" src="audio/spoken-hub-ta.mp3"></audio>
        <div class="line">Transcribed back twice, identical both runs: Tamil at 1.00, same two figures intact.</div></div>
      <div class="audio-cell"><div class="lang">Kannada</div>
        <audio controls preload="none" src="audio/spoken-hub-kn.mp3"></audio>
        <div class="line">Transcribed back twice, identical both runs: Kannada at 1.00. The audio says 16 lakh 90 thousand
        and 6 lakh 10 thousand, which is 16.9 and 6.1 said the way Kannada says money.</div></div>
    </div>
    <p class="hint" style="margin-top:12px">Telugu was generated but its figures did not survive the check, so it is not
    here. A Telugu speaker recording the line would be better than a machine reading it wrong.</p>
    <p class="hint">The longer summaries do not hold up the same way. On
    <a href="https://bytetrooper.github.io/sixtysecond-voice/spoken.html" style="color:var(--accent)">sixtysecond voice:
    spoken postings</a>, three real postings across five languages, 9 of 14 clips pass the repeated check: English, Hindi
    and Tamil are clean, and the Telugu and Kannada clips stay on that page marked unverified with the reason on each
    one. That is the finding worth keeping: a short line survives machine reading in Indian languages, a summary-length
    passage does not, and the failures show up in the figures and the verbs rather than in language detection.</p>
    <div class="meta">Generated with ElevenLabs on 19 December 2026 and committed with this page, so they play whether
    the key works or not. No key is in this repo. An earlier set of four clips made for this card was pulled after the
    same check: the Telugu figures came back mangled and the Kannada one read out pay that did not match its caption.
    These three replaced them.</div>
  </div>

  <footer>
    Built on 19 December 2026 at the hirist techground hackathon, on the theme of replacing the PDF and the portal.
    Each repo is MIT. Jobs, skills, salaries and application outcomes are real hirist data; company, institute and
    person names in that dataset are fictional and are shown as they came back.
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
    var you = parseFloat(cur.value || '0');
    var ask = Math.round(b.floor_lpa + 1.5);
    var sentence = 'I am at ' + money(you) + ' LPA on ' + b.label + ' years. The postings at this level publish a floor of ' +
      b.floor_lpa + ' LPA and a top of ' + b.top_lpa + '. I am asking for ' + ask + ', which is inside the band you already published.';
    out.innerHTML =
      '<div class="calc-grid">' +
      '<div class="cell"><div class="n">' + b.floor_lpa + ' to ' + b.top_lpa + '</div><div class="l">published band at ' + b.label + ' years, LPA</div></div>' +
      '<div class="cell"><div class="n">' + b.candidates_per_posting + '</div><div class="l">candidates per posting at this level</div></div>' +
      '<div class="cell"><div class="n">' + b.avg_apps + '</div><div class="l">applications on an average posting here</div></div>' +
      '<div class="cell"><div class="n ' + (you < b.floor_lpa ? 'bad' : 'mid') + '">' + (you < b.floor_lpa ? money(b.floor_lpa - you) : '0.0') + '</div><div class="l">LPA below the floor you are currently at</div></div>' +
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
    var verdict = s >= 75 ? 'strong for this posting' : s >= 45 ? 'partly answers this posting' : 'does not answer this posting yet';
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

  var runCalc = document.getElementById('run-calc');
  if (runCalc) runCalc.addEventListener('click', function () {{
    yrs.value = '0 to 1'; cur.value = '6.1'; render();
    out.scrollIntoView({{ block: 'center', behavior: 'smooth' }});
  }});
  var runTest = document.getElementById('run-test');
  if (runTest) runTest.addEventListener('click', function () {{
    job.value = 0; renderQ();
    var boxes = document.querySelectorAll('.ans');
    if (boxes[0]) boxes[0].value = 'I cut retrieval latency from 2.1s to 0.87s on a postgres query, with sql indexes and a before and after measurement.';
    if (boxes[1]) boxes[1].value = 'I wrote a group by over the applications table, filtered on status, and found 12,575 postings nobody ever opened.';
    score();
    tout.scrollIntoView({{ block: 'center', behavior: 'smooth' }});
  }});

}})();

(function () {{
  var els = document.querySelectorAll('.sec, .findings, .track, .runbar, .list, .tool');
  if (!('IntersectionObserver' in window)) return;
  els.forEach(function (el) {{ el.classList.add('reveal'); }});
  var io = new IntersectionObserver(function (entries) {{
    entries.forEach(function (e) {{ if (e.isIntersecting) {{ e.target.classList.add('in'); io.unobserve(e.target); }} }});
  }}, {{ rootMargin: '0px 0px -8% 0px', threshold: 0.05 }});
  els.forEach(function (el) {{ io.observe(el); }});
}})();
</script>
</body>
</html>
"""

(ROOT / "index.html").write_text(HTML)
print("wrote", ROOT / "index.html", len(HTML), "bytes")
