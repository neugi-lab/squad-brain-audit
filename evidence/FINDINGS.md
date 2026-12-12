# Findings — real run, 12 Dec 2026

Model `subq-savant-1.4`, streaming, one pass over 1,025 research
verdict artifacts (3,738,771 characters). Prompt tokens by API usage
receipt: **1,240,892**; total 1,273,899. Wall time 369.5 s, first
token at 301.0 s. Canaries at start/middle/end recalled with exact
neighbor files: 3/3. Secret scan before sending: clean (one
allowlisted false positive, an AWS documentation example key inside a
secret-scanner research note). Full artifacts in this directory:
`stats.json`, `run.log`, `raw-output.md`, `verification.json`,
`manifest.json` (sha256 per corpus file; the corpus itself is
internal and not published).

Verdict taxonomy in the corpus is Indonesian: SIAP PAKAI (ready),
KANDIDAT BERSYARAT (conditional), DICORET (rejected).

## Six new contradictions, precision 6/6, quotes 12/12 exact

1. **Portkey** — DICORET as a free model provider
   (`portkey-ai-free-tier-2026-12-02.md`) vs KANDIDAT BERSYARAT as a
   self-hosted gateway (`portkey-ai-gateway-2026-12-10.md`). Two
   roles, one taxonomy, no context marker.
2. **cloudflared** — SIAP PAKAI in its artifact
   (`cloudflared-free-tier-2026-12-07.md`) vs KANDIDAT BERSYARAT in
   `free-tier-index.md`. The index row is stale.
3. **Wiki.js** — KANDIDAT (`wiki-js-2026-12-09.md`) vs KANDIDAT
   BERSYARAT (`wikijs-2026-12-12.md`). Duplicate slug split the
   verdict.
4. **Chroma Cloud** — "managed service shut down"
   (`chroma-free-tier-2026-12-08.md`) vs "still young, unproven at
   scale" (`chromadb-vector-db-2026-12-08.md`). Stale fact.
5. **Piper TTS** — SIAP PAKAI on 8 Dec (`piper-tts-2026-12-08.md`) vs
   KANDIDAT BERSYARAT on 11 Dec (`piper-tts-2026-12-11.md`). A
   revised verdict never consolidated.
6. **Jujutsu** — 0.48.0 dated 3 Dec (`jujutsu-vcs-2026-12-05.md`) vs
   v0.47.1 dated 5 Nov (`jujutsu-2026-12-07.md`). Colliding version
   facts.

Recurring root causes across both audits: duplicate slugs, an index
that drifts from per-tool artifacts, and verdict revisions without a
superseded marker. The model's cross-corpus pattern section names
this explicitly with supporting files.

## Pick table and gap map

56/56 pick rows carry an evidence file; 56/56 required clusters are
present, including the two an earlier audit missed (AI coding agent,
LLM chat UI); zero verdicts outside the taxonomy. Gap map: 30 rows,
all with evidence files. Spot-check of pick verdicts against source
artifacts: 12/12 match. One quality regression recorded honestly:
the TTS pick ignored the Indonesian-voice requirement that had driven
the earlier Piper pick — sample variance is real where candidates are
close (9 of 51 comparable picks changed between samples).

## Ground-truth recall check: 8/9, quotes 9/9

An earlier audit found 9 stale verdicts; all 9 were corrected in the
team registry the same day, and the correction changelog was part of
this run's corpus. Asked to classify each item's current status, the
model got 8/9 right with 9/9 verbatim evidence quotes exact, and
re-flagged 0/9 as active contradictions. The one disagreement,
Audiobookshelf, is defensible from the corpus alone: the correction
lived in the registry and changelog while the two artifacts still
disagreed on their face. Strict score 8/9, not rounded up. This is
directed recall (the items were named), not blind recall; total
contradiction count in 1,025 files has no ground truth.

## The failed first attempt (kept in the record)

The first attempt at this run returned zero output: all 65,536
completion tokens burned on reasoning, finish reason `length`, after
997.4 s. The fix was a concise-reasoning directive in the prompt plus
a 131,072 completion budget; reasoning dropped to 25,467 tokens and
the run finished in 369.5 s. Reasoning budget is a design variable,
not a detail — `audit.py` ships with the guard on.

## Also observed

The model again doubted the file count ("a few hundred, not 1,025")
while canary positions and the usage receipt prove the whole corpus
was read. Long-context models read everything; they cannot count it.
Report receipts, not self-reports.
