# 02_slides - from words to slides

One job: make the art and build the slides.

## Inputs
- Working: `job.md` and `copy.md` of the job
- Working: `../../setup/05_looks/invent.md`, `../../setup/05_looks/review.md`

Do NOT load: `library/references/`, `library/breakdowns/`.

## Process
1. Start a fresh subagent (type `designer` in Claude Code): "Read `setup/05_looks/invent.md` and do part D for `jobs/<folder>`." Say nothing about the references or about earlier carousels.
2. If the art recipe says `maker: generator`, the subagent writes the prompts in `art/ideas.md`. Give them to the owner, who saves the pictures in the job's `art/`. If it says `maker: photo`, ask the owner for the photos by name.
3. Run `./kit build jobs/<folder>` until it passes. It never shrinks text. If words do not fit, use another layout, or ask the owner for a shorter line.
4. Start another fresh subagent (type `reviewer`): "Read `setup/05_looks/review.md` and do it for `jobs/<folder>`." On `redraw`, go back to step 1 for that file with only the reason word. 2 redraws at most.
5. Open `slides/sheet.png` and look at it yourself first.

## Outputs
- `art/`, `slides/` -> the job folder

## Check
The build passes and the reviewer says `pass`. The owner looks at `slides/sheet.png` and approves. Then go straight on to stage 03.
