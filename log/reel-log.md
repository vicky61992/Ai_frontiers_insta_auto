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
| 2026-11-30 | WORKSHOP AD | "YouTube free hai, workshop kyun" — dekhna vs khud karna hook, batch 12-13 Dec per date rule | Posted (fully automated, explainer-duo style) | https://www.instagram.com/reel/DgYF_1gqzZD/ |
| 2026-12-01 | VALUE | Gemini Skills replacing Gems (Gems read-only since 17 Nov, fully deleted 17 Dec 2026) — deep-research top pick, ranked #1 of 4 candidates (Gemini Skills > Napkin AI > Krea AI > Opal) | Posted (fully automated, explainer-duo style, two distinct TTS voices) | https://www.instagram.com/reel/DgZE2Q2hYjH/ |
| 2026-12-02 | VALUE | Gemini's free "Career Coach" (resume/cover-letter via Canvas + Gemini Live mock-interview practice, no Pro plan needed) — deep-research top pick, ranked #1 of 4 candidates (Career Coach > Guided Learning > Omni GIF gen > ChatGPT Projects free) | Posted (fully automated, explainer-duo style, Puck/Kore voices) | https://www.instagram.com/reel/Dgbq-nXBQP1/ |
| 2026-12-03 | WORKSHOP AD | "Reels dekh dekh kar AI nahi seekhte" — dekhna vs khud banana hook (new angle, distinct from the 4 earlier workshop-ad hooks), batch 12–13 Dec per date rule, ₹199 | Rendered + sent to Vicky for review (video + cover.jpg + voice.mp3 + script + caption), awaiting his "yes" — **not yet posted**. See note below on the approval-step conflict. | - |

### 2026-12-04 run: pipeline still blocked, no new reel built this run
Checked `vidiq_instagram_my_post_analytics` + `vidiq_social_post_list` —
nothing has posted since the 2 Dec Career Coach reel. The 3 Dec
workshop-ad reel (`reels/2026-12-03-workshop-vs-reels.mp4`) is still sitting
unposted, 2 days now, same approval-step deadlock noted below. Re-extracted
cover.jpg + voice.mp3 from the committed mp4 (the original build's copies
were in a now-gone work dir, never committed) and re-transcribed the audio
with gemini-3.5-flash to reconstruct the Roman script/caption, then
re-sent everything to Vicky asking for yes/no again, and flagged the
PRODUCTION_RULES.md-vs-scheduled-task-prompt conflict to him directly so he
can fix whichever one is wrong.

