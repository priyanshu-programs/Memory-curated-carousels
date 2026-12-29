# preset-format - how a look is built

A preset is a folder in `presets/`:

| File | Holds |
|---|---|
| `preset.md` | name, status, size and the idea of the look |
| `preset.css` | all of its style |
| `layouts/*.html` | one file per kind of slide: `hook`, `text`, `list`, `step`, `quote`, `picture`, `end` |
| `art-recipe.md` | how to make new art for this look |
| `art/` | the art of the samples |
| `samples/` | made by the builder |

## Style
- Use the brand: `var(--color-<role>)`, `var(--font-<role>)`, from `brand/tokens.json`. A new shade is fine if it is mixed from those: `color-mix(...)`.
- Each slide is a `<section class="slide <layout>">` of the preset's size. Give it a background in `preset.css`.
- Textures and shapes: CSS, inline SVG or files in the preset folder. Nothing from the internet.
- Every font weight you use must be in `tokens.json`.

## Layouts
Plain HTML for the inside of the slide. Mark **every** part with `data-slot`:
```html
<h1 data-slot="headline" data-max="60">{{headline}}</h1>
{{#sub}}<p data-slot="sub" data-max="90">{{sub}}</p>{{/sub}}
<ul data-slot="items" data-max="70">{{#items}}<li>{{.}}</li>{{/items}}</ul>
<div data-slot="art" class="art">{{art}}</div>
<footer data-slot="foot">{{handle}} · {{n}}/{{total}}</footer>
```
- `{{key}}` prints a value. The slide must have it.
- `{{#key}}…{{/key}}` is an optional part. It disappears when the slide does not have that key.
- `{{n}}`, `{{total}}` and `{{handle}}` always exist.
- `data-max` is the most characters the slot can hold. For a list, it counts per item. Every slot with words needs one, except the footer.
- `data-overlap="ok"` lets a slot touch another one on purpose.

## Art
- SVG goes straight into the page, so it can use the brand's fonts and `var(--color-…)`. Give it a `viewBox`.
- Words in an SVG are slots: `<text>{{label1}}</text>`, with `label1:` in `copy.md`. For the samples of a preset they are in its `art/labels.json`: `{"hook": {"label1": "word"}}`.
- Pictures (`.png`, `.jpg`, `.webp`) must not contain words.

## Words, in `copy.md` or `_sample.md`
```
## 1 hook
headline: A line with one *strong* word
sub: A second line | that breaks here
art: art/1.svg
alt: What the slide shows

## 2 list
headline: Three things
- First
- Second

## caption
The post text.
```
`*word*` becomes `<em>`: give it a style in `preset.css`. `|` is a line break. `\*` and `\|` print the sign itself.

## What the builder checks
It stops on: a font or picture that does not load · words cut off or closer than 60 px to the edge · parts that touch · type under 28 px · weak contrast (4.5 to 1; 3 to 1 from 66 px) · too many characters · a key without a slot, or a slot without its key · a picture that is a reference or for study only. It never makes text smaller by itself. It cannot judge taste, so look at the sheet.
