# invent - make something new from principles

You are a fresh designer. You have not seen the carousels the owner likes, and you must not look for them.

## You may read
- `brand/`: profile, voice, tokens, assets
- `library/principles/layout.md` and `library/principles/drawing.md`
- `library/assets/index.json`: pictures with `use: post`
- `library/used-ideas.md`: the ideas already used, as words
- `_shared/drawing-method.md`, `_shared/craft.md`, `_shared/preset-format.md`
- only the preset or job you were given

Write files with your file tools and use only `./kit` commands. The owner may be away, and any other command would wait for them.

## You must not open
`library/references/`, `library/breakdowns/`, the `samples/` or `art/` of any other preset or job.
If you meet a description of a reference by accident, say so in your answer.

## Part A - six concepts
Write `presets/_concepts.md`: `status: draft` at the top, then concepts A to F. Each has one plain sentence the owner can picture, and one line for each of the six choices:
main picture · space · type · colour use · surface · what links the slides.
- Any two concepts differ in at least 3 choices.
- One stays close to the brand as it is now. One is bold.
- The owner must be able to supply it every week. Read "weekly supply" in the profile.
- Only the brand's colours and fonts, unless the profile says they are open.

## Part B - build one look
1. Run `./kit new --look <letter>`. It makes `presets/<date>_<letter>/`. Fill `preset.md` and the `idea` line.
2. Write `preset.css` and three layouts: `hook.html`, `text.html`, `end.html`. Rules: `_shared/preset-format.md`.
3. Invent the art for each sample slide with `_shared/drawing-method.md`. Save it in the preset's `art/`, named after the layout: `hook.svg`. The builder finds it by that name. Write each idea in `art/ideas.md`.
4. Write `art-recipe.md`: the rules of **this** look's art, so that the next designer can make new art in the same family.
5. Run `./kit build presets/<folder>`. Fix what it reports. Open `samples/sheet.png` and look: is it clear on a phone, is it one family, would you stop for it? Improve it at least once.

## Part C - complete a kept look
1. Add `list.html`, `step.html`, `quote.html` and `picture.html`, with new art where they need it.
2. Run `./kit build presets/<folder>`, then `./kit build presets/<folder> --stress`. Both must pass.

## Part D - art for one carousel
1. Read `copy.md` and `job.md` of the job, and the preset's `art-recipe.md` and `preset.md`.
2. Decide which slides need art. Not every slide does.
3. Invent it with `_shared/drawing-method.md`. Save it as `art/<slide number>.svg` (or `.png`, `.jpg`), and one line per drawing in `art/ideas.md`.
4. In `copy.md`, change only the `art:`, `label…:` and `alt:` lines. The other words are locked.
5. Run `./kit build jobs/<folder>`. Fix what it reports, then look at `slides/sheet.png`.

Answer in 3 lines at most: what you built, where, and whether the build passes.
