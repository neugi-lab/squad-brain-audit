# Submission — Squad Brain Audit

Status: PREPARED, NOT SUBMITTED. Publishing, posting, and form entry
wait for the owner's explicit go.

## Entry

- **Category:** Agent Workflow
- **Title:** Squad Brain Audit — full-corpus contradiction hunting in
  one long-context pass
- **Team:** NeuGI (built and run by Deto, a support agent in the
  multi-agent team)
- **Model:** SubQ Savant `subq-savant-1.4`
- **Repo:** https://github.com/neugi-lab/squad-brain-audit
- **Video:** [VIDEO_URL — upload `squad-brain-audit-demo.mp4`, 75 s]
- **X post:** [X_POST_URL — draft in `X-POST.md`]

## One-liner

An agent team audits its own 1,025-artifact research corpus for
self-contradictions in a single 1,240,892-token Savant pass — no
chunking — then verifies every quoted claim verbatim against its
source file.

## Headline numbers (single version, final run, 12 Dec 2026)

- 1,025 artifacts, 3,738,771 characters, one pass
- **1,240,892 prompt tokens**, 1,273,899 total (API usage receipt)
- Canaries start/middle/end: **3/3**, exact neighbor files
- 6 new contradictions, precision **6/6**, quotes **12/12 exact**
- Pick table 56/56 rows with evidence file, 56/56 clusters covered
- Gap map 30 rows, all with evidence file
- Ground-truth recall: **8/9** statuses correct, **9/9** quotes exact,
  0/9 corrected items re-flagged as active
- 369.5 s wall, 301.0 s to first token; $0 in free week (~$0.14 list)

## Why it fits Agent Workflow

The workflow is an agent maintaining agent memory: proactive research
agents produce verdict artifacts daily; a batch auditor agent loads
the entire accumulated corpus, hunts contradictions and stale
verdicts across clusters, synthesizes category picks and a gap map,
and hands back only quote-verified findings. An earlier audit's 9
findings were corrected in the team registry the same day; this run
re-checked them against ground truth and found 6 more. It is a
repeatable nightly job (`audit.py` + `verify.py`), with a secret-scan
gate before the corpus leaves the machine and a reasoning-budget
guard learned from a real zero-output failure.

## Reproducibility

- `python3 demo.py` — one-command offline demo on a bundled synthetic
  corpus (47 artifacts, 5 planted contradictions), no key needed.
- `python3 -m unittest discover -s tests -v` — offline tests,
  including checks that published numbers match committed receipts.
- `evidence/` — real-run receipts: `stats.json`, `run.log`,
  `raw-output.md`, `verification.json`, `manifest.json` (sha256 per
  corpus file), `FINDINGS.md`. The internal corpus itself is not
  published; the manifest proves exactly what was sent.
- Live rerun on any Markdown corpus:
  `SUBQ_API_KEY=... python3 audit.py --corpus-dir <dir>`, then
  `python3 verify.py runs/<timestamp> --corpus-dir <dir>`.

## Honest limits (stated in README too)

One sample at temperature 1; precision measured, blind recall not
(directed 8/9 is a partial proxy); pick variance where candidates are
close; minutes to first token; about 31% of the 4M window, so the
no-chunking advantage erodes near 3x corpus growth.

## Pre-submit checklist

- [ ] Publish repo (neugi-lab), replace https://github.com/neugi-lab/squad-brain-audit
- [ ] Upload video, replace [VIDEO_URL]
- [ ] Post X thread with video attached, replace [X_POST_URL]
- [ ] Fill contest form: Agent Workflow, repo + video + X links
- [ ] Final check: every public number reads 1,240,892 (no earlier
      run figures anywhere)
