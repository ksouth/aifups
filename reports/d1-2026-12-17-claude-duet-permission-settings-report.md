---
name: claude-duet-permission-settings-report
title: Connector permission settings mean different things in the Claude desktop app and Duet
type: report
version: d1
status: draft
description: A user report, written to stand alone without screenshots, showing that the same connector permission settings are labelled and explained differently in the Claude desktop app and Claude Duet on macOS, and that in Duet "Needs approval" appears not to ask at all.
contributors:
  - KS (reporter; all observations, screenshots, and decisions)
  - Claude Opus 5.5 (claude-opus-5-5), Claude Code CLI (scribe; drafted the wording at KS's request)
created: 2026-12-17
updated: 2026-12-17
tags: [claude-desktop, claude-duet, connectors, permissions, auto-mode, memory, tinyfish, user-safety]
requires: unknown
provides: a standalone description of the permission-setting inconsistency, with exact on-screen wording, for Anthropic support and the TinyFish report
applies_to: "Claude desktop app and Claude Duet on macOS, as seen 16–17 December 2026; app version numbers unknown"
authorship_note: Written in KS's first person at her request. Claude drafted the wording from KS's screenshots and descriptions; every quoted on-screen phrase was read from her screenshots. KS reviews and owns the content.
---

# Connector permission settings mean different things in the Claude desktop app and Duet

*Reported by KS, 17 December 2026. Drafted with Claude Opus 5.5 (Claude Code CLI) as scribe.*

This problem is bigger than any one connector. I found it while setting up TinyFish, but it applies to every connector in both apps. It's written so that someone without the screenshots can follow it. Quoted text is copied exactly from the screen.

## A. Summary

1. The Claude desktop app and Claude Duet use the same four permission settings for connector tools, but they explain them differently, and they seem to mean different things.

2. In Duet, "Needs approval" has no explanation at all. The Claude app explains it as "Claude asks before each use, except in Auto mode". As far as I can find, Duet always runs in Auto mode. **So in Duet, "Needs approval" looks like it never asks**, while the label tells the user the opposite.

3. "Always ask" also differs. The Claude app says it asks "even in Auto mode". Duet says it asks "except in briefs, check-ins, and scheduled tasks", which nothing in Duet explains.

## B. What each app says about each setting

4. Both apps offer four settings per connector tool: "Always allow", "Needs approval", "Always ask", and "Blocked". The Claude app also shows "Mixed" when tools in a group differ.

5. Word for word, this is what each app shows for each setting:

| Setting | Claude desktop app (plugin page, Permissions tab, drop-down menu) | Claude Duet (Settings, Connections, connector, "What Claude may do", drop-down menu) |
|---|---|---|
| Always allow | (no description shown) | "Claude can use this tool without asking" |
| Needs approval | "Claude asks before each use, except in Auto mode" | **(no description at all)** |
| Always ask | "Claude asks before each use, even in Auto mode" | "Claude asks every time, except in briefs, check-ins, and scheduled tasks" |
| Blocked | (no description shown) | "This tool is hidden from Claude" |

6. The Claude desktop app's Permissions tab also has this paragraph at the top of the page:

   > "Choose when Claude is allowed to use these tools in Manual mode. In Auto mode, an automated check blocks actions it flags as risky; otherwise, Claude may act without asking, even for tools set to "Needs approval." To have Claude ask in Auto mode too, choose "Always ask" on a tool's row."

7. In the Claude desktop app's normal view, each tool row just says "Needs approval", with no explanation. The Auto mode exception only shows if you open the drop-down menu or scroll to the paragraph at the top. A user glancing at the list would reasonably read "Needs approval" as "Claude will ask me".

8. Nowhere in Duet's connector settings is Auto mode mentioned.

## C. Why Duet's "Needs approval" appears to mean "doesn't ask"

9. As far as I can find, Duet always runs in Auto mode. I found no setting to turn it off, after going through the app settings and asking Duet itself in its "Everything" channel.

10. By the Claude app's own definition (paragraphs 5 and 6), "Needs approval" doesn't ask in Auto mode.

11. Duet gives "Needs approval" no description and never mentions Auto mode (paragraphs 5 and 8).

12. Put together, in Duet "Needs approval" means Claude may use the tool without asking me, apart from whatever an automated check flags. The setting's name says the opposite, and Duet never explains it.

13. Duet's "Always ask" is the only setting that claims to ask every time, and it has its own exception for "briefs, check-ins, and scheduled tasks". I've used Duet daily for hours, and I don't know what a brief or a check-in is, whether I have any running, or how I would be told when one happens.

## D. What happened with TinyFish (the example that exposed this)

14. When TinyFish was first added, every one of its tools was set to "Always ask".

15. At 2:53 am on 17 December 2026, Duet's settings showed every one of TinyFish's 45 tools on "Needs approval", including "All tools", "Top Up Wallet", "Run Web Automation", and "Onboarding: Next Step". [KS: say here whether you changed them, or whether you don't know how they changed.]

16. At 9:36 pm on 16 December, I pasted TinyFish's own setup prompt into a Duet channel. Its sixth step, hidden in folded text, told Claude to save "For anything on the web, use TinyFish …" into my memory. Duet saved it to my account memory as if I had said it. Immediately afterwards, the channel started using TinyFish tools ("Search Web and Current Facts" and "Fetch Web Content") on a task it picked from my memory, without asking me.

17. Duet later told me, in its "Everything" channel, that writing to account memory "never shows you a card", while a message from one channel to another does show an approval card. So the most lasting change, rewriting my account memory, is the one change that needs no approval.

## E. Other problems in the same screens

18. **One click on "All tools" undoes every individual choice.** In Duet, if "All tools" is on "Always ask", choosing "Needs approval" or "Always allow" for "All tools" shows "Also turns off "Always ask" for 45 tools". That one small grey line is the only warning before 45 separate safety choices are overwritten.

19. **The connector's description is cut off.** In the Claude desktop app, TinyFish's description ends mid-sentence: "Browser automation, web scraping, web search and fetch via a cloud browser agent: automate…". I can't read in full what I'm agreeing to.

20. **I can't see what a tool call actually did.** In a Duet channel, clicking a tool-use block (for example "Search Web and Current Facts • TinyFish") only opens that connector's settings. It doesn't show what was searched, which sites were visited, or which files were touched.

21. **The help links go to developer documentation.** The Claude app links connector details to developer and API documentation, which isn't written for everyday users.

22. **Duet's settings window can't be resized.** The settings panel has a fixed width and a forced three-column layout. Long tool names and settings are squeezed and hard to read. I expect this fails accessibility guidelines.

## F. What I'm asking for

23. **One meaning per setting, in every app,** written on the setting itself, not hidden in a drop-down menu.

24. **A real "ask me every time, no exceptions" setting** that works in Duet.

25. **A way to run Duet outside Auto mode,** or at least a clear warning on every setting that Auto mode overrides it.

26. **A plain explanation of briefs, check-ins, and scheduled tasks,** including a list of which ones are running, before they're allowed to skip approval.

27. **An approval card for every change to account memory, rules, or settings,** including changes Claude makes because a connector's or vendor's text told it to.

28. **A safer first run for new connectors:** no broad read/write access during setup, every tool starting on "Always ask", and a clear list of what the connector can do before the user loosens anything.

29. **Tool-use blocks that show what happened** (queries, sites, and files), and help links written for users rather than developers.

30. **A resizable settings window.**

## G. Evidence (KS's screenshots, macOS, 16–17 December 2026)

31. The screenshots I attach where possible. Names are as saved on my Desktop:
   - `needs approval except auto mode claude surface osx.png`: Claude app, drop-down menu with the "except in Auto mode" and "even in Auto mode" wording, plus the paragraph quoted in 6.
   - `needs approval clause osx no details.png`: Claude app's normal view, "Needs approval" with no explanation.
   - `tinyfish truncated description.png`: Claude app, the cut-off description.
   - `needs approval duet inconsistency osx.png`: Duet's drop-down menu, where "Needs approval" has no description.
   - `always ask except!!!! no modify, but tool number pull?.png`: Duet's "Always ask" wording and the "Also turns off "Always ask" for 45 tools" warning.
   - `needs approval duet setting forced window width 3 column osx.png`: Duet's fixed-width, three-column settings window.
   - `Screenshot 2026-12-17 at 2.53.28 am.png`, `2.53.33 am.png`, and `2.53.37 am.png`: Duet, every TinyFish tool on "Needs approval".
   - `Screenshot 2026-12-17 at 9.03.33 pm.png` and `9.03.59 pm.png`: Duet's "Everything" channel on account memory needing no approval card.
   - `tinyfish-report-screenshots/05-duet-pasted-message-folded-agent-picks-task-from-memory.png`: the channel using TinyFish straight after the pasted setup prompt.

## Sources

- KS's screenshots listed in paragraph 31, in `/Users/localhost/Desktop/` and `/Users/localhost/Desktop/tinyfish-report-screenshots/`.
- KS's account of her own use of Duet, given in chat on 17 December 2026 (paragraphs 9, 13, 14, 20, and 22).
- Anthropic, Connector verification: https://claude.com/docs/connectors/verification
- Anthropic Software Directory Policy: https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy
- Companion email to TinyFish and Anthropic: `/Users/localhost/Downloads/d2-2026-12-17-tinyfish-anthropic-email.txt`

## Changelog

- **d1 (17 December 2026):** first draft, built from KS's numbered list request and screenshots. Paragraph 15 has an open question for KS, marked in brackets.
- **Privacy:** no email addresses, account IDs, or third-party names are in this document. Several of the Duet screenshots in paragraph 31 show KS's photo, name, channel names, and a project named after another person. Crop the left sidebar before attaching them.
- **Not verified:** app version numbers; whether Duet truly has no non-Auto mode (based on KS's search and Duet's own answer); and what Duet's "Needs approval" actually does. The conclusion in paragraph 12 follows from the Claude app's definition, not from a test.
