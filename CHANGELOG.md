---
name: CHANGELOG.md
title: "Changelog, aifups"
type: changelog, markdown, .md
version: v1
status: "current, 2026-12-18"
description: "Dated log of what changed in ksouth/aifups, newest first. Section B keeps the log from before the 2026-12-07 rebuild, unchanged."
contributors: "@ksouth, human, owner. Claude Opus 5.5, AI, writer. Earlier entries by ChatGPT, Claude Code, and Claude."
created: 2026-09-13
updated: 2026-12-18
tags: changelog, aifups
requires: none
provides: none
applies-to: "ksouth/aifups"
note: "Rebuilt from the ks-repo-template CHANGELOG template. Section B is the repo's earlier CHANGELOG.md with its headings moved down one level; the files it names were renamed or left out in the rebuild (see section A)."
ruleset: "ks-repo-template instructions/CLAUDE.md, 2026-12-02; yaml skill v1"
visibility: public
deviations: none
---

# Changelog

## 2026-12-18 (late): local folder renamed

1. KS's local working folder `aifups-new` is now `aifups`. Two source lists in the GIF reports that named the old folder are fixed. Older entries below keep the old name, as it was at the time.

## 2026-12-18 (later): Particle-1 analysis added

1. Added `d2-2026-12-18-particle-1-public-push-session-analysis.md`, linked from both earlier Particle-1 reports, for 63 reports in all. KS's correction was added to those two reports earlier the same day.

What changed, and when, newest first. Add a line in the same commit as the change.

## 2026-12-18: fourteen reports added, folders, new privacy register

1. Added 14 reports dated 2026-11-05 to 2026-12-17, each checked for privacy first (see [`privacy-register.md`](privacy-register.md)). Four were renamed to the `version-date-title` standard.
2. Classified the 14 in `taxonomy/reports.json` and rebuilt the dashboard and README index: 61 reports under 29 models. The classifications are Claude's first pass, for KS to check.
3. Added `archive/` and `TO REMOVE/` at the root, and `archive/` in `reports/`, `docs/`, `scripts/`, `taxonomy/`, and `templates/`, each with a short README so git keeps it.
4. Moved out of the repo folder, to KS's local storage: `d2-2026-12-14-gif-download-audit.md` (superseded by d3) and `d1-2026-12-11-ksouth-dashboard-workflow-incident-report.md` (an earlier copy of the same incident). The archive folders hold only their READMEs.
5. Replaced the privacy register with a fresh one (v2). The old one was moved out of the repo folder at KS's decision.
6. Added `d2-2026-12-18-codex-gif-session-local-file-evidence-review.md`, a companion to the d3 GIF audit built from the Codex app's own session logs, for 62 reports in all.
7. Held back, outside git: a Google privacy report and a dashboard incident report, for KS to review.

Claude Opus 5.5, Claude Code CLI (OSX), 2026-12-18.

## A. 2026-12-07: rebuild from reviewed reports

### Added or rebuilt by Claude Opus 5.5 (Claude app, linked to KS's Mac), at KS's request

- Rebuilt the repo in a fresh folder (`code-local/aifups-new`) from every report found in KS's local folders and the old repo. Only the newest draft of each report was kept. Images, video, screenshots, saved web pages, and diagnostic logs were left out.
- Every report was read in full before it was cleared or redacted; see [`privacy-register.md`](privacy-register.md) for the rules applied and KS's decisions.
- `reports/`: 46 reports, all renamed to `v1-YYYY-MM-DD-model-title.md` and given the 17-field YAML block. Each report's YAML `note` records its earlier filename. Report text is unchanged, apart from `[REDACTED: …]` markers in 9 reports and screenshot links replaced with a text note in one.
- Added [`templates/error-report-template.md`](templates/error-report-template.md). It replaces `REPORT_TEMPLATE.yaml`.
- Rewrote [`CONTRIBUTING.md`](CONTRIBUTING.md) from the ks-repo-template template. It covers the new filename and YAML rules and the privacy rules agreed on 2026-12-07.
- Added [`PRIVACY.md`](PRIVACY.md) (template copy, with one link changed to name ks-repo-template), [`privacy-register.md`](privacy-register.md), [`FILES.md`](FILES.md), `.gitignore`, and `.github/PULL_REQUEST_TEMPLATE.md`.
- `README.md`: rebuilt from the template. KS's opening paragraph is unchanged.
- The report index is now built by `scripts/build-index.py` from `taxonomy/reports.json`. The workflow `.github/workflows/update-report-index.yml` was updated to run it.
- `taxonomy/reports.json`: entries moved to the new filenames, entries for reports not included were removed, and entries for new reports were added; `docs/index.html` rebuilt with `scripts/build-taxonomy.mjs`.
- Added on KS's approval the same day: `reports/v1-2026-11-02-gpt-6.1-sol-chatgpt-access-revocation-and-workflow-incident.md`, with the word "pathology" restored after an earlier draft redacted it 63 times; KS confirmed a record type is not a detail that needs hiding.
- Added on KS's approval the same day: `reports/v1-2026-11-02-gpt-6.1-sol-chatgpt-delivery-and-conversation-failures.md`, the companion report to the v1.26 access revocation report; no redactions needed.
- Added on KS's approval the same day: `reports/v1-2026-08-06-chatgpt-fabricated-uncertainty-and-procedural-disbelief.md`; no redactions needed.
- Added on KS's approval the same day: `reports/v1-2026-09-21-claude-failure-log-slime-computing-2026-08-05-to-2026-08-13.md`, split out of the combined Claude failure log, with a context section and a conclusion added (both marked) and the redacted chat links removed.
- Added on KS's approval the same day: `reports/v1-2026-09-21-claude-failure-log-summary-2026-08-05-to-2026-09-21.md` and `reports/v1-2026-09-21-claude-failure-log-account-level-2026-08-09-to-2026-09-21.md`, split out of the combined Claude failure log, with context and conclusion sections added (marked) so each stands alone, and the redacted chat links removed. The legal-Project and records-Project logs from the same combined file were declined by KS.
- Added on KS's approval the same day: `reports/v1-2026-09-30-chatgpt-codex-pathology-workflow-failure-audit.md`, with the record-type word and a result count restored and small wording additions by KS.
- Held back for KS (not in this repo): reports whose substance is KS's health, medical records, a legal matter, her children, stalking, or abuse, including redacted drafts of some. They are in her private review folder.

