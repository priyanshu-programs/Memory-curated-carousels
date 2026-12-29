# fetch-posts - the four ways to get a carousel

One job: get every slide of each carousel in `library/references/intake.md`. These rules are for the agent.

## 1. Take in the list
1. Ask the owner for the carousels. All links can come in one message. Files go in `library/references/_incoming/`.
2. For each one, ask: **what do you like about it?** The owner may skip this.
3. Add one row per post to `intake.md`: number, link or file, what they like, status `waiting`. The tools fill in the rest. If a post is already saved, say so and leave it out.
4. If there are only files, go to way D. If there are links, show the options.

## 2. Show the options
Show this whole table and let the owner pick. Do not pick for them. One choice can cover all links, or they can choose per link. Ask again in every new session.

| Way | What the owner does | Good | Risk |
|---|---|---|---|
| **A. Links, no login** | pastes the links; may turn on a VPN | least work, no account used | Instagram may block the IP address for a time; some posts come back incomplete |
| **B. Links, burner and VPN** | pastes the links, closes the main accounts, logs in to a burner | can open posts that need a login | the burner can be blocked |
| **C. Screen recording** | records the screen while swiping through the posts | no automation on Instagram | very small text can be a little soft |
| **D. Screenshots or files** | drops the pictures in the folder | sharp, no automation on Instagram | slow for many slides |

Say this with the table: "Instagram's terms ban automated collection, with or without a login. That applies to A and B, not to C and D."

**Never change to another way by yourself.** If a way fails, say what happened, show the ways that are left, and ask.

## Way A: links, no login
1. Ask if the owner wants a VPN on. If yes, do steps 2 and 3 of way B first, and use `./kit fetch --vpn`.
2. If no, run `./kit fetch`.

The tool uses its own clean browser with no account. It fetches 15 posts at most, waits 20 to 45 seconds between them, and stops at the first login page or warning. Run it in the background when there are more than 3 links. Do not run it again after a warning: ask the owner how to get the posts that are left.

## Way B: links, burner and VPN
Do the steps in this order.

1. **Name the account:** "I will use the burner @name. Is that right?" Wait for yes. Never use the main account. Say that a VPN lowers the chance that Instagram connects the burner to the main account, but does not remove it. Say that the burner's login stays in a browser folder on this computer, outside the kit.
2. **Close the main accounts.** Ask the owner to close Instagram in every browser, tab and app on this computer, and on the phone if it uses the same Wi-Fi. Wait until they say it is done.
3. **Check that the VPN is off now.** The tool needs the normal address first, to prove that the VPN changes it. Ask which country they will use. The same country every time is best.
4. **Run** `./kit fetch --vpn --burner NAME` in the background. If the owner's VPN gives a local proxy for one browser only, add `--proxy socks5://127.0.0.1:PORT`.
5. **Pass on what the tool says,** in the chat too: turn on the VPN; log in to the burner in the window that opened; turn off the VPN. The owner types the password. Never ask for it and never type it.
6. **When it ends,** tell the owner the last line of the tool: how many carousels were saved, and that the normal accounts can be opened again. If the tool does not say that, tell them to keep the main accounts closed until the VPN is off.

What the tool does by itself:
- It keeps the normal address in memory only. It never prints or saves it.
- It goes on only when the address is different inside the browser that opens Instagram. It checks again before each post.
- It checks that the account in the window is the burner.
- It only reads. It never likes, follows, comments, saves or sends.
- It stops at the first warning and does not retry.
- It closes the browser first and the VPN second, also after an error.

If it was cut off halfway, `./kit status` says so. Then ask the owner to close the burner window, turn off the VPN, and only then open the main accounts. Delete `library/references/_vpn-open` after that.

## Way C: screen recording
1. Ask the owner to record the screen, swipe through each post and stop for about one second on every slide. The posts must be in the same order as in `intake.md`.
2. Ask how many slides each post has.
3. Put the video in `library/references/_incoming/`. If it is somewhere else, use `./kit import`.
4. Run `./kit take-in library/references/_incoming/VIDEO --counts 10,9 --names account-topic,account-topic --links 1,2`. `--links` are the row numbers in `intake.md`.

## Way D: screenshots or files
1. The owner drops the pictures in `library/references/_incoming/`, in order, best with one folder per post.
2. Run `./kit take-in library/references/_incoming`, with the same options as in way C.

## When `take-in` stops
- **Wrong count:** open `_incoming/_check.png`. Leave out extra pictures with `--drop 3,4`. If a slide is missing, ask for a screenshot of it.
- **Not sure where the slide is:** open `_incoming/_crop-check.png`, read the box, and run again with `--crop x,y,width,height`. Then look at the sheet.
- Never guess a slide, and never draw one that is missing.

## 3. What each post becomes
`library/references/<date>_<account>_<post>/` with `01.png`, `02.png` and so on, `sheet.png`, and `source.md` (link, account, date, way, what the owner likes).

These pictures are for study only. Never use them in a post.

## Check
Look at each sheet yourself first: every slide there, in order, no app buttons, not cut. Then go back to the Check in `CONTEXT.md`.
