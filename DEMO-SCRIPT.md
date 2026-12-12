# Demo script — Squad Brain Audit

Two demos: a 30-second offline demo anyone can run, and the real
1,240,892-token run shown from committed receipts. Never present the
synthetic fixture as a Savant run.

## Offline demo (one command, no key, no network)

```bash
python3 demo.py
```

Expected output (abridged):

```
[1/3] assembled 47 artifacts, 13,196 chars, one pass, no chunking
      canaries planted: start/middle/end OK
[2/3] secret-scan gate: clean
      OK K1. AlphaCache: READY vs REJECTED after free tier removal
      OK K2. BetaQueue: artifact vs index disagree
      OK K3. GammaWiki: duplicate slug, different verdicts
      OK K4. DeltaTTS: READY vs CONDITIONAL, voice pack dropped
      OK K5. EpsilonVCS: colliding version numbers
[3/3] verification: 5/5 planted contradictions quote-confirmed,
      pick rows with evidence 8/8, gap rows 3
DEMO PASS
```

Talking points while it runs:

1. The synthetic corpus plants the same failure shapes as the real
   one: stale verdict, stale index row, duplicate slug, dropped
   feature, colliding versions — each pair split across files.
2. Assembly plants canaries and gates on a secret scan before
   anything could leave the machine.
3. Verification is the point: every claim's quote is checked verbatim
   against its source file. An invented quote fails (there is a unit
   test proving it).

## Real run (from receipts, evidence/)

```bash
python3 -m unittest discover -s tests -v   # includes receipt checks
cat evidence/stats.json                    # 1,240,892 prompt tokens
cat evidence/verification.json             # 6/6 claims, 12/12 quotes
```

Show, in order: `stats.json` usage block, the canary section of
`evidence/raw-output.md`, one contradiction pair (K2 cloudflared or
K5 Piper), then `verification.json` precision 6/6 and the 8/9
ground-truth status table. Close on the honest limit: first attempt
returned zero output until the reasoning-budget guard was added.

## Live run on your own corpus (optional, needs a key)

```bash
export SUBQ_API_KEY=...
python3 audit.py --corpus-dir path/to/notes --assemble  # scan first
python3 audit.py --corpus-dir path/to/notes             # minutes-scale
python3 verify.py runs/<timestamp> --corpus-dir path/to/notes
```

Warn the audience: at million-token scale, first token takes minutes.
This is a nightly batch auditor, not a chat feature.
