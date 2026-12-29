# carousel-kit - both flows on one screen

**Setup, once:** brand → references → breakdown → assets → looks. It ends with one or more ready presets.

| Step | Job | Leaves behind |
|---|---|---|
| `setup/01_brand` | learn who the owner is | `brand/` |
| `setup/02_references` | take in carousels they like | `library/references/` |
| `setup/03_breakdown` | turn them into principles | `library/breakdowns/`, `library/principles/` |
| `setup/04_assets` | find pictures, if they want | `library/assets/` |
| `setup/05_looks` | make 6 looks, keep the best | `presets/` |

**Every carousel:** words → slides → post. One dated folder in `jobs/` holds everything.

| Stage | Job | Check |
|---|---|---|
| `stages/01_words` | brief, preset, words | the owner approves the words |
| `stages/02_slides` | art and slides | the builder, a reviewer, then the owner |
| `stages/03_post` | files to post, then the record | `job.md` has date and place |

- **Stable, the same every run:** `setup/`, `stages/`, `_shared/`, `_templates/`, `_tools/`.
- **The owner's:** `brand/`, `library/`, `presets/`, `jobs/`. They ship empty.
- **Status** is what is on disk. `kit status` reads it. Nothing is kept only in a chat.

## Two exceptions to the ICM form, on purpose
1. `CLAUDE.md` is the entry file and `AGENTS.md` points to it. The usual form is the other way round.
2. Outputs live in the job folder, not in `stages/*/output/`, because one dated folder per carousel is easier to find later.
