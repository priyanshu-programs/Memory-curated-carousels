# 03_post - files to post, then the record

One job: hand over the final files and note when they went out.

## Inputs
- Working: the job folder with approved slides

## Process
1. Run `./kit export jobs/<folder>`. It writes numbered slides, `caption.txt` with picture credits, and `alt-text.txt`.
2. Give the owner the full path of `final/`, and the caption to copy. They post by hand.
3. When they say "posted", run `./kit posted jobs/<folder> --platform <name>`, with `--date` if it was not today and `--link` if they have it. Post the same carousel on two platforms: run it twice.

## Outputs
- `final/` and the updated `job.md` -> the job folder

## Check
`./kit status --all` shows the job with its date and platform.
