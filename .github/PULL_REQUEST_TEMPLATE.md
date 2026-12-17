<!--
name: PULL_REQUEST_TEMPLATE.md
title: Pull request template
type: template, markdown, .md
version: d1
status: draft 1, not yet reviewed by KS
contributors: "@ksouth, human, owner. Claude Opus 5.5, AI, drafter."
created: 2026-11-27 03:20 AEDT
ruleset: instructions/CLAUDE.md, 2026-11-27
visibility: public
note: GitHub fills every new pull request in this repo with the text below. Metadata sits in this comment so it doesn't show in the pull request. Adapted from the NHS England repository template (ksouth/nhs-repository-template, .github/PULL_REQUEST_TEMPLATE.md, MIT licence).
-->

## What changed

<!-- One or two lines. List the files. -->

## Why

<!-- The reason, or the chat or decision record it came from. -->

## Type of change

- [ ] Instruction file (CLAUDE.md, a skill, about-ks)
- [ ] Template or guide
- [ ] New file or folder
- [ ] Fix or tidy-up

## Checklist

- [ ] Follows `CONTRIBUTING.md` and the current `CLAUDE.md`
- [ ] YAML metadata added or updated, including `ruleset`, `visibility`, and `deviations`
- [ ] `FILES.md` and `CHANGELOG.md` updated
- [ ] Instruction file change: all four copies match, and the old version is archived in `aimless/claude-md/`
- [ ] Readme updated if the folder changed

## Privacy check

From `PRIVACY.md`. Tick each, or explain below.

- [ ] Checked for PII, KS's or anyone else's, including image metadata and account IDs (rule 1)
- [ ] Any `private-only` file is listed in `privacy-register.md`, and this repo is private
- [ ] No `confidential` material (ID numbers, card numbers, raw medical records)
- [ ] Any exception is approved by KS and logged in `privacy-register.md`

<!-- Notes on anything not ticked: -->
