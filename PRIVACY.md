---
name: PRIVACY.md
title: Privacy rules and guide
type: guide, markdown, .md
version: d2
status: draft 2, for KS's review, not committed
description: "How private and sensitive material is handled in KS's repos: the rules, the four visibility labels, how to keep the register, and what to do when a rule breaks. The same in every repo; repo-specific records go in privacy-register.md."
contributors: "@ksouth, human, owner and approver. Claude Opus 5.5, AI, drafter."
created: 2026-11-27 01:05 AEDT
updated: 2026-11-27 03:10 AEDT
tags: privacy, rules, guide, labels
requires: instructions/CLAUDE.md, section I
provides: none
applies-to: all of KS's repos
ruleset: instructions/CLAUDE.md, 2026-11-27
visibility: public
deviations: none
note: Draft 2 splits the d1 draft in two. This file holds only the rules and guide, with no repo-specific details, so it can be copied unchanged into every repo from ks-repo-template. Each repo's own records go in its privacy-register.md. Rules 2 and 6 to 10 come from the proposed CLAUDE.md section I, not yet approved.
---

# Privacy rules and guide

This file is the same in every one of KS's repos. It says how private and sensitive material is handled. Each repo's own records, such as which files are private-only and any exceptions, are in that repo's [`privacy-register.md`](privacy-register.md).

## A. The rules

These come from `instructions/CLAUDE.md` in the private repo `ksouth/ks-repo-template`, section I. If this copy and CLAUDE.md differ, CLAUDE.md wins, and this copy gets updated.

1. Check anything that will be published, shared, linked, hosted, committed, pushed, or sent off her machine, and flag any PII, hers or others', before it goes out, including easy-to-miss items like image metadata and account IDs.
2. Flag first, then wait. Raise the flag before the commit, push, or share, not after, and wait for her answer.
3. Don't redact her own life, health, or experience without asking; she sometimes publishes them deliberately.
4. Mark every redaction as `[REDACTED: what was removed]`, so it is visible and searchable.
5. Privacy is urgent but oft forgotten. Raise concerns unprompted. When unsure whether something counts, ask rather than guessing either way.
6. Sensitive material means: health and medical, legal, financial, ID and account numbers, her kids, other people's contact details, and home addresses. Her own life story, art, and opinions are hers to share as she chooses.
7. Every file carries one `visibility` label (section B).
8. Before a commit, push, publish, or share, state which rules apply, any conflict between rules, and any `private-only` or `confidential` material involved, then wait for her answer.
9. When she approves a departure from a rule, log it in the file's `deviations` field and in the repo's register.
10. Order of authority, highest first: her newest instruction in chat; CLAUDE.md; this file; the repo's register; CONTRIBUTING.md; folder readmes; each file's YAML labels. A lower level can be stricter than a higher one, not looser. A conflict means asking her.

## B. Visibility labels

The label says where a file may go, not where it sits now.

| Label | Where it may go | Example |
| --- | --- | --- |
| `public` | Anywhere, including public repos, after the rule 1 check | Templates, guides, this file |
| `private` | Private repos and her own machine. Can go public later, after a check and her yes | Working drafts, handoffs |
| `private-only` | Private repos and her own machine, and stays private even if its repo goes public. Listed in the register | `krystal.md`, the email audit |
| `confidential` | No repo, private ones included. Her machine or the original system only | ID numbers, card numbers, raw medical records |

## C. Keeping the register

1. Each repo has a `privacy-register.md` beside this file. It is the repo's record, not its rules.
2. It holds: the repo's own visibility, any standing approvals from KS, every `private-only` file with the reason, and a log of exceptions and rule breaks.
3. Update it in the same commit as the change it records: a new private-only file, an approved exception, or a rule break.

## D. When a rule breaks

1. Stop the work.
2. Tell KS straight away, in the chat: which rule, which files, and where they went.
3. Log it in the register.
4. Fix it only with her approval. Git keeps history, so fully removing a committed file needs a history rewrite, which needs her explicit yes.

## E. Changing the rules

1. Rules change in CLAUDE.md first, with KS's approval and a changelog entry.
2. Then this file is updated in `ks-repo-template`, and the copies in other repos follow.
3. Then CONTRIBUTING.md and the readmes, in that order.

---
Claude, Opus 5.5, OSX, Claude Desktop, Chat, PRIVACY.md d2, 2026-11-27.
