#!/usr/bin/env python3
"""Verify Squad Brain Audit claims against the source corpus.

Trust is not part of the design. This parses every K<n> contradiction
claim from a run's raw-output.md, extracts each `verbatim quote` +
cited filename pair, and checks the quote actually exists in that
source file (whitespace/markdown-normalized). It also audits the pick
table (evidence-file completeness, verdict-taxonomy discipline) and
the gap map. A claim that cannot be quote-verified is reported as
unconfirmed, never silently dropped.

Usage:
  python3 verify.py runs/<timestamp> --corpus-dir path/to/notes
  python3 verify.py evidence --corpus-dir demo/corpus   # demo fixture

Writes verification.json next to the raw output (or --out PATH).
Exit code 0 only if every claim is fully quote-confirmed and every
pick/gap row carries an evidence file.
"""
import argparse
import json
import re
import sys
from pathlib import Path

TAXONOMY = {
    "READY", "CONDITIONAL", "REJECTED",
    "SIAP PAKAI", "KANDIDAT BERSYARAT", "DICORET", "KANDIDAT",
    "—", "-",
}


def normalize(s: str) -> str:
    s = s.replace("**", "").replace("__", "").replace("`", "")
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower()


def quote_found(quote: str, text_norm: str) -> str:
    q = normalize(quote)
    if len(q) < 8:
        return "too-short"
    if q in text_norm:
        return "exact"
    probe = " ".join(q.split()[:10])
    if len(probe) >= 25 and probe in text_norm:
        return "prefix"
    words = q.split()
    for i in range(len(words) - 5):
        if " ".join(words[i:i + 6]) in text_norm:
            return "partial"
    return "missing"


def section_text(raw: str, start_pat: str, end_pat: str) -> str:
    m = re.search(start_pat, raw)
    if not m:
        return ""
    rest = raw[m.end():]
    m2 = re.search(end_pat, rest)
    return rest[:m2.start()] if m2 else rest


def table_rows(text: str):
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if not cells or all(set(c) <= set("-: ") for c in cells):
            continue
        rows.append(cells)
    return rows


def check_pick_table(raw: str) -> dict:
    sec = section_text(raw, r"## 2\.", r"\n## 3\.")
    rows = table_rows(sec)
    if rows and rows[0][0].lower() in ("kategori", "category"):
        rows = rows[1:]
    with_file, without_file, bad_verdict = [], [], []
    for cells in rows:
        cat = cells[0] if cells else "?"
        if re.search(r"[A-Za-z0-9._-]+\.md", " ".join(cells)):
            with_file.append(cat)
        else:
            without_file.append(cat)
        if len(cells) >= 3 and cells[2].upper() not in TAXONOMY:
            bad_verdict.append((cat, cells[2]))
    return {
        "rows": len(rows),
        "rows_with_evidence_file": len(with_file),
        "rows_without_evidence_file": without_file,
        "non_taxonomy_verdicts": bad_verdict,
    }


def check_gap_table(raw: str) -> dict:
    sec = section_text(raw, r"## 3\.", r"\n## 4\.")
    rows = table_rows(sec)
    if rows and rows[0][0].lower() in ("kategori", "category"):
        rows = rows[1:]
    without = [c[0] for c in rows
               if not re.search(r"[A-Za-z0-9._-]+\.md", " ".join(c))]
    return {"rows": len(rows), "rows_without_evidence_file": without}


def verify(raw: str, corpus_dir: Path) -> dict:
    claim_blocks = re.split(r"\n(?=### K\d+\.)", raw)
    results = []
    for block in claim_blocks:
        m = re.match(r"### (K\d+)\.\s*(.*)", block)
        if not m:
            continue
        kid, title = m.group(1), m.group(2).strip()
        pairs = re.findall(
            r"`([^`]{8,})`\s*[—–-]\s*`?([A-Za-z0-9._-]+\.md)`?", block)
        checks = []
        for quote, fname in pairs:
            fpath = corpus_dir / fname
            if not fpath.exists():
                checks.append({"file": fname, "quote": quote[:160],
                               "status": "file-missing"})
                continue
            text_norm = normalize(
                fpath.read_text(encoding="utf-8", errors="replace"))
            checks.append({"file": fname, "quote": quote[:160],
                           "status": quote_found(quote, text_norm)})
        ok = bool(checks) and all(
            c["status"] in ("exact", "prefix") for c in checks)
        results.append({"id": kid, "title": title, "checks": checks,
                        "confirmed": ok})
    return {
        "total": len(results),
        "confirmed": sum(1 for r in results if r["confirmed"]),
        "claims": results,
        "pick_table": check_pick_table(raw),
        "gap_map": check_gap_table(raw),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("run_dir", type=Path,
                    help="directory containing raw-output.md")
    ap.add_argument("--corpus-dir", type=Path, required=True,
                    help="directory of source .md artifacts")
    ap.add_argument("--out", type=Path, default=None,
                    help="where to write verification.json "
                         "(default: <run_dir>/verification.json)")
    args = ap.parse_args()

    raw = (args.run_dir / "raw-output.md").read_text(encoding="utf-8")
    result = verify(raw, args.corpus_dir)
    for r in result["claims"]:
        print(f"{'OK ' if r['confirmed'] else '?? '}{r['id']}. {r['title']}")
        for c in r["checks"]:
            print(f"     [{c['status']}] {c['file']}: {c['quote'][:100]}")
    print(f"\nPrecision: {result['confirmed']}/{result['total']} "
          f"claims fully quote-confirmed")
    pick, gap = result["pick_table"], result["gap_map"]
    print(f"Pick table: {pick['rows_with_evidence_file']}/{pick['rows']} "
          f"rows with evidence file; non-taxonomy verdicts: "
          f"{pick['non_taxonomy_verdicts'] or 'none'}")
    print(f"Gap map: {gap['rows']} rows; without evidence: "
          f"{gap['rows_without_evidence_file'] or 'none'}")

    out = args.out or (args.run_dir / "verification.json")
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False))
    print(f"wrote {out}")

    green = (result["total"] > 0
             and result["confirmed"] == result["total"]
             and not pick["rows_without_evidence_file"]
             and not gap["rows_without_evidence_file"])
    sys.exit(0 if green else 1)


if __name__ == "__main__":
    main()
