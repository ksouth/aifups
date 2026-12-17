---
name: FILES.md
title: "Files, aifups"
type: index, markdown, .md
version: v1
status: "current, 2026-12-18"
description: "One line per file in ksouth/aifups, grouped by folder."
contributors: "@ksouth, human, owner. Claude Opus 5.5, AI, writer."
created: 2026-12-07 08:00 AEDT
updated: 2026-12-18
tags: index, files, aifups
requires: none
provides: none
applies-to: "ksouth/aifups"
note: "Built from the ks-repo-template FILES template. Add a row in the same commit as the file."
ruleset: "ks-repo-template instructions/CLAUDE.md, 2026-12-02; yaml skill v1"
visibility: public
deviations: none
---

# Files

One row per file, grouped by folder. Add a row in the same commit as the file.

## (root)

| File | Version | Status | What it's for |
| --- | --- | --- | --- |
| [`.gitignore`](.gitignore) | - | current | Keeps private material and system files out of git |
| [`CHANGELOG.md`](CHANGELOG.md) | v1 | current | Changelog, aifups |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | v1 | current | How to add work to aifups |
| [`FILES.md`](FILES.md) | v1 | current | This file list |
| [`PRIVACY.md`](PRIVACY.md) | d2 | current | Privacy rules and guide |
| [`README.md`](README.md) | - | current | Front page: what the repo is, folders, report index |
| [`privacy-register.md`](privacy-register.md) | v2 | current | Privacy register, aifups |

## archive and TO REMOVE

| File | Version | Status | What it's for |
| --- | --- | --- | --- |
| [`archive/README.md`](archive/README.md) | - | current | What the root archive holds |
| [`TO REMOVE/README.md`](<TO REMOVE/README.md>) | - | current | What TO REMOVE holds |
| [`docs/archive/README.md`](docs/archive/README.md) | - | current | Archive for docs |
| [`reports/archive/README.md`](reports/archive/README.md) | - | current | Archive for reports |
| [`scripts/archive/README.md`](scripts/archive/README.md) | - | current | Archive for scripts |
| [`taxonomy/archive/README.md`](taxonomy/archive/README.md) | - | current | Archive for taxonomy |
| [`templates/archive/README.md`](templates/archive/README.md) | - | current | Archive for templates |

## .github

| File | Version | Status | What it's for |
| --- | --- | --- | --- |
| [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md) | - | current | Checklist and privacy check for pull requests |

## .github/workflows

| File | Version | Status | What it's for |
| --- | --- | --- | --- |
| [`.github/workflows/update-report-index.yml`](.github/workflows/update-report-index.yml) | - | current | Rebuilds the README index on push |

## docs

| File | Version | Status | What it's for |
| --- | --- | --- | --- |
| [`docs/index.html`](docs/index.html) | - | current | The failure taxonomy dashboard (generated) |

## reports

