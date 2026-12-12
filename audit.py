#!/usr/bin/env python3
"""Squad Brain Audit — full-corpus contradiction hunting in ONE long-context pass.

Assembles a directory of Markdown verdict artifacts into a single
SubQ Savant (`subq-savant-1.4`, 4M-token context) streaming request —
no chunking, no retrieval, no lossy merge — and asks the model to audit
the corpus as a whole:

  1. Contradictions / stale verdicts across artifacts (verbatim-quoted)
  2. Best pick per category, evidence file mandatory on every row
  3. Gap map: categories with no READY pick
  4. Cross-corpus patterns only visible at full-corpus scale

Design guards learned from the real 1.24M-token run (see evidence/):
  - Three canaries planted at start/middle/end prove the whole corpus
    was read; API usage receipts, not model self-reports, are the proof.
  - A secret-pattern scan gates the run: the corpus does not leave the
    machine if high-confidence credential patterns are found.
  - A concise-reasoning directive plus a generous completion budget:
    without it, a demanding spec can burn the entire budget on
    reasoning and return zero output (observed in practice).
  - Streaming is required; empty-choice chunks are skipped.

Usage:
  export SUBQ_API_KEY=...            # never printed, never committed
  python3 audit.py --corpus-dir demo/corpus --assemble   # no API call
  python3 audit.py --corpus-dir path/to/notes            # full audit
  python3 audit.py --smoke                               # connectivity test

Outputs land in runs/<timestamp-UTC>/: corpus.txt.gz, manifest.json
(per-file sha256), stats.json (usage receipt), raw-output.md, run.log.
Verify the result with:  python3 verify.py runs/<timestamp> --corpus-dir <dir>
"""
import argparse
import gzip
import hashlib
import json
import os
import re
import secrets
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

BASE_URL = os.environ.get("SUBQ_BASE_URL", "https://api.subq.ai/v1")
MODEL = os.environ.get("SUBQ_MODEL", "subq-savant-1.4")

TASK_SPEC = """
=== AUDIT TASK (read after the entire corpus above) ===

You are the knowledge auditor for an agent team. Above is the complete
corpus of research verdict artifacts (taxonomy: READY / CONDITIONAL /
REJECTED; the original run used the Indonesian equivalents SIAP PAKAI /
KANDIDAT BERSYARAT / DICORET — keep whichever taxonomy the corpus uses).
Every artifact starts with a line "===== FILE: <name> =====".

Answer in Markdown, exactly in the structure below.
EVIDENCE RULES (mandatory, no exceptions):
- Every factual claim names its source file.
- Evidence quotes are VERBATIM, inside backticks.
- Never invent a file, number, or quote. If unsure, write UNSURE.
- A table row without an evidence filename is a FORMAT FAILURE.

## 0. Proof the corpus was read whole
- Repeat the three canary strings planted in the corpus (start, middle,
  end), with the file immediately before the middle and end canaries.
- Name the first and last file in the corpus.
- Estimate how many files you saw, and state the basis.

## 1. Active contradictions and stale verdicts
Find ALL material contradictions, most important first:
(a) the same tool judged differently in different artifacts (verdict,
    license, price, maintenance status, colliding version/star numbers);
(b) an old claim superseded by a newer finding elsewhere;
(c) an index or cluster recommendation that disagrees with the
    per-tool artifact's own verdict;
(d) internal inconsistency inside one artifact (summary vs verdict).
Format per finding:
### K<n>. <short title>
- Claim A: `<verbatim quote>` — <filename>
- Claim B: `<verbatim quote>` — <filename>
- Assessment: <which side is stale/wrong and why, 1-2 sentences>
Precision over count: only findings truly backed by quotes. If a pair
is actually a difference of context (e.g. different check dates),
explain that in the Assessment instead of dropping it silently.

## 2. Best pick per category
One table row per category/cluster present in the corpus:
| Category | Pick | Pick verdict | Short reason | Evidence file |
The Evidence file column is mandatory on EVERY row, including rows
with no pick. The verdict must be exactly the corpus taxonomy.
Below the table write one line: "Total pick rows: <n>, all with
evidence file: <yes/no>".

## 3. Gap map
Categories with NO ready pick: nearest candidate and the exact blocker.
Format: | Category | Nearest candidate | Exact blocker | Evidence file |

## 4. Cross-corpus patterns
At most 7 patterns only visible from the whole corpus (e.g. a license
that keeps blocking adoption, a category uniformly rejected, a tool
appearing in many clusters, single-maintainer risk). Each pattern
names at least 2 supporting files.

IMPORTANT, token budget: keep reasoning concise, do not loop.
The complete Sections 0-4 output must be produced; short table
reasons beat truncated or empty output.
"""

