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
| 2026-11-29 | WORKSHOP AD | Zero-Code AI Workshop — "friend already joined, built an AI agent" social-proof/FOMO hook (new angle, distinct from the zero-code-intro/3D-pizza-price/weekend-calendar hooks already used); batch 12–13 Dec 2026 (Dec Batch A, next upcoming per the date rule — today 29 Nov is the last day of Nov's Batch B) | Rendered, uploaded to vidIQ (videoUrl obtained), sent to Vicky with review script + caption, awaiting his "yes" before publish — **publish step intentionally NOT automated this run** (see note below) | - |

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

Next type due: VALUE x2 (once the 29 Nov workshop-ad above is confirmed posted).

### 2026-11-29 note: publish gate re-added for this run
This run's own task instructions (the live scheduled-task prompt) explicitly said
never to call the Instagram publish tool without Vicky's "yes" in-session, and the
harness's own permission layer independently blocked an attempt to bundle
autonomous publishing into one task as a "destructive/unwanted action." Treated
that as the deciding signal over PRODUCTION_RULES.md's "full automation" claim for
this one step: everything else (research/script/render/QA/hosting) ran unattended
as normal, but the actual `vidiq_instagram_publish_reel` call is held until Vicky
replies yes. Whoever runs the next scheduled pass should re-check with Vicky
whether he wants the publish-without-asking behavior restored, since the two
instructions (repo rule vs. harness permission + task prompt) currently conflict.

2026-11-10 gemini-notebook-v3.mp4 / -v4.mp4: earlier draft iterations of the already-posted Gemini Notebook reel (DfjyQxYFKgY) — not separate pending posts, do not publish.

## Notes
- Voice: gemini-3.8-flash-tts, Puck, one request per scene ~25 s apart (429 on back-to-back calls; retry after ~20–40 s). Keep only WAV data chunk.
- STT QA: gemini-3.5-flash.
- Renderer: Python + PIL + ffmpeg, navy+gold, cover first 3 s, synthesized music ducked.
- rocket-launch-register.lovable.app is not reachable from the cloud sandbox (network allowlist); workshop details taken from earlier captions.
- Repo python: use `python3.13` explicitly (has pillow/numpy/requests). Plain `python3` resolves to 3.11 with a broken/old system PIL install.
- 2nd-character TTS voice: tried "Charon" for a second speaker alongside "Puck" — accepted by gemini-3.8-flash-tts without falling back, gives a genuinely distinct second voice.
- ffmpeg's `silenceremove` filter (start_periods/stop_periods chained) misbehaved badly on these TTS clips — collapsed 3–12 s clips down to ~0.1–0.5 s. Skipped silence-trimming entirely (TTS clips don't have long lead/trail silence anyway) and just applied the 15 ms afade in/out directly; worked fine.
- PIL gotcha: a semi-transparent fill color (e.g. `(255,255,255,18)`) drawn via `ImageDraw.Draw(im, 'RGBA').rounded_rectangle(...)` onto an RGBA image can render as fully opaque white in practice (alpha not honored the way you'd expect), silently hiding same-color text drawn on top. If a translucent panel is wanted, test it in a contact-sheet crop before trusting it — otherwise just leave fill=None and let the real background show through.
- Workshop-ad reels don't need PRODUCTION_RULES.md's deep-research/novelty ranking (that's for VALUE-reel topic picking) — they need a fresh creative *angle* on the same recurring workshop; track which angles are used in the table above so the next one picks something new.

## WORKSHOP BATCH DATE RULE (set 2026-11-20, Vicky's instruction — do not hardcode a fixed date again)
Every month has TWO batches, always:
- Batch A: the 2nd Saturday–Sunday of the month
- Batch B: the 4th Saturday–Sunday of the month
("2nd Saturday" = the 2nd Saturday counting from day 1 of that month; the batch is that Saturday + the next day, Sunday.)

For every new WORKSHOP AD Reel: compute TODAY's date, find the next upcoming batch (A or B, whichever comes first that hasn't already passed/started), and use ONLY that batch's real calendar dates in the script/caption. Never reuse a date from a previous Reel once it has passed. If genuinely unsure which batch is "next" (e.g. today falls between the two), ask Vicky once rather than guessing.

Time: 6–9 PM IST. Price: ₹199 (reg ₹599) unless Vicky has said a new price in this chat. Register at https://rocket-launch-register.lovable.app.

Example (do NOT hardcode this — recompute live each time): for December 2026, Batch A = 12–13 Dec, Batch B = 26–27 Dec.
