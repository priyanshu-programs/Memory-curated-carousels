# 01_words - from an idea to approved words

One job: open the job, let the owner pick a preset, and get the words approved.

## Inputs
- Working: the owner's idea or script
- Working: `../../brand/profile.md`, `../../brand/voice.md`
- Reference: `../../_shared/craft.md`
- Reference: `../../_shared/writing.md`

Do NOT load: `library/`, other jobs.

## Process
1. Run `./kit new "<short topic>"`. Put the owner's text in `input.md`, unchanged.
2. Fill `job.md`. Purpose, platform and audience come from the profile. Ask only if the owner's message contradicts them. `planned:` is the day it should go out, if they said one.
3. Run `./kit pick --presets jobs/<folder>` in the background. The owner clicks a preset. If only one is ready, it is chosen without a page.
4. Read the preset's `preset.md` for its layouts and text limits. Write `copy.md`:
   - an **idea**: write the slides in the owner's voice
   - a **full script**: divide it over the slides. Do not change words without asking. If a line is too long for its slot, show the owner a shorter one.
5. Write `alt:` for each slide and the `## caption`.
6. Run the text through `writing.md`, and through the humanizer skill if it is installed.

## Outputs
- `job.md`, `input.md`, `copy.md` -> `jobs/<date>_<topic>/`

## Check
Send one message: the brief in one line, then all slides and the caption. One yes approves both. Then run `./kit lock jobs/<folder>`. If the words change later, show the change, wait for a yes and lock again.
