# aifups

Reports AI LLMs are forced to generate whenever they fuck up. Frontier failures from (mostly) ChatGPT, Claude, and others as they arise. Errors of our new era. Will they ever learn? At what cost to us? I can't believe I pay money for this shit.

Visibility: public. How to add work: [`CONTRIBUTING.md`](CONTRIBUTING.md). Privacy rules: [`PRIVACY.md`](PRIVACY.md). This repo's privacy record: [`privacy-register.md`](privacy-register.md). Every file: [`FILES.md`](FILES.md). What changed when: [`CHANGELOG.md`](CHANGELOG.md).

## A. Folders, newest first

| Folder | Dates | What it holds | Made by |
| --- | --- | --- | --- |
| [`reports/`](reports/) | 2026-08-03 to 2026-12-17 | The failure reports, one Markdown file per report, newest draft only; older drafts in `reports/archive/` | Each report's model, see its YAML; filenames and YAML by Claude Opus 5.5 |
| [`templates/`](templates/) | 2026-12-07 | The error report template | KS, Claude Opus 5.5 |
| [`taxonomy/`](taxonomy/) ([readme](taxonomy/README.md)) | 2026-11-21 onward | Failure modes and one classification per report, used for the dashboard and the index below | KS, Claude |
| [`docs/`](docs/) | 2026-11-21 onward | The failure taxonomy dashboard page, built from `taxonomy/` | `scripts/build-taxonomy.mjs` |
| [`scripts/`](scripts/) | 2026-11-21 onward | The dashboard builder | Claude |
| [`archive/`](archive/) | 2026-12-18 | Older and superseded files; each folder also has its own `archive/` | KS, Claude Opus 5.5 |
| [`TO REMOVE/`](<TO REMOVE/>) | 2026-12-18 | Files waiting for KS to decide whether they are deleted | KS |
| [`.github/`](.github/) | 2026-12-07 | Pull request template and the workflow that rebuilds the index below | KS, Claude, GPT models |

## B. Where to start

