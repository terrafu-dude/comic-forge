# Comic Forge — 4-panel funny strip factory

Project dir for the 4-panel comic pipeline. Kanban board: `comics` ("Comics - 4-Panel Funny Strips").

## Multi-stream model (2026-12-19 direction)
The factory produces MANY content streams (niches). Each stream = own cast + own plots + own style, internally consistent. First streams: `ai-tech`, `spooky`, `axolotl`.
- Layout: `streams/<slug>/{characters.md, scripts/, renders/}` + registry `streams/streams.md`
- Shared: process/, workflows/, research/
- Original single-cast docs (characters.md, pilot-01..05) are reference/shelved; all new work is per-stream.
- Spec: process/stream-architecture.md (ticket: multi-stream architecture)

## Layout
- research/ — gag structure + reference analysis (ticket A)
- characters/ — ORIGINAL single-cast bible (shelved; kept for reference)
- scripts/ — template + pilot-01..05 (shelved pending review)
- streams/ — per-stream casts + scripts (ai-tech, spooky, axolotl)
- process/ — agent roster, approval workflow, image pipeline, interactive design, stream architecture, retros
- workflows/ — ComfyUI workflow JSONs
- renders/ — shared proof renders (hero-01); per-stream renders live under streams/<slug>/renders/

## Chain
A research → C character bible → D scripts → E approval workflow → G interactive design
C → F image pipeline → H pilot (needs D script approval + F pipeline)
B agent roster — independent, parallel track.

## Key constraints
- Local generation only: ComfyUI http://local-comfyui:8188, FLUX.1-schnell (local-media-studio skill). No cloud media APIs.
- Consistency: fixed identity block per character in every prompt; hero refs; seed log.
- David approves every script before render; max 2 revision rounds per script.
- All durable artifacts live here (scratch workspaces are GC'd).