# 01_brand - learn who the owner is

One job: write the brand files that every later step reads. Runs once.

## Inputs
- Working: `questionnaire.md`
- Working: what the owner sends: website, logo, texts, colours, fonts, pictures

## Process
1. If `./kit status` shows `[ ] installed`, say what will be installed (Python packages and a browser, about 1 GB, 3 to 5 minutes, only inside this folder) and ask. After a yes, run `./kit install` in the background and go on with step 2.
2. Send the owner the one message in `questionnaire.md`. They can answer in any order and in any form.
3. Read the website if they gave one. Note its colours, fonts and tone as proposals.
4. If this folder sits inside another project, ask: "May I look in `<exact folder>` for brand files?" After a yes: `./kit import "<folder>" --list`, show what looks useful, then `./kit import "<file>" --why "<reason>"`.
5. Fill `brand/profile.md`, `brand/voice.md` and `brand/tokens.json`. Ask only for what is still missing, 3 questions at most in a message.
6. Fonts are always local files: `./kit import --font "Family:400,700" --font "Other:400"` for Google fonts, all in one command, or import the owner's own font files.
7. No colours or fonts yet? Make 3 palettes and 3 font pairs from **their** answers, draw each as a small picture in `brand/assets/_options/`, and let them click: `./kit pick <list.json>`. Mark none as recommended.

## Outputs
- `profile.md`, `voice.md`, `tokens.json`, `assets/` -> `brand/`

## Check
Show a half-page summary: who, for whom, tone, colours, fonts, weekly supply. The owner says it is right. Then set `status: approved` in `brand/profile.md`.
