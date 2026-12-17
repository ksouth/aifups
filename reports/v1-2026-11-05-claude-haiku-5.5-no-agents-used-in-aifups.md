---
title: "Error report: no agents used or suggested across the AIfups failure logs"
author: Claude (Haiku 5.5), at the reporter's request
date: 2026-11-05
filename: 2026-11-05-aifups-error-report-no-agent-use-v1.md
model: claude-haiku-5-5
sources: AIfups folder (67 top-level files, 30 pathology files, 4 cleaned files available); past chats searched on 5 November 2026
tags: ai-failures, agents, process, aifups
notes: Version 1. Short report. Counts are from the files available on 5 November 2026. Not committed to the aifups repo.
---

# Error report: no agents used or suggested

**Date of report:** 5 November 2026
**Logs covered:** about three months, August to early November 2026
**Files reviewed:** 97 (67 top-level, 30 pathology; 4 of 30 cleaned files available)

## What happened

Across the logs, the assistant did long, multi-file or multi-step work in one conversation, and nothing in the record shows an agent being used or suggested for it. The work included:

- checking many files and chats by hand, often from summaries
- counting rows and totals that changed between runs
- declaring fixes working without a separate test
- long conversations that repeated, forgot or contradicted themselves

## Numbers

- **66 of 97 files** describe a case where an agent would have helped.
  - 8 files: split work (many items of one kind, done one at a time).
  - 5 files: long conversation that drifted and needed a fresh start.
  - 53 files: a figure, count or claim that needed a separate check.
- **31 of 97 files** do not need an agent: platform faults, or single-step problems one tool call would fix.
- **Pathology project:** 28 of 30 files are agent cases. Work has been running for months without a reliable result.

## Did any past chat suggest agents?

I searched past chats on 5 November 2026. I did not find any conversation where an agent was offered or used for the pathology work, or for the failure logs. Several chats show the same single-thread pattern, including a blood-test tracker that was rebuilt alone after the first version was incomplete.

## What would have helped

- Split by file, with each agent returning one row per item and its source.
- Check every figure against its source, using a separate agent.
- Recount independently, and call a count final only when two counts agree.
- Test each claimed fix from start to finish, with a separate pass or fail.
- Start a fresh agent with a short summary when a conversation starts to drift.

## Limits

- The 66 and 31 figures are from my classification of the files, not from the original transcripts.
- The past-chat search covered the summaries and excerpts it returned, not every message.
