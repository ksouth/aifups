---
name: privacy-register.md
title: "Privacy register, aifups"
type: register, Markdown, .md
version: v2
status: "current, 2026-12-18"
description: "What was checked for privacy before each batch of files went into ksouth/aifups, what kind of thing was removed, and what is still open. It names kinds of information, never the information itself."
contributors: "@ksouth, human, owner and decider on every privacy call. Claude Opus 5.5 (claude-opus-5-5), Claude Code CLI on macOS, AI, scribe."
created: 2026-12-18
updated: 2026-12-18
tags: privacy, register, aifups
requires: PRIVACY.md
provides: a record of privacy checks
applies_to: "ksouth/aifups"
authorship_note: "A fresh register, started on 2026-12-18. The earlier register held private detail, so KS had it moved out of the repo folder, and it is not used or quoted here."
---

# Privacy register

One entry per batch of files. Each entry says what was checked, what kind of thing was removed or kept, and what is still open. The rules are in [`PRIVACY.md`](PRIVACY.md).

## A. Standing decisions by KS

1. Not treated as private: KS's own full name, her disability, and the fact that she has children. Her own life, health, and experience are hers to publish.
2. Replaced: her support worker's first name becomes "support worker"; her macOS username and computer name become "localhost".
3. Removed: email addresses, phone numbers, account and user IDs, case and file reference numbers, chat share links, console links, the names of other private people, children's ages and specific details, and legal case details.
4. Kept, at KS's decision: the "Medical History" project name and mentions of NDIS.
5. Nothing goes up with its private history. The old `ksouth/aifups` history is not reused (see section C).

## B. 2026-12-18: fifteen reports added

6. **Checked:** every new file in `reports/` was scanned for emails, phone numbers, local paths and usernames, keys and tokens, long IDs, chat links, IP addresses, street addresses, and KS's surname, then read by Claude where a scan hit.
7. **Changed in the repo copies only** (the originals on KS's computer are unchanged):
   - macOS username and computer name replaced with "localhost" in seven reports;
   - support worker's name replaced in two reports;
   - a chat-platform account ID removed from one report (that report was later moved out of the repo as a duplicate);
   - 22 chat share links replaced with `[REDACTED: ChatGPT chat link]` in one report;
   - a console link removed from one report;
   - case and file reference numbers, legal folder names, one phone number, and two third-party names removed from two November reports, each with a redaction note at the end;
   - the GIF audit was rebuilt (d3) without the browser tab list, app list, browser profile, or KS's email address that the tool had returned.
8. **Held back, not in the repo:** a Google privacy report (children's details) and a dashboard incident report (the failing party isn't named), moved out of the repo folder on 2026-12-18 to KS's local AIfups storage.
8a. The GIF evidence review (d2, 18 December) was written from the Codex session logs with KS's email, tab titles, full session IDs, and the contents of credential files left out.
9. **Leftover scan after the changes:** no usernames, emails, chat links, long IDs, or encoded images found.

## C. Still open

10. The old `ksouth/aifups` on GitHub, which held the 2 December commit with private material, was deleted on 18 December 2026. This repository was then pushed as a new repository with fresh history, and made public the same day at KS's request.
11. `ksouth/aifups-archive` on GitHub is private and was made before the clean-up. It has not been checked and may hold private material.
12. `~/TO-UPLOAD-aifups-2026-12-02` (313 files) and two Claude Docs have not been reviewed. Nothing from them is in the repo.

## Changelog

- **v2, 2026-12-18, Claude Opus 5.5:** new register, started fresh at KS's request. The earlier register was moved out of the repo folder by KS's decision because it held private detail; it is not linked from here.

---
Claude Opus 5.5, Claude Code CLI (OSX), privacy-register.md v2, 2026-12-18.
