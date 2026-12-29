# 04_assets - find pictures that fit, if the owner wants

One job: build a small shelf of pictures the owner picked. Optional.

## Inputs
- Working: `../../brand/profile.md`, `../../brand/tokens.json`
- Working: `../../library/principles/layout.md`, `../../library/principles/drawing.md`

Do NOT load: `library/references/`, `library/breakdowns/`.

## Process
1. Ask: "Shall I search the web for pictures that fit your brand and topics?" Name the sites. On a no, write `skipped: <date>` as the first line of `library/assets/README.md` and stop.
2. Search in this order:
   - **Can be used in posts:** Openverse (filter: commercial use and changes allowed), Unsplash, Pexels, museum open-access collections.
   - **For study only:** Pinterest, Behance and similar. First tell the owner: "These sites' terms ban automated collection, and the pictures belong to someone. I use them only to learn from."
   - Use the Scrapling server if it is installed, else web search and the browser. No logins.
3. Save 12 to 24 candidates in `library/assets/_candidates/` and list them in `library/assets/_candidates/candidates.json`:
   `[{"file": "a.jpg", "page": "https://…", "author": "…", "licence": "…", "credit": "text to print, or empty", "use": "post", "why": "one line"}]`
   `use` is `post` only when you read the licence on the picture's own page and it allows commercial use and changes. In every other case it is `study`.
4. Run `./kit pick --assets` in the background. The owner clicks what they like.

## Outputs
- the picked pictures and `index.json` -> `library/assets/`

## Check
The owner has clicked and saved. `library/assets/index.json` lists each picture with its licence.
