<!-- SYNTHETIC FIXTURE: a hand-written stand-in for model output, used only
     to prove the offline verification pipeline. It is NOT a Savant run.
     The real 1,240,892-token run artifacts live in ../evidence/. -->

## 0. Proof the corpus was read whole

- Canaries: repeated from the assembled corpus by the auditor.
- First and last files: as listed in the manifest.

## 1. Active contradictions and stale verdicts

### K1. AlphaCache: READY vs REJECTED after free tier removal
- Claim A: `## Verdict: READY` — `alpha-cache-2026-01-03.md`
- Claim B: `## Verdict: REJECTED` — `alpha-cache-2026-02-11.md`
- Assessment: B is newer; the January verdict is stale.

### K2. BetaQueue: artifact vs index disagree
- Claim A: `## Verdict: READY` — `beta-queue-2026-01-20.md`
- Claim B: `| beta-queue | CONDITIONAL |` — `free-tier-index.md`
- Assessment: The index row is a stale copy; the artifact is detailed.

### K3. GammaWiki: duplicate slug, different verdicts
- Claim A: `## Verdict: READY` — `gamma-wiki-2026-01-15.md`
- Claim B: `Verdict: CONDITIONAL` — `gammawiki-2026-02-02.md`
- Assessment: Same product under two slugs; B is the newer recheck.

### K4. DeltaTTS: READY vs CONDITIONAL, voice pack dropped
- Claim A: `Verdict: **READY** (with a note on voice licensing)` — `delta-tts-2026-01-08.md`
- Claim B: `## Verdict: CONDITIONAL` — `delta-tts-2026-02-09.md`
- Assessment: The February release removed the feature A relied on.

### K5. EpsilonVCS: colliding version numbers
- Claim A: `Latest release checked: 0.48.0 (3 Jan 2026).` — `epsilon-vcs-2026-01-05.md`
- Claim B: `Latest release checked: v0.47.1 (5 Nov 2025).` — `epsilon-vcs-2026-01-25.md`
- Assessment: The later note cites the older release; one is stale.

## 2. Best pick per category

| Category | Pick | Pick verdict | Short reason | Evidence file |
|---|---|---|---|---|
| cache | — | REJECTED | Free tier removed | alpha-cache-2026-02-11.md |
| queue | BetaQueue | READY | One container, load test passed | beta-queue-2026-01-20.md |
| wiki | GammaWiki | CONDITIONAL | Editor cap on free tier | gammawiki-2026-02-02.md |
| tts | DeltaTTS | CONDITIONAL | Voice pack dropped | delta-tts-2026-02-09.md |
| vcs | EpsilonVCS | CONDITIONAL | Version facts collide | epsilon-vcs-2026-01-05.md |
| password manager | Tool 0 | READY | Synthetic filler pick | password-manager-tool-00.md |
| mail server | Tool 1 | CONDITIONAL | Synthetic filler pick | mail-server-tool-01.md |
| rss reader | Tool 2 | READY | Synthetic filler pick | rss-reader-tool-02.md |

Total pick rows: 8, all with evidence file: yes

## 3. Gap map

| Category | Nearest candidate | Exact blocker | Evidence file |
|---|---|---|---|
| cache | AlphaCache | Free tier removed 1 Feb | alpha-cache-2026-02-11.md |
| wiki | GammaWiki | Five-editor cap | gammawiki-2026-02-02.md |
| tts | DeltaTTS | Indonesian voice pack dropped | delta-tts-2026-02-09.md |

## 4. Cross-corpus patterns

1. Duplicate slugs split verdicts (gamma-wiki vs gammawiki).
2. Index rows go stale against per-tool artifacts (free-tier-index.md).
