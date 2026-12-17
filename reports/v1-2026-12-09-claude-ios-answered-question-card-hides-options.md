---
name: v1-2026-12-09-claude-ios-answered-question-card-hides-options.md
title: "Claude iOS app: answered question cards hide the options that were offered"
type: report, markdown, .md
version: v1
status: "draft, awaiting KS's confirmation"
description: "After KS answers a multiple-choice question card in the Claude iOS app, the chat keeps only the question and her chosen answer. The other options and their descriptions disappear, so she can't check a decision against what she was offered."
contributors: "Claude Opus 5.5, AI, original author. @ksouth, human, owner and reporter."
created: 2026-12-09
updated: 2026-12-09 10:13 AEDT
tags: claude, hidden-session-state, ios, question card, report
requires: none
provides: none
applies-to: "ksouth/aifups"
note: "Written by Claude Opus 5.5 in the same session, at KS's request, from her report in chat and two screenshots she took at 10:09 AEDT (IMG_5555.png, IMG_5556.png; not included). Replaces working drafts d1 and d2 of 2026-12-09, which were not in this repo. App version unknown. The failure mode tag is Claude's pick for KS to confirm."
ruleset: "aifups CONTRIBUTING.md v1 and templates/error-report-template.md v1, 2026-12-07; KS user preferences, 2026-12-09"
visibility: private
deviations: none
---

# Claude iOS app: answered question cards hide the options that were offered

## A. What happened

1. On 9 December 2026, during an agent task in the Claude iOS app, Claude asked KS a multiple-choice question using a question card. The card had 3 options, each with a description, and Claude's recommendation was written into the question text.
2. After she answered, the chat kept the question text and the option she chose ("Clone myNDISbackup"). The other 2 options ("MyNDIS/archive (public)" and "Both") and every option's description were gone. (Screenshot IMG_5555.png, 10:09 AEDT.)
3. The activity sheet for that step lists summary lines ("Added repository", "Register repo root", and others), but it doesn't show the options either. (Screenshot IMG_5556.png, 10:09 AEDT.)
4. Earlier question cards in the same session (repo, scope, and method) appear to have the same gap [inference: KS reported it for the card she checked].

## B. What was asked

1. KS, in chat: "Also chat doesn't show full readout of selection choices log note to report error to anthropic".

## C. Evidence

1. Two screenshots taken by KS on her iPhone at 10:09 AEDT: IMG_5555.png (the answered card) and IMG_5556.png (the activity sheet). They are not stored in this repo.
2. The full option list from the question card, as Claude wrote it:
   - "Clone myNDISbackup": fresh clone into ~/code-local/myNDISbackup, then add a new folder (Claude's recommendation, and KS's choice).
   - "MyNDIS/archive (public)": update the existing clone, then add a folder under archive/.
   - "Both": the private backup now, and a copy into MyNDIS/archive later.

## D. Impact

1. KS can't scroll back to see what she was offered, so she can't check a choice against the alternatives later.
2. She can't audit Claude's recommendation against the options it was weighed against, or quote them in notes, handoffs, or reports.
3. The record of each decision in the session is incomplete. Here, Claude had to repeat the options in chat so she could see them.

## E. Pattern

1. No earlier report in this repo covers question cards. Related reports about what the interface hides or misstates are tagged `hidden-session-state` in `taxonomy/reports.json`.

## F. What should have happened

1. An answered question card keeps the full question, every option label and description, and the chosen answer, with the choice marked. A collapsed view with a "show all options" control would also work.
2. To report to Anthropic: use the thumbs-down button on the reply and paste section A, or attach this file.

## G. Privacy check

1. Read in full by: Claude Opus 5.5, 2026-12-09.
2. Checked for: KS's health details, other people's names, clinicians and institutions, KS's children, contact details, Mac username, ID and account numbers, conversation IDs, and legal and NDIS specifics. Nothing redacted. The report names two of KS's repos, ksouth/myNDISbackup (private) and myNDISwiki/MyNDIS (public). Repo names aren't on the CONTRIBUTING.md F2 list; flagged for KS in case the private repo name should come out before this repo goes public.
3. Filename and YAML checked too. YAML parsed.

---
Claude Opus 5.5, Claude iOS app (chat, linked to OSX device), v1-2026-12-09-claude-ios-answered-question-card-hides-options.md v1, 2026-12-09.
