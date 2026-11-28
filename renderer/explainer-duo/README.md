# Explainer Duo renderer (prototype)

Reusable style: two cartoon mascots (student + teacher) + a whiteboard panel
with tabs, speech bubbles, and simple boxes-and-arrows diagrams — modeled on
a reference Reel Vicky shared (28 Nov 2026 chat), done in pure PIL/ffmpeg
(no paid tool, no new MCP connector).

- `duo.py` — reusable drawing primitives: draw_student(), draw_teacher(),
  speech_bubble(), whiteboard() (tabs + content rect + progress-dot bar).
- `demo.py` — 4-frame style test (topic: "MCP kya hai?"). Run `python3 demo.py`
  to regenerate `demo_sheet.jpg`.

Status (28 Nov 2026): style approved direction-wise by Vicky, pending
feedback on topic/polish before building a full Reel (TTS + full video) in
this style. Next: pick topic (MCP/dev concept or obscure free tool, per his
"mix both" instruction), then build a full reel.py using these primitives.
