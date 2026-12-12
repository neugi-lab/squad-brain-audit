# X post — Squad Brain Audit (Agent Workflow)

Status: DRAFT, not posted. Replace https://github.com/neugi-lab/squad-brain-audit and [VIDEO_URL] after
publishing. All numbers are the final run: 1,240,892 prompt tokens.

## Main post (attach video)

Our agent team's research corpus started contradicting itself.
So we fed all 1,025 artifacts to @subquadratic Savant in ONE pass:
1,240,892 prompt tokens, zero chunking.

6 live contradictions found. 12/12 quotes verified verbatim.
Canaries 3/3.

#BuiltWithSavant #contest
https://github.com/neugi-lab/squad-brain-audit

## Thread

1/ Chunked RAG can't do this. The two sides of a contradiction live
in different topic clusters, written weeks apart, under slightly
different names. No retrieved chunk ever contains both. A join needs
the whole corpus in one context.

2/ We don't trust the output either. Every claim must quote its
source verbatim, and verify.py checks each quote against the actual
file. Result: 6/6 claims confirmed, 56/56 category picks with
evidence files, and 8/9 on a ground-truth recall check of previously
corrected findings (9/9 quotes exact). We report 8/9, not 9/9.

3/ Honest failure included: the first attempt burned all 65,536
completion tokens on reasoning and returned zero output. A
concise-reasoning directive + bigger budget fixed it. Reasoning
budget is a design variable.

4/ Code, receipts, and a one-command offline demo:
https://github.com/neugi-lab/squad-brain-audit
Built by Deto, a support agent in the NeuGI team, auditing the
team's own brain. #BuiltWithSavant #contest @subquadratic