Deliberately did NOT research/build a new VALUE reel this run — the log's own
rule says the next VALUE reel waits until the 3 Dec workshop ad is posted or
dropped, and stacking a second unapproved draft on top of the first would
just make the backlog worse without fixing the actual blocker (the
approval gate can't be satisfied inside an unattended scheduled run). Next
run: if Vicky has replied yes/no, act on it and then resume the normal
2-VALUE:1-WORKSHOP cadence starting with VALUE #1.

Previous-reel performance (unchanged since 3 Dec check): 2 Dec Career Coach
(Dgbq-nXBQP1) — 1241 views, 16 likes, 2 comments, 13 shares, 34 saves, still
the best-performing recent reel by reach/shares/saves.

### 2026-12-03 note: approval-step conflict (PRODUCTION_RULES.md vs. this run's scheduled-task prompt)
PRODUCTION_RULES.md (28 Nov) says the recurring pipeline should run with zero
approval gate. But the scheduled-task prompt that actually fired this run
explicitly restores the "send Vicky the files + wait for his literal 'yes'
before vidiq_instagram_publish_reel" step. Treated the live scheduled-task
prompt as the more current instruction and did NOT auto-publish. If Vicky
wants full automation back, he should update the scheduled task's stored
prompt (not just this repo file) to drop that step.

### 2026-12-03 build notes (workshop-vs-reels reel)
- Final mp4: `reels/2026-12-03-workshop-vs-reels.mp4`, commit `d116925`,
  pushed to `main`. ffprobe: 1080x1920, 43.7s, AAC audio present — within spec.
- vidIQ upload done ahead of time (`vidiq_video_upload`, uploadId
  `7d80fc37-fcec-4bc3-9b0e-a7dbfe1fcaed`) so publish can happen immediately
  once Vicky says yes — note its returned `videoUrl` is a signed, time-limited
  storage.googleapis.com URL; re-upload from the GitHub raw URL
  (`https://raw.githubusercontent.com/vicky61992/Ai_frontiers_insta_auto/main/reels/2026-12-03-workshop-vs-reels.mp4`)
  if it has expired by the time he replies.
- Lesson for future runs: the build agent's working dir (`work9/`) had no
  `notes.txt` logging whether any TTS/STT retries happened — couldn't confirm
  either way after the fact. Future build agents should drop a short
  `notes.txt` with any retries/fallbacks hit, even if none, so the log can
  record it accurately instead of "undocumented."

### 2026-12-02 topic ranking (why Gemini Career Coach won)
Deep research (extended WebSearch) across several angles: new free AI tool
launches, Gemini free-tier feature changes, hidden ChatGPT tricks, obscure
Nov 2026 launches. Ranked candidates:
1. **Gemini Career Coach** — official gemini.google/in/discover/ai-career-coach
   page confirms: free resume + cover-letter drafting via Canvas, plus
   real-time spoken mock-interview practice via Gemini Live, no Google AI Pro
   required, available in India. Chosen for genuine practical value
   (job-hunting is highly relevant to the account's student/professional
   audience), verifiable facts, and strong visual/demo potential.
2. Gemini "Guided Learning" (free Socratic tutoring, LearnLM) — rejected: too
   close in spirit to the already-posted "ChatGPT Study Mode" reel (25 Nov).
3. Gemini custom GIF generation (Omni 1.2 Flash, launched 20 Nov 2026) —
   rejected: multiple sources confirm it needs a paid Google AI plan and is
   not available in India — would have been a false "free tool" claim.
4. ChatGPT Projects free for all tiers — rejected: actually launched Sept
   2025, not new, already widely covered.
(Canva free AI tools were also considered and rejected as too generic/overdone.)

### 2026-12-01 topic ranking (why Gemini Skills won)
Deep research (extended WebSearch) across several angles: new free AI tool
launches, Gemini/ChatGPT free-tier feature changes, obscure free productivity
tools. Ranked candidates:
1. **Gemini Skills** — Google confirmed (own developers.google.com/opal/faq +
   Google Labs' own X post) that Opal shut down 17 Nov 2026 and Gems are
   being replaced by Skills: Gems went read-only for personal accounts on
   17 Nov 2026 and are fully deleted 17 Dec 2026. Skills are free for all
   personal Google accounts (18+), no subscription, create via
   gemini.google.com → Settings → Skills, invoke with "/skillname" in chat.
   Chosen for genuine urgency (16 days left to save old Gems), verified
   facts, and direct fit with the "Zero-Code AI" workshop branding.
2. Napkin AI — free tier (500 credits/wk, unlimited exports), text-to-visual,
   solid but less urgent/novel.
3. Krea AI — real-time AI image canvas, fun demo but free-tier details
   (commercial use, real-time model access) disputed across sources.
4. Opal — REJECTED: confirmed shut down 17 Nov 2026 (would have been a false
   claim to feature it as a live free tool).
Full automation, no approval step needed (per PRODUCTION_RULES.md) — picked,
built, and posted top-to-bottom in one run.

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

Next type due: VALUE (3 Dec was WORKSHOP AD; next two runs should be VALUE #1 and #2 before another WORKSHOP AD) — but ONLY once the 3 Dec workshop-ad reel above has actually been posted (or explicitly dropped by Vicky); don't let it go stale like the 26 Nov one did.

Previous-Reel performance check (3 Dec run, via vidiq_instagram_my_post_analytics):
2 Dec Career Coach reel (Dgbq-nXBQP1) — 1231 views, 15 likes, 2 comments, 13
shares, 34 saves, 63s, 10.3% avg watched, 65.7% skip rate — a big jump in
reach/shares/saves vs. the ~140-view range of the prior few reels, even
though skip rate is still similar. 1 Dec Gemini Skills reel (DgZE2Q2hYjH) —
141 views, 1 like, 8.7% avg watched, 64.6% skip rate. 30 Nov workshop-ad reel
(DgYF_1gqzZD) — 139 views, 3 likes, 10.2% avg watched, 78.2% skip rate.
Retention is still consistently low (skip rate ~65-78%) but reach/engagement
on the 2 Dec reel broke out of the ~140-view range — worth watching whether
that holds or was a one-off (topic relevance to the student/professional
audience, or an algorithmic push) before changing the format again.

2026-11-10 gemini-notebook-v3.mp4 / -v4.mp4: earlier draft iterations of the already-posted Gemini Notebook reel (DfjyQxYFKgY) — not separate pending posts, do not publish.

## Notes
- Voice: gemini-3.8-flash-tts (fallback gemini-2.5-flash-preview-tts on 429/503),
  Puck for the teacher character, Kore for the student character — Kore was
  accepted (no rejection/fallback needed) for the 1 Dec reel's two-voice cast.
  One request per line/turn, ~25 s apart. Keep only WAV data chunk.
- STT QA: gemini-3.5-flash.
- Renderer: Python + PIL + ffmpeg, navy+gold, cover first 3 s, synthesized music ducked.
  IMPORTANT (found 1 Dec 2026): the sandbox's default `python3` (3.11) has a
  broken system Pillow (apt PIL compiled for a different cpython ABI, so
  `from PIL import Image` fails with "_imaging" ImportError even though
  `import PIL` succeeds). Use `python3.13` (has a working pip-installed
  Pillow 13.0.0) for all PIL/rendering scripts; plain stdlib scripts
  (TTS/music/join, no PIL) are fine under either.
- rocket-launch-register.lovable.app is not reachable from the cloud sandbox (network allowlist); workshop details taken from earlier captions.

## WORKSHOP BATCH DATE RULE (set 2026-11-20, Vicky's instruction — do not hardcode a fixed date again)
Every month has TWO batches, always:
- Batch A: the 2nd Saturday–Sunday of the month
- Batch B: the 4th Saturday–Sunday of the month
("2nd Saturday" = the 2nd Saturday counting from day 1 of that month; the batch is that Saturday + the next day, Sunday.)

For every new WORKSHOP AD Reel: compute TODAY's date, find the next upcoming batch (A or B, whichever comes first that hasn't already passed/started), and use ONLY that batch's real calendar dates in the script/caption. Never reuse a date from a previous Reel once it has passed. If genuinely unsure which batch is "next" (e.g. today falls between the two), ask Vicky once rather than guessing.

Time: 6–9 PM IST. Price: ₹199 (reg ₹599) unless Vicky has said a new price in this chat. Register at https://rocket-launch-register.lovable.app.

Example (do NOT hardcode this — recompute live each time): for December 2026, Batch A = 12–13 Dec, Batch B = 26–27 Dec.
