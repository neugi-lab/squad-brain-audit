#!/usr/bin/env python3
"""One-command offline demo:  python3 demo.py

Runs the full Squad Brain Audit pipeline EXCEPT the live Savant call,
on the bundled synthetic corpus (demo/corpus, 47 artifacts with 5
planted cross-file contradictions):

  1. assemble corpus with start/middle/end canaries (audit.py)
  2. secret-pattern scan gate (audit.py)
  3. verify a labeled synthetic model-output fixture quote-by-quote
     against the corpus (verify.py)

The fixture (demo/expected-output.md) is a hand-written stand-in, NOT
a Savant run — it proves the verification half is reproducible by
anyone, offline, in seconds. The real 1,240,892-token run and its
receipts are in evidence/. To run the live audit on your own corpus:

  export SUBQ_API_KEY=...
  python3 audit.py --corpus-dir path/to/notes
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import audit
import verify

ROOT = Path(__file__).parent
CORPUS = ROOT / "demo" / "corpus"
OUT = ROOT / "demo" / "out"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    canaries = audit.make_canaries()
    corpus, manifest, chars = audit.assemble_corpus(CORPUS, canaries)
    print(f"[1/3] assembled {len(manifest)} artifacts, {chars:,} chars, "
          f"one pass, no chunking")
    for label, c in zip(("start", "middle", "end"), canaries):
        assert f"[{c}]" in corpus, f"canary {label} missing"
    print(f"      canaries planted: start/middle/end OK "
          f"(first={manifest[0]['file']}, last={manifest[-1]['file']})")

    hits = audit.scan_secrets(CORPUS, [m["file"] for m in manifest])
    assert not hits, f"secret scan hits: {hits}"
    print("[2/3] secret-scan gate: clean")

    raw = (ROOT / "demo" / "expected-output.md").read_text(encoding="utf-8")
    (OUT / "raw-output.md").write_text(raw, encoding="utf-8")
    result = verify.verify(raw, CORPUS)
    (OUT / "verification.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False))
    for r in result["claims"]:
        print(f"      {'OK ' if r['confirmed'] else '?? '}{r['id']}. {r['title']}")
    pick, gap = result["pick_table"], result["gap_map"]
    print(f"[3/3] verification: {result['confirmed']}/{result['total']} "
          f"planted contradictions quote-confirmed, "
          f"pick rows with evidence {pick['rows_with_evidence_file']}/"
          f"{pick['rows']}, gap rows {gap['rows']}")

    green = (result["confirmed"] == result["total"] == 5
             and not pick["rows_without_evidence_file"]
             and not gap["rows_without_evidence_file"])
    print("\nDEMO PASS — pipeline reproducible offline. "
          "Real run receipts: evidence/stats.json "
          "(1,240,892 prompt tokens, canaries 3/3)."
          if green else "\nDEMO FAIL")
    sys.exit(0 if green else 1)


if __name__ == "__main__":
    main()
