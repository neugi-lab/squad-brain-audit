#!/usr/bin/env python3
"""Offline tests: python3 -m unittest discover -s tests -v"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import audit
import verify


class TestAssemble(unittest.TestCase):
    def test_canaries_at_start_mid_end(self):
        corpus, manifest, chars = audit.assemble_corpus(
            ROOT / "demo" / "corpus", ("C-START", "C-MID", "C-END"))
        self.assertEqual(len(manifest), 47)
        self.assertLess(corpus.index("[C-START]"),
                        corpus.index("[C-MID]"))
        self.assertLess(corpus.index("[C-MID]"), corpus.index("[C-END]"))
        self.assertGreater(chars, 0)
        for m in manifest:
            self.assertEqual(len(m["sha256"]), 64)


class TestSecretScan(unittest.TestCase):
    def test_clean_corpus_passes(self):
        names = [p.name for p in (ROOT / "demo" / "corpus").glob("*.md")]
        self.assertEqual(
            audit.scan_secrets(ROOT / "demo" / "corpus", names), [])

    def test_planted_secret_is_caught_without_leaking_value(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            fake = "sk-" + "A" * 32
            (d / "leak.md").write_text(f"key is {fake}\n")
            hits = audit.scan_secrets(d, ["leak.md"], log=lambda *_: None)
            self.assertEqual(hits, [("leak.md", 1)])
            self.assertNotIn(fake, str(hits))


class TestVerify(unittest.TestCase):
    def test_quote_found_exact_and_missing(self):
        text = verify.normalize("## Verdict: READY\n\nSome body text here.")
        self.assertEqual(verify.quote_found("## Verdict: READY", text),
                         "exact")
        self.assertEqual(
            verify.quote_found("## Verdict: REJECTED everywhere", text),
            "missing")

    def test_demo_fixture_fully_confirmed(self):
        raw = (ROOT / "demo" / "expected-output.md").read_text()
        result = verify.verify(raw, ROOT / "demo" / "corpus")
        self.assertEqual((result["confirmed"], result["total"]), (5, 5))
        self.assertEqual(result["pick_table"]["rows_with_evidence_file"], 8)
        self.assertEqual(
            result["pick_table"]["rows_without_evidence_file"], [])
        self.assertEqual(result["gap_map"]["rows_without_evidence_file"], [])

    def test_invented_quote_is_not_confirmed(self):
        raw = ("### K1. Fake\n"
               "- Claim A: `## Verdict: INVENTED` — `beta-queue-2026-01-20.md`\n"
               "- Claim B: `## Verdict: READY` — `beta-queue-2026-01-20.md`\n")
        result = verify.verify(raw, ROOT / "demo" / "corpus")
        self.assertEqual(result["confirmed"], 0)


class TestEvidenceReceipts(unittest.TestCase):
    """The published numbers must match the committed run artifacts."""

    def test_stats_receipt(self):
        stats = json.loads((ROOT / "evidence" / "stats.json").read_text())
        self.assertEqual(stats["files"], 1025)
        self.assertEqual(stats["corpus_chars"], 3738771)
        self.assertEqual(stats["meta"]["usage"]["prompt_tokens"], 1240892)
        self.assertEqual(stats["meta"]["usage"]["total_tokens"], 1273899)
        self.assertEqual(stats["canaries_found"],
                         {"start": True, "mid": True, "end": True})

    def test_verification_receipt(self):
        v = json.loads((ROOT / "evidence" / "verification.json").read_text())
        self.assertEqual((v["confirmed"], v["total"]), (6, 6))
        quotes = [c for claim in v["claims"] for c in claim["checks"]]
        self.assertEqual(len(quotes), 12)
        self.assertTrue(all(c["status"] == "exact" for c in quotes))
        self.assertEqual(v["pick_table"]["rows_with_evidence_file"], 56)
        self.assertEqual(v["pick_table"]["rows"], 56)
        self.assertEqual(v["correction_status"]["status_correct"], 8)
        self.assertEqual(v["correction_status"]["status_total"], 9)
        status_quotes = [i["quote_status"]
                         for i in v["correction_status"]["items"]]
        self.assertEqual(status_quotes, ["exact"] * 9)

    def test_manifest_matches_stats(self):
        manifest = json.loads((ROOT / "evidence" / "manifest.json").read_text())
        self.assertEqual(len(manifest), 1025)
        self.assertEqual(sum(m["chars"] for m in manifest), 3738771)


if __name__ == "__main__":
    unittest.main()
