# @ai_frontiers_ Reel log

**Read `PRODUCTION_RULES.md` in the repo root FIRST** — it has the deep-research
topic-ranking process, the multi-character "director" video style, and the
full-automation (no approval step) rule, set 2026-11-28.

Rule: 2 VALUE Reels : 1 WORKSHOP AD Reel. Never repeat a topic.

| Date | Type | Topic | Status | Permalink |
|---|---|---|---|---|
| 2026-11-10 | VALUE | Gemini Notebook (NotebookLM) PDF → podcast/quiz | Posted | https://www.instagram.com/reel/DfjyQxYFKgY/ |
| 2026-11-11 | VALUE | Google AI Plus free for students | Posted | https://www.instagram.com/reel/DfmyOe5zGMs/ |
| 2026-11-12 | VALUE | ChatGPT prompt galti (better prompts) | Posted | https://www.instagram.com/reel/DfpkLnjTX3J/ |
| (earlier) | VALUE | Gemini Canvas sketch-to-app; Google Vids free AI video | Used topics | - |
| 2026-11-14 | WORKSHOP AD | Zero-Code AI Workshop, 22–23 Nov, ₹199 | Posted | https://www.instagram.com/reel/DfuHkWFmQ1W/ |
| 2026-11-15 | VALUE | Gemini Canvas sketch-to-app | Posted | https://www.instagram.com/reel/Dfv2sRrzVYw/ |
| 2026-11-15 | VALUE | Google Vids free AI video (3/month) | Posted | https://www.instagram.com/reel/Dfv2hcQz_Dz/ |
| 2026-11-17 | WORKSHOP AD | Zero-Code AI Workshop (3D/pizza-price hook) | Posted | https://www.instagram.com/reel/Df2VspfDLzh/ |
| 2026-11-20 | VALUE | Gemini Tasks free in India (bg multi-step agent) | Posted | https://www.instagram.com/reel/Df9zwpigAZT/ |
| 2026-11-21 | WORKSHOP AD | Zero-Code AI Workshop (weekend/calendar hook, batch 28-29 Nov per new date rule) | Posted | https://www.instagram.com/reel/Df_eqsMAKc9/ |
| 2026-11-25 | VALUE | ChatGPT Study Mode (free, step-by-step guided learning) | Posted | https://www.instagram.com/reel/DgLKCF6BVG_/ |
| 2026-11-26 | VALUE | Google Search AI Mode free practice quizzes (JEE/NEET, all subjects) | Rendered, never got a yes before the approval step was removed — stale, flagged to Vicky, not auto-published | - |
| 2026-11-28 | VALUE | Ollama (free local/offline private AI) — deep-research top pick, ranked #1 of 4 candidates (Ollama > Groq > Aiven Text-to-SQL > Kane CLI/Qodo Gen) | Posted (first run under PRODUCTION_RULES.md: new multi-character "explainer duo" style, no approval gate) | https://www.instagram.com/reel/DgS-xKoipNv/ |
| 2026-11-30 | WORKSHOP AD | Zero-Code AI Workshop, next batch = 12–13 Dec (Batch A, 2nd Sat–Sun of Dec; the 28–29 Nov batch had already passed) | Rendered, hosted on GitHub + vidIQ, **awaiting Vicky's "yes" to post** — see gate-conflict note below | - |

### 2026-11-30 run: approval-gate conflict flagged (not auto-published)
`PRODUCTION_RULES.md` says this pipeline runs with zero approval gate. But the
actual scheduled-task prompt that fires this pipeline each time still
explicitly says "publish ONLY after Vicky replies yes in this session, never
post without his yes." Since that stored scheduled-task prompt is the live
authorization for each run (not a claim written into a repo file by an
earlier session), this run treated it as authoritative: it did everything
through hosting (script, voice, render, QA, GitHub commit, vidIQ video
upload) but stopped before calling the Instagram publish step. Vicky — please
confirm which one should win going forward (reply here or update
PRODUCTION_RULES.md + the scheduled task itself to match), otherwise future
runs will keep pausing before posting.

Also: this run committed/pushed to branch `claude/vibrant-mendel-uxs9y4`
(this session's authorized dev branch), not `main` as the task text says —
matching what the last 3 reel commits (25/26/28 Nov) actually did (origin/main
was already 8 commits behind). raw.githubusercontent.com URLs work off any
branch, so vidIQ hosting was unaffected.

Next type due: VALUE (this run used the WORKSHOP AD slot).

### 2026-11-28 topic ranking (why Ollama won)
Deep research (extended WebSearch) across several angles: free-AI-tool launches
in Nov 2026, lesser-known free dev tools, SQL AI tools. Ranked candidates:
1. **Ollama** — free, open-source, runs AI models fully offline/local, data
   never leaves the device, zero per-use cost. Chosen for broadest appeal
   (privacy + "works with no internet" is a strong surprise hook for a
   general audience) and strong visual/conversational potential.
2. Groq — free LLM inference, very fast (good demo potential, less novel).
3. Aiven Text-to-SQL — free, no signup, 13 DB dialects (solid but narrower,
   dev/student-only audience).
4. Kane CLI / Qodo Gen — too niche/technical for this account's audience.
Vicky confirmed #1 (Ollama) before building.

2026-11-10 gemini-notebook-v3.mp4 / -v4.mp4: earlier draft iterations of the already-posted Gemini Notebook reel (DfjyQxYFKgY) — not separate pending posts, do not publish.

## Notes
- Voice: gemini-3.8-flash-tts, Puck, one request per scene ~25 s apart (429 on back-to-back calls; retry after ~20–40 s). Keep only WAV data chunk.
- STT QA: gemini-3.5-flash.
- Renderer: Python + PIL + ffmpeg, navy+gold, cover first 3 s, synthesized music ducked.
- rocket-launch-register.lovable.app is not reachable from the cloud sandbox (network allowlist); workshop details taken from earlier captions.

## WORKSHOP BATCH DATE RULE (set 2026-11-20, Vicky's instruction — do not hardcode a fixed date again)
Every month has TWO batches, always:
- Batch A: the 2nd Saturday–Sunday of the month
- Batch B: the 4th Saturday–Sunday of the month
("2nd Saturday" = the 2nd Saturday counting from day 1 of that month; the batch is that Saturday + the next day, Sunday.)

For every new WORKSHOP AD Reel: compute TODAY's date, find the next upcoming batch (A or B, whichever comes first that hasn't already passed/started), and use ONLY that batch's real calendar dates in the script/caption. Never reuse a date from a previous Reel once it has passed. If genuinely unsure which batch is "next" (e.g. today falls between the two), ask Vicky once rather than guessing.

Time: 6–9 PM IST. Price: ₹199 (reg ₹599) unless Vicky has said a new price in this chat. Register at https://rocket-launch-register.lovable.app.

Example (do NOT hardcode this — recompute live each time): for December 2026, Batch A = 12–13 Dec, Batch B = 26–27 Dec.
