# 05_looks - make 6 looks, keep the best

One job: turn brand and principles into presets the owner can reuse.

## Inputs
- Working: `invent.md`, `review.md`
- Working: `../../library/principles/layout.md`
- Working: `../../brand/profile.md`

Do NOT load: `library/references/`, `library/breakdowns/`. The subagents need clean eyes, so tell them nothing about the references.

## Process
In Claude Code, start each fresh subagent below as the type `designer` or `reviewer` (they are in `.claude/agents/`). They never stop to ask for permission. In other tools, use a fresh subagent or a new chat.

1. Write the sample words once, in the owner's voice: `presets/_sample.md`, copied from `_templates/preset/_sample.md`. Every look uses the same words, so the owner compares looks and not texts.
2. Start a fresh subagent: "Read `setup/05_looks/invent.md` and do part A." It writes 6 concepts in `presets/_concepts.md`.
3. Send the owner one message: the Take / Adapt / Leave summary, if it is not approved yet, and the 6 concepts, one line each. Talk it through. Replace what they strike, so that at least 5 remain. Record the yes: `status: approved` in `_concepts.md`.
4. Build one slide of the first look while they are still there, so that any permission prompt comes now. Then tell them: "You can leave. I will notify you."
5. For each concept, start a fresh subagent: "Read `setup/05_looks/invent.md` and do part B for concept <letter>." Several can run at the same time.
6. For each finished look, start a fresh `reviewer`: "Read `setup/05_looks/review.md` and do it for `presets/<folder>`." On `redraw`, start a new part B subagent for that file and add only the file and the reason word. After 2 redraws, leave it and tell the owner.
7. Look at every sheet yourself. Fix what looks broken.
8. Run `./kit notify "Your looks are ready."` When the owner is back, run `./kit pick --looks` in the background. They keep or drop each look and can add a note.
9. One more round if they want: their notes go into `_concepts.md` as new concepts.
10. For each kept look, start a fresh subagent: "Read `setup/05_looks/invent.md` and do part C for `presets/<folder>`." Then review it as in step 6.

## Outputs
- one folder per look -> `presets/`

## Check
The owner sees all the layouts of a kept look, names it and approves it. Then run `./kit ready presets/<folder> "<name>"`.