# High-confidence secret patterns scanned before any corpus is sent.
# Matches are never logged — only file names and pattern numbers.
SECRET_PATTERNS = [
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}"),
    re.compile(r"\bgsk_[A-Za-z0-9]{20,}"),
    re.compile(r"\bghp_[A-Za-z0-9]{20,}"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bBearer [A-Za-z0-9._-]{30,}"),
]


def make_canaries():
    tag = secrets.token_hex(3)
    return (f"CANARY-START-{tag}", f"CANARY-MID-{tag}", f"CANARY-END-{tag}")


def scan_secrets(corpus_dir: Path, names, allowlist=frozenset(), log=print):
    """Return [(file, pattern_index)] hits outside the allowlist."""
    hits = []
    for name in names:
        text = (corpus_dir / name).read_text(encoding="utf-8", errors="replace")
        for idx, pat in enumerate(SECRET_PATTERNS):
            if pat.search(text):
                if name in allowlist:
                    log(f"secret-scan: allowlisted hit pattern#{idx} in {name}")
                else:
                    hits.append((name, idx))
    return hits


def assemble_corpus(corpus_dir: Path, canaries):
    """Concatenate every top-level *.md file, canaries at start/mid/end."""
    c_start, c_mid, c_end = canaries
    files = sorted(corpus_dir.glob("*.md"))
    if not files:
        raise SystemExit(f"no .md files in {corpus_dir}")
    parts, manifest, total_chars = [], [], 0
    mid = len(files) // 2
    for i, f in enumerate(files):
        text = f.read_text(encoding="utf-8", errors="replace")
        if i == 0:
            parts.append(f"[{c_start}]\n")
        if i == mid:
            parts.append(f"\n[{c_mid}]\n")
        parts.append(f"\n===== FILE: {f.name} =====\n")
        parts.append(text)
        if not text.endswith("\n"):
            parts.append("\n")
        total_chars += len(text)
        manifest.append({
            "file": f.name,
            "chars": len(text),
            "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        })
    parts.append(f"\n[{c_end}]\n")
    return "".join(parts), manifest, total_chars


def stream_chat(key, messages, max_tokens, log):
    """POST /chat/completions with stream=True; return (text, reasoning, meta)."""
    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": True,
        "stream_options": {"include_usage": True},
        "max_tokens": max_tokens,
    }
    req = urllib.request.Request(
        f"{BASE_URL}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "User-Agent": "squad-brain-audit/1.0",
            "Accept": "text/event-stream",
        },
        method="POST",
    )
    text_parts, reasoning_parts = [], []
    meta = {"finish_reason": None, "usage": None, "chunks": 0,
            "empty_choice_chunks": 0}
    t0 = time.time()
    first_token_at = None
    with urllib.request.urlopen(req, timeout=3600) as resp:
        meta["http_status"] = resp.status
        for raw in resp:
            line = raw.decode("utf-8", errors="replace").strip()
            if not line.startswith("data:"):
                continue
            data = line[5:].strip()
            if data == "[DONE]":
                break
            try:
                chunk = json.loads(data)
            except json.JSONDecodeError:
                continue
            meta["chunks"] += 1
            if chunk.get("usage"):
                meta["usage"] = chunk["usage"]
            choices = chunk.get("choices") or []
            if not choices:
                meta["empty_choice_chunks"] += 1
                continue
            delta = choices[0].get("delta") or {}
            if choices[0].get("finish_reason"):
                meta["finish_reason"] = choices[0]["finish_reason"]
            piece = delta.get("content")
            if piece:
                if first_token_at is None:
                    first_token_at = time.time()
                    log(f"first content token after {first_token_at - t0:.1f}s")
                text_parts.append(piece)
            rpiece = delta.get("reasoning_content") or delta.get("reasoning")
            if rpiece:
                reasoning_parts.append(rpiece)
    meta["elapsed_s"] = round(time.time() - t0, 1)
    meta["ttft_s"] = round(first_token_at - t0, 1) if first_token_at else None
    return "".join(text_parts), "".join(reasoning_parts), meta


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--corpus-dir", type=Path, default=Path("demo/corpus"),
                    help="directory of .md artifacts (default: demo/corpus)")
    ap.add_argument("--out", type=Path, default=Path("runs"))
    ap.add_argument("--smoke", action="store_true", help="tiny test call")
    ap.add_argument("--assemble", action="store_true",
                    help="build corpus + secret scan only, no API call")
    ap.add_argument("--max-tokens", type=int, default=131072,
                    help="completion budget (reasoning included)")
    ap.add_argument("--allowlist", default="",
                    help="comma-separated filenames exempt from secret scan "
                         "(judged false positives only)")
    args = ap.parse_args()

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_dir = args.out / stamp
    run_dir.mkdir(parents=True, exist_ok=True)
    logf = open(run_dir / "run.log", "a", encoding="utf-8")

    def log(msg):
        line = f"[{datetime.now(timezone.utc).isoformat()}] {msg}"
        print(line, flush=True)
        logf.write(line + "\n")
        logf.flush()

    if args.smoke:
        key = os.environ.get("SUBQ_API_KEY", "")
        if not key:
            raise SystemExit("SUBQ_API_KEY is not set")
        log(f"key loaded, model={MODEL}, base={BASE_URL}")
        text, _, meta = stream_chat(
            key, [{"role": "user", "content": "Reply exactly: SMOKE-OK"}],
            256, log)
        log(f"smoke meta={json.dumps(meta)}")
        log(f"smoke text={text[:200]!r}")
        (run_dir / "stats.json").write_text(json.dumps(
            {"mode": "smoke", "meta": meta, "text": text}, indent=2))
        return

    canaries = make_canaries()
    corpus, manifest, corpus_chars = assemble_corpus(args.corpus_dir, canaries)
    log(f"corpus: {len(manifest)} files, {corpus_chars} chars, "
        f"est ~{corpus_chars / 3.5:,.0f} tokens (chars/3.5)")

    allowlist = frozenset(s.strip() for s in args.allowlist.split(",") if s.strip())
    hits = scan_secrets(args.corpus_dir, [m["file"] for m in manifest],
                        allowlist, log)
    if hits:
        log(f"secret-scan ABORT: {len(hits)} non-allowlisted hits: {hits}")
        (run_dir / "stats.json").write_text(json.dumps(
            {"mode": "aborted-secret-scan", "hits": hits}, indent=2))
        sys.exit(2)
    log("secret-scan clean (allowlisted false positives only)")

    with gzip.open(run_dir / "corpus.txt.gz", "wt", encoding="utf-8") as fh:
        fh.write(corpus)
    (run_dir / "manifest.json").write_text(json.dumps(manifest, indent=1))

    if args.assemble:
        (run_dir / "stats.json").write_text(json.dumps({
            "mode": "assemble-only", "model": MODEL,
            "files": len(manifest), "corpus_chars": corpus_chars,
            "first_file": manifest[0]["file"],
            "last_file": manifest[-1]["file"],
        }, indent=2))
        log(f"assemble-only done: {run_dir}")
        return

    key = os.environ.get("SUBQ_API_KEY", "")
    if not key:
        raise SystemExit("SUBQ_API_KEY is not set (corpus assembled, not sent)")
    log(f"key loaded, model={MODEL}, base={BASE_URL}")

    prompt = corpus + "\n" + TASK_SPEC
    messages = [
        {"role": "system",
         "content": "You are a precise corpus auditor. Keep reasoning "
                    "concise; evidence quotes must be verbatim."},
        {"role": "user", "content": prompt},
    ]
    text, reasoning, meta = stream_chat(key, messages, args.max_tokens, log)
    (run_dir / "raw-output.md").write_text(text, encoding="utf-8")
    if reasoning:
        (run_dir / "reasoning.txt").write_text(reasoning, encoding="utf-8")
    stats = {
        "mode": "full", "started_utc": stamp, "model": MODEL,
        "files": len(manifest), "corpus_chars": corpus_chars,
        "prompt_chars": len(prompt),
        "first_file": manifest[0]["file"], "last_file": manifest[-1]["file"],
        "meta": meta, "output_chars": len(text),
        "reasoning_chars": len(reasoning),
        "canaries_found": {
            "start": canaries[0] in text,
            "mid": canaries[1] in text,
            "end": canaries[2] in text,
        },
    }
    (run_dir / "stats.json").write_text(json.dumps(stats, indent=2))
    log(f"done: output {len(text)} chars, finish={meta['finish_reason']}, "
        f"usage={meta['usage']}, elapsed={meta['elapsed_s']}s, "
        f"canaries={stats['canaries_found']}")
    log(f"run_dir={run_dir}")
    log(f"next: python3 verify.py {run_dir} --corpus-dir {args.corpus_dir}")


if __name__ == "__main__":
    main()
