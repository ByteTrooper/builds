# builds

The front door: all the research, every build, and the tools, on one static site.

**Live:** https://bytetrooper.github.io/builds/

## What is on it

1. **The number it opens on.** A fresher on hirist asks 6.1 LPA while the postings that want them publish a floor of
   10.0, which is 3.9 lakh below the published floor.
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
- **Real, checked by transcription:** the three clips in `audio/`, generated with the ElevenLabs API on 19 December 2026.
  Hindi, Tamil and Kannada, each transcribed back twice with identical results; the Kannada clip says 16 lakh 90 thousand
  where the text says 16.9, which is the same money in the way Kannada says it. Telugu was generated and dropped: its
  figures did not survive the check on any attempt. An earlier set of four clips made for the hub was pulled for the same
  reason.
- **Fictional:** company, institute and person names in the hirist dataset. They are shown as they came back. The only
  real company names we hold anywhere are jobtruth's four Lever boards.
- **Not on the site any more:** the model bullet rewrite. It was cut on 19 December after hirist's product head said
  their filter is built to catch resumes tailored by AI, which is the wrong thing to pitch to the people who built the
  filter. The keyword test in band one stays: it tells a candidate which of the posting's own words they never said and
  does not invent experience.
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
