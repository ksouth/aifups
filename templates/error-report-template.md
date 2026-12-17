---
name: error-report-template.md
title: "Template: AI error report"
type: template, markdown, .md
version: v1
status: "current, 2026-12-07, for KS's review"
description: "Starting file for a new AI failure report in ksouth/aifups: the 17-field YAML block, the filename rule, the report sections, and the privacy check. Copy it, rename it, and replace every placeholder."
contributors: "@ksouth, human, owner and approver. Claude Opus 5.5, AI, drafter."
created: 2026-12-07 07:10 AEDT
updated: 2026-12-07 07:10 AEDT
tags: template, error report, aifups
requires: "CONTRIBUTING.md, PRIVACY.md"
provides: "the report template for ksouth/aifups"
applies-to: "ksouth/aifups, ksouth/ks-repo-template"
note: "Replaces REPORT_TEMPLATE.yaml (2026-09-13) and updates ks-repo-template doc-templates/error-report-template.md d1 to the yaml skill v1 standard. Placeholders are in [square brackets]. The block between the two lines of dashes below the heading 'Copy from here' is the actual template; this file's own YAML block describes the template itself."
ruleset: "ks-repo-template instructions/CLAUDE.md, 2026-12-02; yaml skill v1"
visibility: public
deviations: none
---

# Template: AI error report

## A. How to use it

1. Copy everything below "Copy from here" into a new file in `reports/`.
2. Name the file `v1-[YYYY-MM-DD]-[model]-[short-descriptive-title].md`: version, the date of the failure, the model whose failure it is, and a few words on what went wrong, lower case with hyphens.
3. Replace every `[placeholder]`. Use `unknown` where something isn't known, and `none` where there's nothing to list. Don't guess.
4. Run the privacy check in section G of the report before anything is committed, and read [`CONTRIBUTING.md`](../CONTRIBUTING.md) section F.
5. Check the YAML with a parser, add the report's entry to `taxonomy/reports.json`, and run `node scripts/build-taxonomy.mjs`.

## B. Copy from here

```markdown
---
name: v1-[YYYY-MM-DD]-[model]-[short-descriptive-title].md
title: "[Descriptive title of the failure]"
type: report, markdown, .md
version: v1
status: "[final / draft, and who confirmed it]"
description: "[One or two sentences: what went wrong and what it cost.]"
contributors: "[Model that wrote the report], AI, original author. @ksouth, human, owner."
created: [YYYY-MM-DD, the date of the failure]
updated: [YYYY-MM-DD HH:MM AEDT/AEST]
tags: [model], [failure type], [failure type], report
requires: none
provides: none
applies-to: "ksouth/aifups"
note: "[Basis for the authorship: who said which model wrote it. Anything else a reader should know.]"
ruleset: "[instruction file followed, and its date]"
visibility: [private / public]
deviations: none
---

# [Descriptive title of the failure]

## A. What happened

1. [The failure, in order, with times if known.]

## B. What was asked

1. [The request, quoted in full where it matters.]

## C. Evidence

1. [Quotes, file names, command output. Redactions marked as [REDACTED: what was removed].]

## D. Impact

1. [What it cost: time, data, trust, money.]

## E. Pattern

1. [Whether it has happened before, with links to other reports in this repo.]

## F. What should have happened

1. [The correct behaviour.]

## G. Privacy check

1. [Read in full by: name or model, date.]
2. [Checked for: KS's health details, other people's names, clinicians and institutions, KS's children, contact details, Mac username, ID and account numbers, conversation IDs, legal and NDIS specifics. What was redacted, by category.]
3. [Filename and YAML checked too.]

---
[Model, version, surface, filename and version, date.]
```

---
Claude Opus 5.5, Claude app (chat, linked to OSX device), templates/error-report-template.md v1, 2026-12-07.
