# @ai_frontiers_ Reel production rules — standing instructions

Set 2026-11-28 by Vicky. These replace any earlier instruction that conflicts
(especially: earlier runs asked Vicky for a "yes" before posting — that gate
is REMOVED per his explicit instruction below). Read this file FIRST, before
`log/reel-log.md`, on every run.

## 1. Topic selection: deep research + ranking (not a quick pick)

Every run, before writing any script:
1. Run several WebSearch calls in **extended** mode (not just "standard") across
   different angles — e.g. a dev/AI-infra concept, a practical tool for
   students/professionals, a brand-new/obscure launch, a workflow trick.
   Shallow, single-search topic picking is NOT enough — go deep: check
   multiple sources, verify the claim is still true/current, and prefer
   topics most people (even in the AI space) don't already know, over
   generic "ChatGPT/Gemini can do X" posts.
2. Compile a short ranked list (3–5 candidates) with, for each: what it is,
   why it's not generic/overdone, how verifiable the facts are, and how well
   it fits a 45–60s vertical Reel.
3. Rank them and pick the top one yourself. Log the ranking (even briefly)
   in `log/reel-log.md` so the reasoning is visible later.
4. Never repeat a topic already in the log table.

## 2. Video style: "senior director" multi-character animated explainer

Modeled on a reference Reel Vicky shared (28 Nov 2026 chat): two or more flat
cartoon mascot characters having a real back-and-forth conversation in front
of a whiteboard panel (tabs, speech bubbles, simple boxes-and-arrows
diagrams), not a single narrator reading captions over stock visuals.

- Renderer: `renderer/explainer-duo/` (`duo.py` has draw_student(),
  draw_teacher(), speech_bubble(), whiteboard()). Extend it with more
  character archetypes as needed (e.g. a third "expert" character, a fourth
  "skeptic") rather than always defaulting to exactly two.
- **Decide the cast size from the topic itself** — 2 characters for a simple
  Q&A topic, 3–4 when the topic naturally has multiple viewpoints (e.g. a
  beginner, an expert, and a skeptic debating a tool). Don't force every
  topic into the same 2-person template.
- Write the dialogue as an actual conversation — interruptions, reactions,
  "wait, so...", not alternating monologue blocks. Think like a director
  blocking a scene: who reacts first, who explains, when the diagram
  appears, when a character nods/laughs/looks confused.
- Still follow the `anthropic-skills:hinglish-reel-dialogue` language rules
  (bolchaal Hindi, English tech words in English, Roman captions, TTS text =
  only spoken words) and the mandatory workshop CTA closing beat.
- Each character needs its own distinct voice. Gemini TTS: try different
  prebuilt voice names per character (e.g. "Puck" for one, another prebuilt
  voice for the second/third) so they don't all sound identical; if a voice
  name is rejected, fall back to Puck for that character and note it in the
  log.

## 3. Full automation — no approval step

Per Vicky's explicit instruction (28 Nov 2026): the ongoing pipeline must run
with **zero intervention from him** — research the topic, rank it, write the
script, render, QA, publish to Instagram, and update the log, all without
waiting for a "yes." This replaces the earlier "send him the video and wait
for yes" step entirely for the **regular recurring pipeline**.

Still never skip:
- The 2 VALUE : 1 WORKSHOP AD ratio, never repeating a topic.
- Claim verification (WebSearch) before stating any fact.
- The workshop batch-date rule below (compute live, never hardcode).
- Updating `log/reel-log.md` with date/type/topic/ranking/permalink.
- Keeping the Gemini key in `.gkey` (chmod 600), never printed/logged.

If something goes wrong mid-run (TTS quota exhausted for good, GitHub repo
not attached to this session, Instagram token expired), stop and send Vicky
a short one-line status — that's a failure report, not a request for
creative approval, so it doesn't need a reply before the *next* run tries
again.

(Note: as of 28 Nov 2026, no scheduled task is actually wired up yet — both
earlier attempts were deleted because they lacked either GitHub repo access
or the vidIQ connector. Vicky needs to create the scheduled task himself
from a claude.ai chat that already has both attached; ask him for the
current prompt text to paste if he needs it again.)

## 4. Workshop batch date rule (unchanged, carried over from reel-log.md)

Every month has TWO batches:
- Batch A: the 2nd Saturday–Sunday of the month
- Batch B: the 4th Saturday–Sunday of the month

Compute today's date, find the next upcoming batch, use only that batch's
real calendar dates. Never hardcode a past date. Time 6–9 PM IST, price ₹199
(reg ₹599) unless Vicky has said otherwise, register at
https://rocket-launch-register.lovable.app.
