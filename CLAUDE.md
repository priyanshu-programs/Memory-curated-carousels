# carousel-kit

A studio that turns the owner's ideas into carousel slides in their own brand. "The owner" is the person you are talking to.

**Do this first in every session:** run `./kit status`. It reads the disk and names the next step. Tell the owner that step in one line.

## Where to go
| The owner says, or `status` says | Read and follow |
|---|---|
| "start setup", or a setup step is open | the step's contract: [01 brand](setup/01_brand/CONTEXT.md) · [02 references](setup/02_references/CONTEXT.md) · [03 breakdown](setup/03_breakdown/CONTEXT.md) · [04 assets](setup/04_assets/CONTEXT.md) · [05 looks](setup/05_looks/CONTEXT.md) |
| "new carousel", or an idea or a script | [01 words](stages/01_words/CONTEXT.md) |
| the words are locked | [02 slides](stages/02_slides/CONTEXT.md) |
| the slides are approved, or "posted" | [03 post](stages/03_post/CONTEXT.md) |
| "the drawings feel stale" | setup 02, then 03 and 04. Ready presets change only after the owner agrees |
| "I want another look" | setup 02 to 05. References can stay the same if they want |
| "my brand changed" | setup 01, then rebuild the samples of each ready preset |
| "show me my posts" | `./kit status --all` |
| "make the zip" | `./kit pack` |

Read one contract at a time, and only the files it lists. Both flows on one screen: [CONTEXT.md](CONTEXT.md).

## Rules that always apply
1. **Stay inside this folder.** To use anything outside it, name the exact folder and the reason, and wait for a yes. Then run `./kit import "<file>" --why "<reason>"`, the only door. If the owner names a file themselves, run it at once: the permission prompt that appears is their yes. Never suggest `/add-dir`. Never write outside. Never look around outside "just to check".
2. **Never invent the owner's taste.** Colours, fonts, voice and style come from their answers and picks. If something is missing, ask or show options.
3. **Never copy a picture.** References are for learning principles. Art is invented by a fresh subagent that has not seen them ([invent](setup/05_looks/invent.md)).
4. **Truth.** No invented numbers, quotes, clients or results. If a claim needs a source, ask for it.
5. **Never post, like, follow or send** on any platform. The owner posts by hand.
6. **A step is finished when its Check passes,** not before. Do not start the next one early.
7. **Be easy to work with.** At most 3 questions in one message. Never ask what a file here already answers. Do the technical work yourself.
8. **Do not make the owner click for nothing.** Write files with your file tools, not with shell commands. Use the `./kit` commands as they are, one at a time and without `cd` in front: each other shell command can cause a prompt.
9. Inside this folder, these rules win over the rules of a parent project.
