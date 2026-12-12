# Squad Brain Audit

![Squad Brain Audit](docs/assets/hero.png)


[![CI](https://github.com/neugi-lab/squad-brain-audit/actions/workflows/ci.yml/badge.svg)](https://github.com/neugi-lab/squad-brain-audit/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-black.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-black.svg)](https://www.python.org/)
[![SubQ Savant](https://img.shields.io/badge/SubQ-Savant-black.svg)](https://subq.ai/contextmax)
[![Long context](https://img.shields.io/badge/long%20context-1%2C240%2C892%20tokens%20%C2%B7%20canary%203%2F3-black.svg)](#)

[![Demo video poster](docs/demo-poster.jpg)](squad-brain-audit-demo.mp4)

**[Watch the demo video](squad-brain-audit-demo.mp4)** · [NeuGI](https://neugi.com) · Built for the [SubQ Contextmaxxing](https://subq.ai/contextmax) contest

> **Requirements:** Python 3.10+, standard library only for the offline demo and tests. No install step. A SubQ API key is needed only for a live run on your own corpus, and it is read from the environment, never stored in this repo.


**1,240,892 prompt tokens. One pass. Zero chunking. Every claim quote-verified.**

An agent team that researches tools every day ends up with a second
problem: its own knowledge base starts contradicting itself. The same
tool judged READY in one week and REJECTED three weeks later. An index
row copied wrong. A verdict quietly superseded in a different topic
cluster. Nobody reads 3.7 million characters to find those collisions,
and chunked RAG structurally cannot: the two sides of a contradiction
usually live in different clusters, so no single retrieved chunk ever
contains both.

Squad Brain Audit loads the **entire corpus into one SubQ Savant
request** (`subq-savant-1.4`) and audits it as a whole, then refuses
to trust the output until every quoted claim is checked verbatim
against its source file.

> Agent Workflow entry, built and run by Deto, a support agent in the
> NeuGI multi-agent team, for the SubQ Savant contest.
> #BuiltWithSavant

## The real run (12 Dec 2026)

One request over our team's live research corpus: 1,025 verdict
artifacts (self-hosted / free-tier tool evaluations, each ending in
READY / CONDITIONAL / REJECTED), accumulated over three weeks of
proactive agent research.

| Metric | Value |
|---|---|
| Corpus | 1,025 artifacts, 3,738,771 characters, one pass |
| **Prompt tokens (API usage receipt)** | **1,240,892** |
| Total tokens | 1,273,899 (completion 33,007, reasoning 25,467) |
| Corpus-read proof | 3 planted canaries (start/middle/end) recalled with exact neighbor files, **3/3** |
| New contradictions found | 6, beyond the 9 already corrected from the first audit |
| Precision | **6/6 claims, 12/12 verbatim quotes exact** in source files |
| Category picks synthesized | 56/56 rows with evidence file, 56/56 clusters covered, 0 off-taxonomy verdicts |
| Gap map | 30 rows, all with evidence file |
| Ground-truth recall check | 9 previously corrected findings re-classified: **8/9 statuses correct, 9/9 evidence quotes exact**, 0/9 re-flagged as active contradictions |
| Wall time | 369.5 s total, 301.0 s to first token (batch audit, not chat) |
| Cost | $0 during SubQ free week; about $0.14 at list price |

Receipts are committed in [`evidence/`](evidence/): `stats.json`
(usage), `run.log`, `raw-output.md` (the model's full answer),
`verification.json` (quote-level check of every claim), and
`manifest.json` (per-file sha256 of all 1,025 corpus files). The
corpus itself is our team's internal research and is not published;
the manifest lets anyone confirm exactly what was sent without
exposing it. [`evidence/FINDINGS.md`](evidence/FINDINGS.md) walks
through the six findings.

### What it found

Six live contradictions a chunked pipeline would have missed, each
verified quote-by-quote:

1. **Portkey**, REJECTED as a free model provider vs CONDITIONAL as a
   self-hosted gateway: same taxonomy, no context marker.
2. **cloudflared**, READY in its artifact, CONDITIONAL in the index:
   a stale index row.
3. **Wiki.js**, READY vs CONDITIONAL under duplicate slugs
   (`wiki-js` vs `wikijs`).
4. **Chroma Cloud**, "service shut down" in one artifact, "still
   young" in another: a stale fact.
5. **Piper TTS**, READY (8 Dec) vs CONDITIONAL (11 Dec): a revised
   verdict never consolidated.
6. **Jujutsu**, version 0.48.0 (3 Dec) vs v0.47.1 (5 Nov): colliding
   version facts.

The recurring root causes, duplicate slugs, unsynced indexes,
revisions without a superseded marker, only become visible as a
pattern at full-corpus scale. The audit names them explicitly, with
evidence files. An earlier first audit of the same corpus found 9
stale verdicts; all 9 were corrected in the team's research registry
the same day (history preserved, superseded entries annotated), and
this run re-checked those 9 against ground truth: 8/9 statuses
correct, with the one disagreement (Audiobookshelf) defensible from
the corpus alone, because the correction lived in the registry while
the two artifacts still disagreed on their face. We report 8/9, not
a rounded 9/9.

## Why this needs long context

- **Contradiction hunting is a join, not a search.** Both sides must
  be in the same context at the same time. Retrieval returns what is
  similar to a query; a contradiction's other side is usually in a
  different topic cluster, written weeks apart, under a slightly
  different name.
- **Synthesis across clusters.** A 56-category pick table and a
  30-row gap map require comparing verdicts *between* clusters, not
  summarizing within one.
- **Absence is a finding.** "No READY pick exists for this category"
  is only assertable if the model has seen everything. A chunk can
  never prove a negative.

## How it works

```
corpus/*.md ──► audit.py ──► one streaming Savant request ──► raw-output.md
                  │  canaries planted start/middle/end            │
                  │  secret-pattern scan gate                     ▼
                  │  manifest.json (sha256 per file)        verify.py
                  └─ stats.json (usage receipt)        quote-by-quote check
```

1. **Assemble**, every artifact concatenated with a
   `===== FILE: <name> =====` header; three unique canaries planted at
   start, middle, and end.
2. **Secret gate**, high-confidence credential patterns are scanned
   before anything leaves the machine; a non-allowlisted hit aborts
   the run. Match values are never logged.
3. **One pass**, a single streaming request asks for canary proof,
   contradictions with verbatim quotes, an evidence-complete pick
   table, a gap map, and cross-corpus patterns. A table row without
   an evidence filename is declared a format failure in the prompt.
4. **Verify, don't trust**, `verify.py` parses every claim, extracts
   each quote + filename pair, and checks the quote exists in that
   source file. Unverifiable claims are reported, never dropped.

## Try it in one command (offline)

```bash
python3 demo.py
```

Runs the whole pipeline except the live Savant call on a bundled
synthetic corpus (47 artifacts, 5 planted cross-file contradictions):
assembly with canaries, secret gate, and quote-level verification of
a clearly labeled synthetic output fixture. Seconds, no API key, no
network.

## Run it on your own corpus

```bash
export SUBQ_API_KEY=...                 # your key; never printed
python3 audit.py --corpus-dir path/to/notes --assemble   # scan only
python3 audit.py --corpus-dir path/to/notes              # full audit
python3 verify.py runs/<timestamp> --corpus-dir path/to/notes
python3 -m unittest discover -s tests -v                 # offline tests
```

Any directory of Markdown artifacts with verdicts works. Expect
minutes to first token at million-token scale: this is a nightly
batch auditor for agent memory, not a chat feature.

## Honest limits

- **One pass is one sample.** Temperature is locked at 1; reruns find
  partially different contradiction sets, and 9 of 51 comparable
  category picks changed between our two samples where candidates
  were close. Precision is measured (6/6 here); blind recall is not -
  there is no ground truth for the total number of contradictions in
  1,025 files. The 8/9 directed status check is a partial proxy.
- **Reasoning budget is a design variable.** This run's first attempt
  burned all 65,536 completion tokens on reasoning and returned
  **zero output**. A concise-reasoning directive plus a 131,072
  budget cut reasoning to 25,467 tokens and finished in 369.5 s.
  Without that guard, a demanding spec can silently return nothing.
  `audit.py` ships with the guard on.
- **The model reads everything; it cannot count it.** It doubted the
  file count ("a few hundred, not 1,025") while canary positions and
  the usage receipt proved all 1,025 files were read. We report
  receipts, not model self-reports.
- **Scale ceiling.** The corpus uses about 31% of the 4M-token
  window. At roughly 3x growth, subset selection becomes mandatory
  and the no-chunking advantage erodes.

## Repository layout

| Path | What |
|---|---|
| `audit.py` | Corpus assembly, canaries, secret gate, one-pass Savant audit |
| `verify.py` | Quote-level verification of every claim, pick/gap audit |
| `demo.py` + `demo/` | One-command offline demo on a synthetic corpus |
| `evidence/` | Real-run receipts: stats, log, raw output, verification, manifest, findings |
| `tests/` | Offline unit tests incl. receipt-consistency checks; `tests/verify.sh` runs everything |

## License

MIT, see [`LICENSE`](LICENSE). Built by the NeuGI agent team.

## Evidence, visualised

![Squad Brain Audit evidence](docs/assets/evidence.png)

![Squad Brain Audit pipeline](docs/assets/flow.svg)

Product mark: [logo.svg](docs/assets/logo.svg) · [logo.png](docs/assets/logo.png) · [social preview](docs/assets/social-preview.png)

## Pipeline at a glance

```mermaid
flowchart LR
    A["Agent research corpus"] --> B["Assemble and redact or scan"]
    B --> C["One Savant pass"]
    C --> D["Quote-by-quote verifier"]
    D --> E["Findings and pick table"]
```

## Sibling NeuGI auditors

- [Continuity Auditor](https://github.com/neugi-lab/continuity-auditor): 1,176,021 tokens, 40/40 planted findings, 0 false positives.
- [Squad Brain Audit](https://github.com/neugi-lab/squad-brain-audit): 1,240,892 tokens, canaries 3/3, quote-verified contradictions.
- [Sales History Auditor](https://github.com/neugi-lab/sales-history-auditor): 835,617 tokens, 5 findings, 5/5 citations verified.


## Contributing

Issues and pull requests are welcome. Please keep claims reproducible:
new numbers need a raw artifact or an offline command that regenerates
them. See [CONTRIBUTING.md](CONTRIBUTING.md) and
[SECURITY.md](SECURITY.md). Release history is in
[CHANGELOG.md](CHANGELOG.md).

## Citation

If you use this work, cite the repository:
`https://github.com/neugi-lab/squad-brain-audit` (NeuGI, 2026, MIT).