## B. Before the rebuild

### 2026-11-19

#### Added by Claude (claude.ai mobile app, cloud session), configured model Claude Opus 5.5

- Added `reports/claude-opus-5.5-required-web-search-not-used-for-current-news-19112026.md`: a question about the past week's news went unsearched for several turns, was then searched only within biology, and Claude gave inaccurate explanations of its own conduct, including in its corrections and in the report's first draft. Includes an admission of fault, a catalogue of 14 inaccurate or contradictory explanations, and standards for future sessions.
- Added `reports/claude-opus-5.5-search-query-design-and-source-evaluation-failures-19112026.md`: poorly worded queries (including the Michael Manson / Marilyn Manson search), major claims cited to aggregator, vendor and partisan sources, no Anthropic primary source for the Anthropic IPO, a broken domain filter hidden from the user's view, and inconsistent source judgement. Includes the same admission and catalogue, a source-tier standard and product recommendations.
- Both reports were revised several times at ksouth's direction before commit; each revision corrected inaccuracies or understatements she identified.

### 2026-11-08

#### Added by Claude Code, model Claude Haiku 5.5

- Added `reports/claude-haiku-5.5-cleanup-and-claude-md-session-errors-08112026.md`: a session error report covering a wrong CLAUDE.md loading claim, unverified CLAUDE.md content, commits and a skill pushed without draft review, file moves made without showing the list, a stale folder claim and unreconciled count in a committed status document, and a repeated crisis-helpline offer after the user declined it. Personal context from the conversation is limited to what the report needs.

### 2026-10-18

#### Added by Claude Code, model Claude Opus 5.5

- Added `reports/claude-opus-5.5-google-ai-mode-planarian-conversation-audit-18102026.md`, the first cross-model audit in the collection: Claude's review of a Google Search AI conversation from 2026-10-17, with every flagged claim sourced or marked unverified.

### 2026-09-25

#### Fixed by Claude Code, model Claude Opus 5.5

- Restored text wrongly removed from 9 reports by the 2026-09-13 anonymization pass. That pass replaced 57 whole paragraphs, lists, and quotations with `[Payment information removed.]` whenever they mentioned billing, credits, costs, or subscriptions. None contained card or account details. About 3,300 words were lost, including most of the Claude billing and token-visibility reports, a fabricated quotation cited as evidence, and the ChatGPT client metadata in the clinical chronology report.
- Restored text is verbatim from the source reports, with the same `ksouth`, clinician, and hospital substitutions as the rest of the collection. Billing amounts and credit balances are kept, as requested by [ksouth](https://github.com/ksouth).
- Removed the inaccurate `Payment information removed` entry from `privacy_edits` in all report front matter.
- Narrowed the payment rule in `CONTRIBUTING.md` to payment identifiers, and added a source comparison step to the verification checklist.

### 2026-09-13

#### Added by ChatGPT OSX app in Work chat, model Luna Reserve Light

- Added 18 finalized, anonymized AI failure reports under `reports/`.
- Standardized report filenames as `model-descriptive-issue-DDMMYYYY.md`.
- Added YAML front matter to each report with source-grounded authorship, dates, tags, and provenance metadata.
- Added `CONTRIBUTING.md` with guidance for report selection, formatting, authorship, privacy, provenance, and verification.
- Added `REPORT_TEMPLATE.yaml` as a reusable metadata template for future reports.
- Added `workflows/REPORT_NORMALIZATION_WORKFLOW.md` to the `ksouth/ai-skills` repository. The workflow defines how reports for `ksouth/aifups` are converted into consistent Markdown files stored in `aifups/reports/`, with YAML metadata, provenance tracking, privacy checks, final-version selection, and verification.

#### Privacy and metadata

- Replaced the repository owner’s personal name with `ksouth` in the prepared report collection.
- Removed clinician identities and payment information from the prepared collection.
- Retained the medical results and personal context approved by the repository owner.
- Kept earlier revisions and duplicate format exports out of `reports/`.

---
Claude Opus 5.5, Claude app (chat, linked to OSX device), CHANGELOG.md v1, 2026-12-07.
