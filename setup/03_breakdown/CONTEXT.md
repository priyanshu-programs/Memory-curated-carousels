# 03_breakdown - turn references into principles

One job: find out how each carousel works, then write rules that anyone could use without seeing it.

## Inputs
- Working: `../../library/references/intake.md` and one carousel folder at a time
- Working: `checklist.md`
- Working: `../../brand/profile.md`

## Process
1. For each carousel, start one fresh subagent (type `designer` in Claude Code) with this prompt: "Read `setup/03_breakdown/CONTEXT.md` and do steps 2 to 4 for `library/references/<folder>`." Several can run at the same time.
2. Run `./kit measure library/references/<folder>`. It writes `_measure.json`, a copy of each slide with a percent ruler in `_ruler/`, and a blank breakdown in `library/breakdowns/<folder>.md`.
3. Look at the sheet, then at every slide in `_ruler/`. Fill every row of the breakdown. `checklist.md` explains each row. Tag each value `measured`, `seen`, `guess` or `opinion`.
4. Run `./kit measure library/references/<folder> --verify` until it passes.
5. When all are done, the main agent writes two files from the breakdowns: `library/principles/layout.md` and `library/principles/drawing.md`.
   - Write rules, with numbers where you have them: "One idea fills a third of the slide. The rest stays empty."
   - **Never describe an original picture, its subject or its arrangement,** and never name an account. Test each line: could a designer who reads it redraw a reference? Then rewrite it.
   - Put `status: draft` and `updated: <date>` at the top.

## Outputs
- one breakdown per carousel -> `library/breakdowns/`
- `layout.md`, `drawing.md` -> `library/principles/`

## Check
`--verify` passes for every breakdown. The owner reads the one-screen Take / Adapt / Leave summary and agrees. Then set `status: approved` in both principles files. You can combine this message with the concepts of step 05.
