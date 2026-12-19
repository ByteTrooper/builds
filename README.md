# builds

The front door: all the research, every build, and the tools, on one static site.

**Live:** https://bytetrooper.github.io/builds/

## What is on it

1. **The number it opens on.** A fresher on hirist asks 6.1 LPA while the postings that want them publish a floor of
   10.0, which is 3.9 lakh a year left on the table.
2. **The research.** Eight findings from the hirist MCP, each with its number, the caveat that belongs next to it, and
   the query that produced it.
3. **Every build.** replyodds, hireproof, rejectme, sixtysecond, jobtruth, the ElevenLabs voice page, and the labs.
4. **Band one, no key and no model.** Six tools. Two run inside this page (the junior pricing calculator and the
   posting keyword test), four are static pages that render from a committed JSON file.
5. **Band two, uses our keys.** The posting spoken in Hindi, Tamil, Telugu and Kannada with ElevenLabs, and the bullet
   rewrite against a real posting.

## What is real and what is not

- **Real:** every number on the page. It came out of the hirist MCP through a script run locally on 19 December 2026,
  and the raw responses are in `data/junior.json` and `data/testbar.json` in this repo and in the owning repos.
- **Real:** the spoken postings, on the voice page the hub links to, `sixtysecond-voice/spoken.html`. Fourteen clips in
  five languages, every one transcribed back with Scribe and checked for the right language before it shipped. One
  Kannada clip failed that check and was left off the page. This repo carries no audio: an earlier set of four clips made
  for the hub was pulled for the same reason, the Telugu numbers came back mangled and the Kannada one read out another
  posting's pay.
- **Fictional:** company, institute and person names in the hirist dataset. They are shown as they came back. The only
  real company names we hold anywhere are jobtruth's four Lever boards.
- **Rule based, not a model:** the bullet rewrite in this build. It runs in the browser and needs no key. The model
  path is the same widget calling a proxy that holds the key as a secret with a hard daily cap; that proxy is not in
  this build, and the page says which path produced the line.
- **Not claimed:** that hirist hides pay. 96.6% of active postings publish a band.

No key, token or secret is in this repo, any page, or any commit.

## Build

```
python3 tools/build.py
```

Reads `data/*.json` and writes `index.html`. No network, no key. The page is a single file with the data inlined, so it
opens from disk and works with the wifi off.

## Data provenance

| File | Pulled | Tool |
| --- | --- | --- |
| `data/junior.json` | 2026-12-19T09:57:38Z | `run_sql` over postings and candidates grouped by experience band |
| `data/testbar.json` | 2026-12-19T09:30:44Z | `get_job` per posting, then the question rules in `tools/questions.py` |

MIT. See `LICENSE`.
