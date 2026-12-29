# carousel-kit

You give it an idea. You get finished carousel slides in your own brand, a caption, and a record of what you posted and when.

It is empty on purpose. It has no style of its own. In the setup it learns your brand and the carousels you like, and then it makes looks for you to choose from.

## What you need
- Windows
- [Claude Code](https://claude.com/claude-code), version 2.1.314 or newer. Codex also works, with the limits below.
- [Python 3.10 or newer](https://www.python.org/downloads/). Tick **Add python.exe to PATH** in the installer.
- About 1 GB of free space

## Start
1. Unzip this folder where you want to keep it.
2. Open **the `carousel-kit` folder itself** in Claude Code. If you put it inside another project, still open this folder, not the project.
3. When Claude Code asks if you trust the folder, say yes. Without that yes, Claude Code may not load the instructions of this kit. If the agent does not seem to know the kit, close the chat, open a new one and type: **read CLAUDE.md, then start setup**
4. Type: **start setup**

## What happens in the setup
You do this once. It has five steps, and you can stop after any of them. Next time, say "continue the setup".

1. You say yes to one install. It takes 3 to 5 minutes and stays inside this folder.
2. You send what you have in one message: what you do and for whom, your website, logo, colours, fonts, texts you like, and what you can supply each week (photos, product shots, or nothing).
3. You paste links to carousels you like, 3 to 8 of them. You choose how the pictures are collected. You can also send a screen recording or screenshots.
4. The agent takes the carousels apart: spacing, type, colour, drawings, why they work, and what fits your brand.
5. You agree on 6 ideas for looks, and then you can walk away. You get a notification when they are ready.
6. You click the looks you want to keep. They become your presets.

## Every carousel after that
Type **new carousel** and your idea, or paste a full script.

You click a look, approve the words, and approve the slides. Then you get numbered pictures, a caption and alt text. You post them yourself and say "posted".

Other things you can say:
- "the drawings feel stale"
- "I want another look"
- "my brand changed"
- "show me my posts"

## What it will not do
- It never posts, likes, follows or sends anything.
- It never copies a picture from a carousel you like. It learns the principles and draws something new.
- It asks before it uses anything outside this folder.

## Good to know
- **The folder rule.** Claude Code blocks its file tools outside this folder, and `import` and `install` always ask you first. The block does not cover other shell commands or MCP servers you have added. There, the agent follows a written rule. Read the prompts before you say yes.
- **Only from this folder.** If you open a parent project instead, the block and the prompts of this kit do not apply.
- **In Codex,** the folder rule is written text only. Codex has its own approval settings.
- **Collecting from Instagram.** Instagram's terms ban automated collection, with or without a login. A screen recording or screenshots avoid that. The agent shows you every way and its risk, and you choose.
- **If you use a burner account,** you log in by hand. That login stays on your computer in `%LOCALAPPDATA%\carousel-kit`, outside this folder. Delete that folder to remove it.
- **Not tested yet:** collecting with a real burner and a real VPN, and a computer that has no Python.
- **If you move the folder,** the install may stop working. Say "start setup" and it repairs itself.
- **To share it,** say "make the zip". The zip never contains your brand, library, presets or jobs.
