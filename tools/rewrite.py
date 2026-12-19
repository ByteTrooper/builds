#!/usr/bin/env python3
"""Generate recorded model rewrites for the bullet rewrite card.

Reads the Divyam key from DIVYAM_API_KEY or from the sandbox vault copy, calls the
OpenAI-compatible endpoint once per posting, and writes data/llm_rewrites.json.
The key is never written to disk by this script and never reaches the page.
"""
import json
import os
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://api.preview.divyam.ai/v1/chat/completions"
MODEL = os.environ.get("DIVYAM_MODEL", "divyam-as/gpt-6-sol")
BULLET = ("Built a React and Node dashboard used by three teams, cut load time from 4.2s to 1.1s "
          "and wrote the tests for it.")
PICK = [0, 3, 4]  # posting indexes in data/testbar.json


def key():
    k = os.environ.get("DIVYAM_API_KEY")
    if k:
        return k.strip()
    for d in pathlib.Path(os.path.expanduser("~/.vault")).glob("divyam*"):
        p = d / "password"
        if p.exists():
            return p.read_text().strip()
    raise SystemExit("no Divyam key: set DIVYAM_API_KEY or save the vault entry")


def rewrite(k, posting):
    words = ", ".join(posting["tokens"])
    jd = " | ".join(q["jd_line"] for q in posting["questions"][:5])
    prompt = (
        "Rewrite a resume bullet so it answers this job posting.\n\n"
        f"Posting title: {posting['title']}\n"
        f"Posting requirement lines: {jd}\n"
        f"Words this posting uses: {words}\n\n"
        f"Candidate bullet: {BULLET}\n\n"
        "Rules: keep every fact and every number that is already in the bullet and add none; "
        "use a posting word only where the bullet already supports it; do not invent employers, "
        "tools or results; one sentence, at most 30 words; British-neutral spelling; no em dashes. "
        "Return only the rewritten bullet, no preamble and no quotes."
    )
    body = json.dumps({"model": MODEL, "messages": [{"role": "user", "content": prompt}],
                       "temperature": 0.2, "max_tokens": 120}).encode()
    req = urllib.request.Request(BASE, data=body, headers={
        "Authorization": f"Bearer {k}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        payload = json.loads(r.read())
    return payload["choices"][0]["message"]["content"].strip()


def main():
    k = key()
    data = json.loads((ROOT / "data/testbar.json").read_text())
    out = {"generated_at": None, "model": MODEL, "endpoint": BASE, "bullet": BULLET, "examples": []}
    import datetime
    for i in PICK:
        p = data["postings"][i]
        text = rewrite(k, p)
        out["examples"].append({
            "posting_id": p["id"], "title": p["title"], "company": p["company"],
            "requirement_line": p["questions"][0]["jd_line"], "after": text,
        })
        print(p["id"], "->", text)
    out["generated_at"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    path = ROOT / "data/llm_rewrites.json"
    path.write_text(json.dumps(out, indent=1))
    print("wrote", path)


if __name__ == "__main__":
    main()