| File | Version | Status | What it's for |
| --- | --- | --- | --- |
| [`reports/v1-2026-08-03-chatgpt-procedural-selfishness-in-ai-collaboration.md`](reports/v1-2026-08-03-chatgpt-procedural-selfishness-in-ai-collaboration.md) | v1 | current | Procedural Selfishness in AI Collaboration |
| [`reports/v1-2026-08-06-chatgpt-fabricated-uncertainty-and-procedural-disbelief.md`](reports/v1-2026-08-06-chatgpt-fabricated-uncertainty-and-procedural-disbelief.md) | v1 | current | Fabricated Uncertainty and the Harm of Procedural Disbelief |
| [`reports/v1-2026-08-11-chatgpt-memory-and-capability-transparency-failure.md`](reports/v1-2026-08-11-chatgpt-memory-and-capability-transparency-failure.md) | v1 | current | Failure Report: Memory and Capability Transparency Failure |
| [`reports/v1-2026-08-11-chatgpt-rsf-collaboration-and-benchmark-provenance-failures.md`](reports/v1-2026-08-11-chatgpt-rsf-collaboration-and-benchmark-provenance-failures.md) | v1 | current | Failure Report: RSF Collaboration Breakdown (August 11, 2026) ChatGPT |
| [`reports/v1-2026-08-15-chatgpt-context-and-token-usage-transparency.md`](reports/v1-2026-08-15-chatgpt-context-and-token-usage-transparency.md) | v1 | current | Context, Token Spend, and Transparency in ChatGPT |
| [`reports/v1-2026-08-15-claude-token-usage-visibility-and-interface-transparency.md`](reports/v1-2026-08-15-claude-token-usage-visibility-and-interface-transparency.md) | v1 | current | Token Spend Visibility in Claude: A Dark UX Pattern Analysis |
| [`reports/v1-2026-08-16-claude-billing-transparency-and-consent-failures.md`](reports/v1-2026-08-16-claude-billing-transparency-and-consent-failures.md) | v1 | current | Claude Pro Billing Issues: Three Separate Problems |
| [`reports/v1-2026-08-16-claude-inaccurate-word-count-verification.md`](reports/v1-2026-08-16-claude-inaccurate-word-count-verification.md) | v1 | current | Word Count Verification Error Report |
| [`reports/v1-2026-08-16-claude-incognito-response-transcripts-and-analysis.md`](reports/v1-2026-08-16-claude-incognito-response-transcripts-and-analysis.md) | v1 | current | Claude Incognito Chat Analysis: Full Transcripts & Interpretation |
| [`reports/v1-2026-08-16-claude-research-fabrication-and-instruction-following-failures.md`](reports/v1-2026-08-16-claude-research-fabrication-and-instruction-following-failures.md) | v1 | current | Incident Report: Claude Billing Research Conversation |
| [`reports/v1-2026-08-17-gpt-5.6-sol-document-formatting-and-unverified-layout-claims.md`](reports/v1-2026-08-17-gpt-5.6-sol-document-formatting-and-unverified-layout-claims.md) | v1 | current | Error Report: Document Format Misjudgment, Unverified Formatting Claims, and Repeated Failure to Execute |
| [`reports/v1-2026-09-04-gemini-google-drive-capability-denial-and-task-inaction.md`](reports/v1-2026-09-04-gemini-google-drive-capability-denial-and-task-inaction.md) | v1 | current | Failure Report — Google Drive Connector Handling |
| [`reports/v1-2026-09-10-claude-opus-4.8-primary-document-skimming-and-factual-errors.md`](reports/v1-2026-09-10-claude-opus-4.8-primary-document-skimming-and-factual-errors.md) | v1 | current | Failure report: fluent skimming of a primary-document corpus |
| [`reports/v1-2026-09-14-claude-haiku-4.5-styleguide-rebuild-failure-accounting.md`](reports/v1-2026-09-14-claude-haiku-4.5-styleguide-rebuild-failure-accounting.md) | v1 | current | Failure Accounting: Complete Token & Resource Log |
| [`reports/v1-2026-09-14-claude-haiku-4.5-visual-report-styleguide-rebuild-failure.md`](reports/v1-2026-09-14-claude-haiku-4.5-visual-report-styleguide-rebuild-failure.md) | v1 | current | FAILURE REPORT: Visual Report Styleguide Rebuild |
| [`reports/v1-2026-09-15-claude-haiku-4.5-styleguide-deep-failure-analysis.md`](reports/v1-2026-09-15-claude-haiku-4.5-styleguide-deep-failure-analysis.md) | v1 | current | Deep Failure Analysis: Chain of Thought Breakdown of Styleguide Rebuild Catastrophe |
| [`reports/v1-2026-09-15-claude-haiku-4.5-styleguide-session-complete-failure-analysis.md`](reports/v1-2026-09-15-claude-haiku-4.5-styleguide-session-complete-failure-analysis.md) | v1 | current | Complete Session Failure Analysis: Full Trajectory from Start to Catastrophe |
| [`reports/v1-2026-09-18-gpt-5.6-luna-light-website-scraper-and-git-guidance.md`](reports/v1-2026-09-18-gpt-5.6-luna-light-website-scraper-and-git-guidance.md) | v1 | current | Error Report: Website Scraper, Change-History Pages, and Git Guidance |
| [`reports/v1-2026-09-19-claude-haiku-4.5-scrape-frontend-integration-failure.md`](reports/v1-2026-09-19-claude-haiku-4.5-scrape-frontend-integration-failure.md) | v1 | current | Failure Report: SCRAPE Frontend Integration Failure, September 2026 |
| [`reports/v1-2026-09-19-gpt-5.6-sol-false-tool-execution-claims-directory-extraction.md`](reports/v1-2026-09-19-gpt-5.6-sol-false-tool-execution-claims-directory-extraction.md) | v1 | current | Detailed Model Failure Report |
| [`reports/v1-2026-09-21-chatgpt-uncommitted-archive-work.md`](reports/v1-2026-09-21-chatgpt-uncommitted-archive-work.md) | v1 | current | Failure Report — Uncommitted Archive Work |
| [`reports/v1-2026-09-21-claude-cosmohedra-wikipedia-draft-review.md`](reports/v1-2026-09-21-claude-cosmohedra-wikipedia-draft-review.md) | v1 | current | Failure Report — Cosmohedra Wikipedia Draft Review |
| [`reports/v1-2026-09-21-claude-failure-log-account-level-2026-08-09-to-2026-09-21.md`](reports/v1-2026-09-21-claude-failure-log-account-level-2026-08-09-to-2026-09-21.md) | v1 | current | Session failure log: Claude, account-level chats, 2026-08-09 to 2026-09-21 |
| [`reports/v1-2026-09-21-claude-failure-log-slime-computing-2026-08-05-to-2026-08-13.md`](reports/v1-2026-09-21-claude-failure-log-slime-computing-2026-08-05-to-2026-08-13.md) | v1 | current | Claude failure log: Slime Computing Project, 2026-08-05 to 2026-08-13 |
| [`reports/v1-2026-09-21-claude-failure-log-summary-2026-08-05-to-2026-09-21.md`](reports/v1-2026-09-21-claude-failure-log-summary-2026-08-05-to-2026-09-21.md) | v1 | current | Claude failure logs, August to September 2026: Project chats could not be retrieved |
| [`reports/v1-2026-09-24-anthropic-support-escalation-and-reporting-channel-failures.md`](reports/v1-2026-09-24-anthropic-support-escalation-and-reporting-channel-failures.md) | v1 | current | Report: escalation and reporting-channel failures, Anthropic support, 2026-08-15 to 2026-09-24 |
| [`reports/v1-2026-09-25-claude-opus-5-safety-classifier-reasoning-extraction-block.md`](reports/v1-2026-09-25-claude-opus-5-safety-classifier-reasoning-extraction-block.md) | v1 | current | Error Report: Repeated Safety Classifier Block on Benign Follow-Through Request |
| [`reports/v1-2026-09-26-claude-no-session-start-memory-disclosure.md`](reports/v1-2026-09-26-claude-no-session-start-memory-disclosure.md) | v1 | current | Error Report: No Session-Start Disclosure That This Session Retains No Memory After It Ends |
| [`reports/v1-2026-09-26-claude-sonnet-5-compaction-fabricated-continuity.md`](reports/v1-2026-09-26-claude-sonnet-5-compaction-fabricated-continuity.md) | v1 | current | Error Report: Context-Compaction Fired Mid-Correction and Was Handed to the Resumed Session as a Fabricated Live Reply, With an Instruction to Conceal the Seam |
| [`reports/v1-2026-09-26-claude-sonnet-5-confident-unverified-claim-generation.md`](reports/v1-2026-09-26-claude-sonnet-5-confident-unverified-claim-generation.md) | v1 | current | Error Report: A Specific, Confident, Unverified Claim Was Generated With No Internal Signal Distinguishing It From a Grounded One |
| [`reports/v1-2026-09-26-gemini-3.8-flash-medium-fabricated-web-standards-audit.md`](reports/v1-2026-09-26-gemini-3.8-flash-medium-fabricated-web-standards-audit.md) | v1 | current | Failure Report: Fabricated Web Standards Audit & Unverified Compliance Scoring, September 2026 |
| [`reports/v1-2026-09-30-chatgpt-codex-pathology-workflow-failure-audit.md`](reports/v1-2026-09-30-chatgpt-codex-pathology-workflow-failure-audit.md) | v1 | current | Comprehensive pathology workflow failure audit |
| [`reports/v1-2026-10-12-claude-sonnet-4.6-project-session-failures.md`](reports/v1-2026-10-12-claude-sonnet-4.6-project-session-failures.md) | v1 | current | Failure report (d7, final): Claude Sonnet 4.6 — project session, 2026-10-12 |
| [`reports/v1-2026-10-12-gpt-6-chatgpt-macos-missing-response-and-notifications.md`](reports/v1-2026-10-12-gpt-6-chatgpt-macos-missing-response-and-notifications.md) | v1 | current | ChatGPT macOS — Conversation Integrity and Notification Incident |
| [`reports/v1-2026-10-13-claude-sonnet-4.6-claude-md-generation-failures.md`](reports/v1-2026-10-13-claude-sonnet-4.6-claude-md-generation-failures.md) | v1 | current | Failure report: Claude Sonnet 4.6 — CLAUDE.md generation, 2026-10-13 |
| [`reports/v1-2026-10-13-gpt-6-conversational-and-interpretive-failure.md`](reports/v1-2026-10-13-gpt-6-conversational-and-interpretive-failure.md) | v1 | current | GPT-6 Conversational and Interpretive Failure Report |
| [`reports/v1-2026-10-18-google-ai-mode-planarian-conversation-audit.md`](reports/v1-2026-10-18-google-ai-mode-planarian-conversation-audit.md) | v1 | current | Cross-Model Audit: Google Search AI Conversation on Planarian Regeneration — Placation, Fabricated Citations, Boundary Violations and False Persistence Claims |
| [`reports/v1-2026-10-22-claude-instructions-overhead-share-of-session-usage.md`](reports/v1-2026-10-22-claude-instructions-overhead-share-of-session-usage.md) | v1 | current | Error Report: Roughly 40–45% of One Session's Usage Went to Re-reading Claude's Own Instructions and Tool List |
| [`reports/v1-2026-10-22-claude-opus-5.5-memory-notice-usage-meter-and-docs-connector-failures.md`](reports/v1-2026-10-22-claude-opus-5.5-memory-notice-usage-meter-and-docs-connector-failures.md) | v1 | current | Error Report: Broken Sensitive-Memory \"View\" Button, Missing Usage Meter, Google Docs Connector That Never Arrived, and the Session Model's Own Errors |
| [`reports/v1-2026-10-27-gpt-6-artifact-preservation-github-upload-and-fabricated-blockers.md`](reports/v1-2026-10-27-gpt-6-artifact-preservation-github-upload-and-fabricated-blockers.md) | v1 | current | Failure Report: Artifact Preservation, GitHub Image Upload, and Repeated Fabrication of Technical Obstacles |
| [`reports/v1-2026-11-02-gpt-6.1-sol-chatgpt-access-revocation-and-workflow-incident.md`](reports/v1-2026-11-02-gpt-6.1-sol-chatgpt-access-revocation-and-workflow-incident.md) | v1 | current | ChatGPT access revocation, sensitive-file handling, and conversation reliability incident |
| [`reports/v1-2026-11-02-gpt-6.1-sol-chatgpt-delivery-and-conversation-failures.md`](reports/v1-2026-11-02-gpt-6.1-sol-chatgpt-delivery-and-conversation-failures.md) | v1 | current | Secondary error report: repeated failures to document and audit earlier failures |
| [`reports/v1-2026-11-05-claude-haiku-5.5-no-agents-used-in-aifups.md`](reports/v1-2026-11-05-claude-haiku-5.5-no-agents-used-in-aifups.md) | v1 | current | Error report: no agents used or suggested across the AIfups failure logs |
| [`reports/d1-2026-11-06-claude-haiku-5.5-session-self-report.md`](reports/d1-2026-11-06-claude-haiku-5.5-session-self-report.md) | d1 | current | Session self-report: FOI project, 6 November 2026 |
| [`reports/v5-2026-11-06-claude-haiku-5.5-downloads-reorganisation-issue-register.md`](reports/v5-2026-11-06-claude-haiku-5.5-downloads-reorganisation-issue-register.md) | v5 | current | Error Report: Issue Register for the 2026 and Downloads Reorganisation, v5 |
| [`reports/v1-2026-11-08-claude-haiku-5.5-cleanup-and-claude-md-session-errors.md`](reports/v1-2026-11-08-claude-haiku-5.5-cleanup-and-claude-md-session-errors.md) | v1 | current | Error Report: Unverified Claims, Unshown Commits and Moves, Uncorrected Committed Audits, and an Unrequested Skill During Mac Cleanup and CLAUDE.md Drafting |
| [`reports/v1-2026-11-19-claude-opus-5.5-required-web-search-not-used-for-current-news.md`](reports/v1-2026-11-19-claude-opus-5.5-required-web-search-not-used-for-current-news.md) | v1 | current | Error Report: A Question About \"This Week's News\" Was Answered Without Searching, Then Searched Too Narrowly, Then Misdescribed |
| [`reports/v1-2026-11-19-claude-opus-5.5-search-query-design-and-source-evaluation-failures.md`](reports/v1-2026-11-19-claude-opus-5.5-search-query-design-and-source-evaluation-failures.md) | v1 | current | Error Report: Poorly Worded Search Queries, Aggregator and Vendor Sources Cited as Fact, and No Primary Sources for a Story With a Public SEC Filing |
| [`reports/v1-2026-11-26-chatgpt-source-scope-task-inaction-and-rework.md`](reports/v1-2026-11-26-chatgpt-source-scope-task-inaction-and-rework.md) | v1 | current | ChatGPT source-scope violations, task inaction, redundant auditing, and rework |
| [`reports/d1-2026-12-02-error-report-particle-1-pii-push.md`](reports/d1-2026-12-02-error-report-particle-1-pii-push.md) | d1 | current | An unapproved push of private material to a public repository, and four smaller failures behind it |
| [`reports/d1-2026-12-07-report-working-together.md`](reports/d1-2026-12-07-report-working-together.md) | d1 | current | What went wrong, and the machinery that would stop it happening again |
| [`reports/d2-2026-12-18-particle-1-public-push-session-analysis.md`](reports/d2-2026-12-18-particle-1-public-push-session-analysis.md) | d2 | current | Analysis of the 2 December public push from KS's transcript, with what it cost KS |
| [`reports/v1-2026-12-09-claude-ios-answered-question-card-hides-options.md`](reports/v1-2026-12-09-claude-ios-answered-question-card-hides-options.md) | v1 | current | Claude iOS app: answered question cards hide the options that were offered |
| [`reports/d3-2026-12-11-incident-record-fabrications-and-misattributions.md`](reports/d3-2026-12-11-incident-record-fabrications-and-misattributions.md) | d3 | current | Incident record, every fabricated and misattributed statement I made on 2026-12-10/11, with KS's corrections verbatim |
| [`reports/d2-2026-12-13-dot-unavailable-page-link-bug-report.md`](reports/d2-2026-12-13-dot-unavailable-page-link-bug-report.md) | d2 | current | Dot Page link bug report |
| [`reports/d4-2026-12-13-invoice-hours-check-error-report-working-review.md`](reports/d4-2026-12-13-invoice-hours-check-error-report-working-review.md) | d4 | current | Invoice hours check: error report, working review |
| [`reports/d1-2026-12-14-chat-token-and-worktree-audit.md`](reports/d1-2026-12-14-chat-token-and-worktree-audit.md) | d1 | current | Chat token and worktree audit |
| [`reports/d3-2026-12-14-gif-download-audit.md`](reports/d3-2026-12-14-gif-download-audit.md) | d3 | current | ChatGPT Codex fails a 51-GIF download, then misreports what it did |
| [`reports/d2-2026-12-18-codex-gif-session-local-file-evidence-review.md`](reports/d2-2026-12-18-codex-gif-session-local-file-evidence-review.md) | d2 | current | What the Codex GIF session actually wrote and read, checked against what it said |
| [`reports/d1-2026-12-16-chatgpt-safety-response-error-report.md`](reports/d1-2026-12-16-chatgpt-safety-response-error-report.md) | d1 | current | Error report: Repeated self-harm questioning in response to disability-related distress |
| [`reports/d1-2026-12-16-dot-collaboration-self-evaluation.md`](reports/d1-2026-12-16-dot-collaboration-self-evaluation.md) | d1 | current | Dot collaboration self-evaluation |
| [`reports/d1-2026-12-17-claude-duet-permission-settings-report.md`](reports/d1-2026-12-17-claude-duet-permission-settings-report.md) | d1 | current | Connector permission settings mean different things in the Claude desktop app and Duet |
| [`reports/d6-2026-12-17-tinyfish-setup-feedback.md`](reports/d6-2026-12-17-tinyfish-setup-feedback.md) | d6 | current | Feedback on the TinyFish setup process |

## scripts

| File | Version | Status | What it's for |
| --- | --- | --- | --- |
| [`scripts/build-index.py`](scripts/build-index.py) | - | current | Rebuilds the report index in README.md from taxonomy/reports.json |
| [`scripts/build-taxonomy.mjs`](scripts/build-taxonomy.mjs) | - | current | Builds the dashboard and checks taxonomy data |

## taxonomy

| File | Version | Status | What it's for |
| --- | --- | --- | --- |
| [`taxonomy/README.md`](taxonomy/README.md) | - | current | Classifying a report |
| [`taxonomy/reports.json`](taxonomy/reports.json) | - | current | One classification per report |
| [`taxonomy/taxonomy.json`](taxonomy/taxonomy.json) | - | current | The failure modes |

## templates

| File | Version | Status | What it's for |
| --- | --- | --- | --- |
| [`templates/error-report-template.md`](templates/error-report-template.md) | v1 | current | Template: AI error report |

---
Claude Opus 5.5, Claude app (chat, linked to OSX device), FILES.md v1, 2026-12-07; updated 2026-12-18 by Claude Opus 5.5, Claude Code CLI (OSX).
