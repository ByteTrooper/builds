# builds

One front door for the hiring builds. Five links, one line each.

**Live:** https://bytetrooper.github.io/builds/

| Build | What it does |
| --- | --- |
| [hireproof](https://github.com/ByteTrooper/hireproof) | A candidate profile from artifacts a reader can open, with every claim marked verified, unverified or contradicted. |
| [rejectme](https://github.com/ByteTrooper/rejectme) | The reasons you would be rejected before you apply, each with the line in the posting that causes it. |
| [sixtysecond](https://github.com/ByteTrooper/sixtysecond) | A 60 second voice screen with a rubric and a recruiter card. |
| [jobtruth](https://github.com/ByteTrooper/jobtruth) | Salary bands inferred from postings that publish one, liveness checks, and title against requirements. |
| [replyodds](https://github.com/ByteTrooper/replyodds) | Reply rates with intervals, silence, your rank in the applicant pool, and pay against the market ask. |

This repo is one static HTML file and no build step. It exists because five links with no front door is a worse demo than four with one.

## Where the numbers come from

Every page renders real data. The hirist numbers were pulled once from the hirist MCP by a script run locally, saved
as JSON in the owning repo, and the pages render from those files. The key is read from an environment variable at
pull time and is not in any page, repo or commit.

Jobs, skills, salaries and application outcomes are real hirist data. Company, institute and person names in that
dataset are fictional, and are shown as they came back.

## Why a subpath and not the root

The root of `bytetrooper.github.io` is left alone on purpose. A user-site repo would take it over, and that is his to use for a portfolio rather than for a hackathon page. `builds` is reversible: delete the repo and the root is untouched.

MIT. See `LICENSE`.