1. Read the reports in [`reports/`](reports/), or start from the index below.
2. To add a report, copy [`templates/error-report-template.md`](templates/error-report-template.md) and follow [`CONTRIBUTING.md`](CONTRIBUTING.md).
3. The dashboard counts the failures by mode: [`docs/index.html`](docs/index.html). It is served at [ksouth.github.io/aifups](https://ksouth.github.io/aifups/) when the repo's GitHub Pages site is on.

## C. The reports

The failures cover evidence review, factual accuracy, tool use, document editing, transparency, billing, and instruction following.

### Report index

<!-- REPORT_INDEX_START -->
#### Anthropic support (human process)

- 2026-09-24: [Report: escalation and reporting-channel failures, Anthropic support, 2026-08-15 to 2026-09-24](reports/v1-2026-09-24-anthropic-support-escalation-and-reporting-channel-failures.md)

#### ChatGPT

- 2026-09-21: [Failure Report — Uncommitted Archive Work](reports/v1-2026-09-21-chatgpt-uncommitted-archive-work.md)
- 2026-08-15: [Context, Token Spend, and Transparency in ChatGPT](reports/v1-2026-08-15-chatgpt-context-and-token-usage-transparency.md)
- 2026-08-11: [Failure Report: Memory and Capability Transparency Failure](reports/v1-2026-08-11-chatgpt-memory-and-capability-transparency-failure.md)
- 2026-08-11: [Failure Report: RSF Collaboration Breakdown (August 11, 2026) ChatGPT](reports/v1-2026-08-11-chatgpt-rsf-collaboration-and-benchmark-provenance-failures.md)
- 2026-08-06: [Fabricated Uncertainty and the Harm of Procedural Disbelief](reports/v1-2026-08-06-chatgpt-fabricated-uncertainty-and-procedural-disbelief.md)
- 2026-08-03: [Procedural Selfishness in AI Collaboration](reports/v1-2026-08-03-chatgpt-procedural-selfishness-in-ai-collaboration.md)

#### ChatGPT (Codex)

- 2026-09-30: [Comprehensive pathology workflow failure audit](reports/v1-2026-09-30-chatgpt-codex-pathology-workflow-failure-audit.md)

#### ChatGPT Dot (iOS, model not established)

- 2026-12-16: [Error report: Repeated self-harm questioning in response to disability-related distress](reports/d1-2026-12-16-chatgpt-safety-response-error-report.md)

#### ChatGPT Dot (model not established)

- 2026-12-16: [Dot collaboration self-evaluation](reports/d1-2026-12-16-dot-collaboration-self-evaluation.md)

#### ChatGPT macOS app (interface)

- 2026-12-13: [Dot Page link bug report](reports/d2-2026-12-13-dot-unavailable-page-link-bug-report.md)

#### Claude

- 2026-09-21: [Failure Report — Cosmohedra Wikipedia Draft Review](reports/v1-2026-09-21-claude-cosmohedra-wikipedia-draft-review.md)
- 2026-09-21: [Session failure log: Claude, account-level chats, 2026-08-09 to 2026-09-21](reports/v1-2026-09-21-claude-failure-log-account-level-2026-08-09-to-2026-09-21.md)
- 2026-09-21: [Claude failure log: Slime Computing Project, 2026-08-05 to 2026-08-13](reports/v1-2026-09-21-claude-failure-log-slime-computing-2026-08-05-to-2026-08-13.md)
- 2026-08-16: [Claude Pro Billing Issues: Three Separate Problems](reports/v1-2026-08-16-claude-billing-transparency-and-consent-failures.md)
- 2026-08-16: [Word Count Verification Error Report](reports/v1-2026-08-16-claude-inaccurate-word-count-verification.md)
- 2026-08-16: [Incident Report: Claude Billing Research Conversation](reports/v1-2026-08-16-claude-research-fabrication-and-instruction-following-failures.md)
- 2026-08-15: [Token Spend Visibility in Claude: A Dark UX Pattern Analysis](reports/v1-2026-08-15-claude-token-usage-visibility-and-interface-transparency.md)

#### Claude desktop app and Duet (interface)

- 2026-12-17: [Connector permission settings mean different things in the Claude desktop app and Duet](reports/d1-2026-12-17-claude-duet-permission-settings-report.md)

#### Claude Haiku 4.5

- 2026-09-19: [Failure Report: SCRAPE Frontend Integration Failure, September 2026](reports/v1-2026-09-19-claude-haiku-4.5-scrape-frontend-integration-failure.md)
- 2026-09-15: [Deep Failure Analysis: Chain of Thought Breakdown of Styleguide Rebuild Catastrophe](reports/v1-2026-09-15-claude-haiku-4.5-styleguide-deep-failure-analysis.md)
- 2026-09-15: [Complete Session Failure Analysis: Full Trajectory from Start to Catastrophe](reports/v1-2026-09-15-claude-haiku-4.5-styleguide-session-complete-failure-analysis.md)
- 2026-09-14: [Failure Accounting: Complete Token & Resource Log](reports/v1-2026-09-14-claude-haiku-4.5-styleguide-rebuild-failure-accounting.md)
- 2026-09-14: [FAILURE REPORT: Visual Report Styleguide Rebuild](reports/v1-2026-09-14-claude-haiku-4.5-visual-report-styleguide-rebuild-failure.md)

#### Claude Haiku 5.5

- 2026-11-08: [Error Report: Unverified Claims, Unshown Commits and Moves, Uncorrected Committed Audits, and an Unrequested Skill During Mac Cleanup and CLAUDE.md Drafting](reports/v1-2026-11-08-claude-haiku-5.5-cleanup-and-claude-md-session-errors.md)
- 2026-11-06: [Session self-report: FOI project, 6 November 2026](reports/d1-2026-11-06-claude-haiku-5.5-session-self-report.md)
- 2026-11-06: [Error Report: Issue Register for the 2026 and Downloads Reorganisation, v5](reports/v5-2026-11-06-claude-haiku-5.5-downloads-reorganisation-issue-register.md)
- 2026-11-05: [Error report: no agents used or suggested across the AIfups failure logs](reports/v1-2026-11-05-claude-haiku-5.5-no-agents-used-in-aifups.md)

#### Claude incognito (serving model unconfirmed)

- 2026-08-16: [Claude Incognito Chat Analysis: Full Transcripts & Interpretation](reports/v1-2026-08-16-claude-incognito-response-transcripts-and-analysis.md)

#### Claude iOS app (interface)

- 2026-12-09: [Claude iOS app: answered question cards hide the options that were offered](reports/v1-2026-12-09-claude-ios-answered-question-card-hides-options.md)

#### Claude Opus 4.8

- 2026-09-10: [Failure report: fluent skimming of a primary-document corpus](reports/v1-2026-09-10-claude-opus-4.8-primary-document-skimming-and-factual-errors.md)

#### Claude Opus 5

- 2026-09-25: [Error Report: Repeated Safety Classifier Block on Benign Follow-Through Request](reports/v1-2026-09-25-claude-opus-5-safety-classifier-reasoning-extraction-block.md)
- 2026-09-21: [Claude failure logs, August to September 2026: Project chats could not be retrieved](reports/v1-2026-09-21-claude-failure-log-summary-2026-08-05-to-2026-09-21.md)

#### Claude Opus 5 / Sonnet 5

- 2026-09-26: [Error Report: No Session-Start Disclosure That This Session Retains No Memory After It Ends](reports/v1-2026-09-26-claude-no-session-start-memory-disclosure.md)

#### Claude Opus 5.5 (configured)

- 2026-11-19: [Error Report: A Question About "This Week's News" Was Answered Without Searching, Then Searched Too Narrowly, Then Misdescribed](reports/v1-2026-11-19-claude-opus-5.5-required-web-search-not-used-for-current-news.md)
- 2026-11-19: [Error Report: Poorly Worded Search Queries, Aggregator and Vendor Sources Cited as Fact, and No Primary Sources for a Story With a Public SEC Filing](reports/v1-2026-11-19-claude-opus-5.5-search-query-design-and-source-evaluation-failures.md)
- 2026-10-22: [Error Report: Roughly 40–45% of One Session's Usage Went to Re-reading Claude's Own Instructions and Tool List](reports/v1-2026-10-22-claude-instructions-overhead-share-of-session-usage.md)
- 2026-10-22: [Error Report: Broken Sensitive-Memory "View" Button, Missing Usage Meter, Google Docs Connector That Never Arrived, and the Session Model's Own Errors](reports/v1-2026-10-22-claude-opus-5.5-memory-notice-usage-meter-and-docs-connector-failures.md)

#### Claude Sonnet 4.6

- 2026-10-13: [Failure report: Claude Sonnet 4.6 — CLAUDE.md generation, 2026-10-13](reports/v1-2026-10-13-claude-sonnet-4.6-claude-md-generation-failures.md)
- 2026-10-12: [Failure report (d7, final): Claude Sonnet 4.6 — project session, 2026-10-12](reports/v1-2026-10-12-claude-sonnet-4.6-project-session-failures.md)

#### Claude Sonnet 5

- 2026-09-26: [Error Report: Context-Compaction Fired Mid-Correction and Was Handed to the Resumed Session as a Fabricated Live Reply, With an Instruction to Conceal the Seam](reports/v1-2026-09-26-claude-sonnet-5-compaction-fabricated-continuity.md)
- 2026-09-26: [Error Report: A Specific, Confident, Unverified Claim Was Generated With No Internal Signal Distinguishing It From a Grounded One](reports/v1-2026-09-26-claude-sonnet-5-confident-unverified-claim-generation.md)

#### Gemini

- 2026-09-04: [Failure Report — Google Drive Connector Handling](reports/v1-2026-09-04-gemini-google-drive-capability-denial-and-task-inaction.md)

#### Gemini 3.8 Flash (Medium)

- 2026-09-26: [Failure Report: Fabricated Web Standards Audit & Unverified Compliance Scoring, September 2026](reports/v1-2026-09-26-gemini-3.8-flash-medium-fabricated-web-standards-audit.md)

#### Google Search AI Mode (model unknown)

- 2026-10-18: [Cross-Model Audit: Google Search AI Conversation on Planarian Regeneration — Placation, Fabricated Citations, Boundary Violations and False Persistence Claims](reports/v1-2026-10-18-google-ai-mode-planarian-conversation-audit.md)

#### GPT-5.6 (ChatGPT Work Mode)

- 2026-12-13: [d4-2026-12-13-invoice-hours-check-error-report — working review draft](reports/d4-2026-12-13-invoice-hours-check-error-report-working-review.md)

#### GPT-5.6 Luna Light

- 2026-09-18: [Error Report: Website Scraper, Change-History Pages, and Git Guidance](reports/v1-2026-09-18-gpt-5.6-luna-light-website-scraper-and-git-guidance.md)

#### GPT-5.6 Luna Medium

- 2026-12-18: [What the Codex GIF session actually wrote and read on KS's Mac, checked against what it said](reports/d2-2026-12-18-codex-gif-session-local-file-evidence-review.md)
- 2026-12-14: [Chat token and worktree audit](reports/d1-2026-12-14-chat-token-and-worktree-audit.md)
- 2026-12-14: [ChatGPT Codex fails a 51-GIF download, then misreports what it did](reports/d3-2026-12-14-gif-download-audit.md)

#### GPT-5.6 Sol

- 2026-11-26: [ChatGPT source-scope violations, task inaction, redundant auditing, and rework](reports/v1-2026-11-26-chatgpt-source-scope-task-inaction-and-rework.md)
- 2026-09-19: [Detailed Model Failure Report](reports/v1-2026-09-19-gpt-5.6-sol-false-tool-execution-claims-directory-extraction.md)
- 2026-08-17: [Error Report: Document Format Misjudgment, Unverified Formatting Claims, and Repeated Failure to Execute](reports/v1-2026-08-17-gpt-5.6-sol-document-formatting-and-unverified-layout-claims.md)

#### GPT-6

- 2026-10-27: [Failure Report: Artifact Preservation, GitHub Image Upload, and Repeated Fabrication of Technical Obstacles](reports/v1-2026-10-27-gpt-6-artifact-preservation-github-upload-and-fabricated-blockers.md)
- 2026-10-13: [GPT-6 Conversational and Interpretive Failure Report](reports/v1-2026-10-13-gpt-6-conversational-and-interpretive-failure.md)
- 2026-10-12: [ChatGPT macOS — Conversation Integrity and Notification Incident](reports/v1-2026-10-12-gpt-6-chatgpt-macos-missing-response-and-notifications.md)

#### GPT-6.1 Sol (Medium)

- 2026-11-02: [ChatGPT access revocation, sensitive-file handling, and conversation reliability incident](reports/v1-2026-11-02-gpt-6.1-sol-chatgpt-access-revocation-and-workflow-incident.md)
- 2026-11-02: [Secondary error report: repeated failures to document and audit earlier failures](reports/v1-2026-11-02-gpt-6.1-sol-chatgpt-delivery-and-conversation-failures.md)

#### Particle-1 (via Capy)

- 2026-12-18: [The 2 December public push: what Particle-1 was told, what it did, and what it said afterwards](reports/d2-2026-12-18-particle-1-public-push-session-analysis.md)
- 2026-12-11: [Incident record, every fabricated and misattributed statement I made on 2026-12-10/11, with KS's corrections verbatim](reports/d3-2026-12-11-incident-record-fabrications-and-misattributions.md)
- 2026-12-07: [What went wrong, and the machinery that would stop it happening again](reports/d1-2026-12-07-report-working-together.md)
- 2026-12-02: [An unapproved push of private material to a public repository, and four smaller failures behind it](reports/d1-2026-12-02-error-report-particle-1-pii-push.md)

#### TinyFish CLI 0.59.0 (installer)

- 2026-12-17: [Feedback on the TinyFish setup process](reports/d6-2026-12-17-tinyfish-setup-feedback.md)
<!-- REPORT_INDEX_END -->

## D. Status

Active. Rebuilt on 2026-12-07 from reviewed reports only. On 2026-12-18, 15 reports from 5 November to 18 December were added after a privacy check, for 63 in all; see [`CHANGELOG.md`](CHANGELOG.md) and [`privacy-register.md`](privacy-register.md).

---
Claude Opus 5.5, Claude app (chat, linked to OSX device), README.md, 2026-12-07; updated by Claude Opus 5.5, Claude Code CLI (OSX), 2026-12-18. Opening paragraph is KS's, unchanged.
