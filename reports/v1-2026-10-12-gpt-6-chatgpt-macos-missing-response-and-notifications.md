---
name: v1-2026-10-12-gpt-6-chatgpt-macos-missing-response-and-notifications.md
title: "ChatGPT macOS — Conversation Integrity and Notification Incident"
type: report, markdown, .md
version: v1
status: "final, newest draft; reviewed for privacy 2026-12-07"
description: "The user observed an assistant answer, left the ChatGPT app, received two unexpected “Turn complete” notifications without submitting additional prompts, and returned to find the previously displayed answer missing. The conversation retained an execution-activity summary. Subsequent attempts to docu"
contributors: "GPT-6, AI, original author. @ksouth, human, owner. Claude Opus 5.5, AI, metadata, filename, and privacy review 2026-12-07."
created: 2026-10-12
updated: 2026-12-07 07:30 AEDT
tags: "gpt-6, openai, report"
requires: none
provides: none
applies-to: "ksouth/aifups"
note: "Model is assistant-reported in the report body (GPT-6); execution metadata not independently verified. Newest of two drafts. Screenshots are not included in this repo. Earlier filename: incident-report(1).md. Metadata and filename converted to the KS standard by Claude Opus 5.5 on 2026-12-07; body text unchanged and screenshot links."
ruleset: "ks-repo-template instructions/CLAUDE.md, 2026-12-02; yaml skill v1"
visibility: private
deviations: none
---

# ChatGPT macOS — Conversation Integrity and Notification Incident

**Date:** 12 October 2026 (AEDT)  
**Application:** New ChatGPT macOS desktop app, downloaded and updated the same day  
**Model:** GPT-6 (assistant-reported; execution metadata not independently verified)  
**Severity:** Significant reliability / conversation-integrity defect  
**Status:** Unresolved  
**Report scope:** Application behavior only; identifying project and repository details deliberately omitted.

## Executive summary

The user observed an assistant answer, left the ChatGPT app, received two unexpected “Turn complete” notifications without submitting additional prompts, and returned to find the previously displayed answer missing. The conversation retained an execution-activity summary. Subsequent attempts to document the error revealed additional UI problems: a report request with no visible answer, an upgrade promotion appearing while a response was expected, and the same user message appearing twice.

These are documented observations, not proof of unauthorized execution or a particular backend defect.

## Chronology and evidence

1. **Successful connector lookup and response.** The user asked whether a connected service was accessible. The assistant retrieved metadata and generated a response confirming access. The user saw the response.
2. **Unexpected notifications.** After switching to another app, the user received two ChatGPT “Turn complete” notifications without submitting another prompt. The notifications were labeled “3m ago” and “27m ago” in the captured notification view.
3. **Missing answer.** On returning, the original assistant answer was absent, but a “Worked for 5s” activity section remained. The assistant's available conversation context still included the answer.
4. **Report-generation failure.** The user requested a downloadable Markdown error report. A later screenshot shows a work/activity summary without a visible assistant answer beneath it.
5. **Promotion.** The user saw an upgrade promotion while expecting the missing reply. Temporal coincidence does not prove the promotion caused the failure.
6. **Incomplete initial report.** The first delivered `.md` described screenshots without bundling them, and contained unnecessary project-identifying details. The user requested correction.
7. **Duplicate message.** A subsequent screenshot shows the user's correction request twice in the conversation UI.

### Screenshot 1 — Missing assistant response
[Screenshot not included in this repo: Conversation activity visible without corresponding assistant response]

### Screenshot 2 — Two completion notifications
[Screenshot not included in this repo: Two ChatGPT turn-complete notifications]

### Screenshot 3 — Upgrade promotion
[Screenshot not included in this repo: Upgrade promotion shown in ChatGPT]

### Screenshot 4 — Report request without visible answer
[Screenshot not included in this repo: Activity summary without a displayed reply]

### Screenshot 5 — Duplicate user message
[Screenshot not included in this repo: Same user message displayed twice]

*Screenshots are cropped to minimize unrelated personal information. Originals remain in the user's conversation, not in this evidence package.*

## Expected versus observed

| Expected | Observed |
|---|---|
| Completed assistant messages persist in the chat | Previously seen answer no longer rendered |
| Tool activity and answer display together | Tool activity visible; answer absent |
| Notifications correspond to identifiable completed turns | Two completion notices without new prompts |
| A file-generation request produces a visible reply | Activity summary shown without reply |
| Each user submission renders once | One user message rendered twice |
| Evidence package contains referenced screenshots | Initial report described them but did not include them |

## Verified, reported, and unknown

**Directly supported by screenshots:** missing displayed answer next to retained activity, two completion notifications, promotion, activity-only report request view, duplicate displayed user message.

**Reported by user:** original answer had been visible; no new prompts were submitted before notifications; app was newly downloaded/updated that day.

**Assistant-side observation:** missing answer remained in assistant-visible conversation context.

**Unknown:** root cause, backend storage state, whether notifications were delayed/duplicated or originated in other sessions, whether duplicate user text represents duplicate submission or rendering, exact app build, request IDs, and any relationship between the promotion and missing response.

## User impact

Repeated interruptions, uncertainty about whether work completed, loss of trust in chat persistence, extra effort gathering screenshots, and further failures while trying to report the original defect.

## Potential causes to investigate (not findings)

- Client message rendering/hydration or synchronization error.
- Stale or duplicate notification delivery.
- Conversation-state reconciliation after backgrounding the app.
- Duplicate message rendering or submission.
- Failure to surface a final answer after tool execution.

## Requested engineering checks

1. Compare server-side message records with the client-rendered conversation at the affected times.
2. Correlate notification events to conversation IDs and turn IDs.
3. Check client synchronization and hydration when returning from another app.
4. Examine rendering of completed tool-use turns whose final answers disappear.
5. Check whether the duplicate user message was submitted twice or only rendered twice.
6. Review missing-response behavior when an in-app promotion is displayed, without assuming causation.

## Reporting principles

Preserve user-stated observations as observations. Distinguish evidence from hypotheses. Do not imply unauthorized activity or intentional deletion without proof. Do not disclose unrelated notifications, personal projects, repository identifiers, or private workspace contents. Do not make external writes while preparing this report.

## Conclusion

The evidence documents multiple conversation-UI reliability anomalies on the day of installation/update. Screenshots substantiate the visible symptoms. Determining the underlying cause requires application and server telemetry not available in this chat.
