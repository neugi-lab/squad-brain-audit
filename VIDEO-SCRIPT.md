# Video script — Squad Brain Audit (75 s, 1920x1080)

File: `squad-brain-audit-demo.mp4`. Silent with burned-in captions
(safe for autoplay); every number on screen is from the committed
run receipts in `evidence/`, labeled as real-run artifacts. The
synthetic demo is labeled synthetic. No staged terminal output.

| Time | Visual | Caption / voiceover text |
|---|---|---|
| 0:00-0:06 | Black screen, one huge number | **1,240,892 prompt tokens. One pass. Zero chunking.** Squad Brain Audit |
| 0:06-0:15 | Corpus stats panel | Our agent team wrote 1,025 research verdicts in three weeks. Then the corpus started contradicting itself. 3,738,771 characters. No human reads that. Chunked RAG can't join it. |
| 0:15-0:25 | Pipeline diagram | Assemble everything. Plant canaries. Secret-scan gate. One Savant request. Then verify every quote against its source file. |
| 0:25-0:35 | Real `evidence/stats.json` excerpt, labeled REAL RUN ARTIFACT | The receipt: 1,240,892 prompt tokens, 1,273,899 total, canaries 3/3, 369.5 seconds. |
| 0:35-0:47 | Results grid | 6 new contradictions. Precision 6/6. Quotes 12/12 exact. Picks 56/56 with evidence. Ground-truth recall 8/9, quotes 9/9. |
| 0:47-0:57 | Two verbatim quote pairs | cloudflared: READY in its file, CONDITIONAL in the index. Piper TTS: READY on 8 Dec, CONDITIONAL on 11 Dec. Both sides, quoted verbatim, machine-checked. |
| 0:57-1:07 | Honest-limits panel | Honest limits: one sample, blind recall unmeasured, and attempt one returned zero output until we guarded the reasoning budget. |
| 1:07-1:15 | Demo command + closing | Reproduce the pipeline offline: `python3 demo.py`. Squad Brain Audit — an agent team auditing its own brain. #BuiltWithSavant |

Production notes: rendered with ffmpeg from labeled artifact panels;
faststart MP4 (moov first) for instant web playback; verify with
`ffprobe squad-brain-audit-demo.mp4`.
