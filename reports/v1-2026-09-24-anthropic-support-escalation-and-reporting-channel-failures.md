---
name: v1-2026-09-24-anthropic-support-escalation-and-reporting-channel-failures.md
title: "Report: escalation and reporting-channel failures, Anthropic support, 2026-08-15 to 2026-09-24"
type: report, markdown, .md
version: v1
status: "final, newest draft; reviewed for privacy 2026-12-07"
description: "Between 2026-08-15 and 2026-09-12 the reporter filed four separate issues with Anthropic: two bug reports, one billing dispute and one privacy/security report. Every one was answered by an automated or AI support layer. Three included an explicit promise that a human would take over. From the email "
contributors: "Claude Opus 5, AI, original author. @ksouth, human, owner. Claude Opus 5.5, AI, metadata, filename, and privacy review 2026-12-07."
created: 2026-09-24
updated: 2026-12-07 07:30 AEDT
tags: "anthropic-support, anthropic, report"
requires: none
provides: none
applies-to: "ksouth/aifups"
note: "Compiled by Claude Opus 5 at the reporter's request (source compiled_by field). The failure documented is Anthropic's support process, not a model. Earlier filename: anthropic-escalation-failures-report-2026-09-24.md. Source version/status: unknown/unknown. Metadata and filename converted to the KS standard by Claude Opus 5.5 on 2026-12-07; body text unchanged."
ruleset: "ks-repo-template instructions/CLAUDE.md, 2026-12-02; yaml skill v1"
visibility: private
deviations: none
---

# Escalation and reporting-channel failures

## Summary

Between 2026-08-15 and 2026-09-12 the reporter filed four separate issues with Anthropic: two bug reports, one billing dispute and one privacy/security report. Every one was answered by an automated or AI support layer. Three included an explicit promise that a human would take over. From the email record available, no human reply is visible in any of them.

One report was redirected to Anthropic's bug bounty programme on HackerOne. The reporter signed up there within 17 minutes, was rejected twice by automated identity verification with no reason given, and opened a support ticket that, as of 12 days later, shows no visible reply.

The pattern is not that the reports were rejected. It is that no human is visible at any point in the chain.

## Method and limits

Compiled from the reporter's own email, read with her authorisation.

**A hard limit on one conclusion.** Gmail's thread search returns only the five oldest messages in a thread and does not indicate whether more exist. Four threads here returned exactly five messages, so later replies could exist and be invisible to this method. Every statement below about "no visible reply" is a statement about what this search can see, not proof that nothing was sent. The reporter should confirm by opening each thread.

Everything else below is taken from message headers, dates and snippets in the email record.

## Timeline

### 1. Billing dispute — "Applying existing account credit to subscription fee" (2026-08-15)

- The reporter asked for escalation to someone with account-level access, citing Anthropic's own published documentation.
- Support replied that it could not see account history.
- The reporter wrote that she had requested human escalation multiple times across multiple emails and that the requests had been ignored.
- Support replied explaining that on individual Pro plans, support access works differently.
- The last visible message in the thread is an automated "Rate your conversation" prompt.

### 2. Bug report — "Incognito chats appearing in chat history" (2026-08-15)

- 16:34 — the reporter sends additional screenshots, noting the bug is reproducible.
- 16:36 — support thanks her for the documentation.
- 16:40 — she asks explicitly for escalation to engineering.
- 16:41 — support replies that "a member of our team can look into this further."
- 2026-08-20, five days later — the next visible reply opens: "Claude took a deeper look at your request." The promised team member's answer, as it appears here, came from an AI.

### 3. Loss of conversation history — "URGENT: LOSS OF YEAR OF CONVERSATION HISTORY" (2026-08-28)

- Support acknowledged the loss of roughly a year of conversation history and the absence of an import path.
- A second reply attributed it to a memory-system migration.
- The reporter raised a specific, answerable question: why customers were not emailed about a deadline for downloading their own data.
- Support replied that it had no visibility into whether or how Anthropic communicates such changes.
- The last visible message is, again, "Rate your conversation."

### 4. Privacy/security report — "Incognito Mode Issue" (2026-09-12)

All timestamps UTC, same day.

| Time | Event |
|---|---|
| 14:00 | The reporter emails support@ and security@ with a structured privacy/security report naming the model and app build. |
| 14:01 | `security+noreply@anthropic.com` auto-replies, directing technical vulnerabilities to the bug bounty programme on HackerOne. |
| 14:02 | Support replies: the question is being transitioned "to a human member of our Privacy Team", and "we'll email you when an agent has responded." |
| 14:05 | The reporter adds that incognito sessions have access to her tools, connectors and MCP data, and lists them. |
| 14:05 | The same `security+noreply` auto-reply arrives again, pointing to HackerOne a second time. |

No human reply from the Privacy Team is visible in this thread.

### 5. The redirect: HackerOne (2026-09-12)

Following the instruction in the auto-reply, the reporter attempted to use the bug bounty route.

| Time | Event |
|---|---|
| 14:17 | Confirms her email address with HackerOne. |
| 14:21 | Enables two-factor authentication. |
| 14:34 | Begins identity verification via HackerOne's third-party verification partner. |
| 14:43 | Automated rejection. No reason given. |
| 14:45 | Second attempt. |
| 14:46 | Second automated rejection. No reason given. |
| 14:49 | A support-portal account is created for her. |
| 14:54 | Her ticket is acknowledged: "This message serves as a confirmation of receipt". |
| 14:59 | She emails HackerOne support directly, describing both attempts. |

As of 2026-09-24, twelve days later, no reply to that ticket is visible in the email record.

The effect is a closed loop. Anthropic's security auto-reply routes vulnerability reports to HackerOne. HackerOne's automated identity check rejected the reporter without stating a reason. Her appeal to HackerOne support is unanswered. The report therefore cannot be filed through the channel she was told to use.

## What this adds up to

1. **Four reports, four automated or AI responses.** No human reply is visible in any thread.
2. **Three explicit promises of a human**, on 2026-08-15 (twice, by two support messages) and 2026-09-12 ("we'll email you when an agent has responded"). None visibly kept.
3. **An AI answering a bug report about AI behaviour**, five days later, after a human had been promised.
4. **Answerable questions met with a lack of visibility.** Support could not see her account, could not say whether customers were notified of a data-export deadline, and could not escalate.
5. **Feedback prompts as thread closure.** Two threads end with "Rate your conversation" rather than a resolution.
6. **The redirect leads to a blocked door.** The only route offered for the security report requires an identity check that failed twice with no reason given, with no answer from that platform's support either.
7. **Every one of these reports was made in good faith, with reproduction steps, screenshots and version numbers.** The quality of the reporting is not in question anywhere in the record.

## Requested

- A named human contact for each of the four open threads.
- An answer on the privacy/security report of 2026-09-12, or a working route to file it if HackerOne verification remains blocked.
- An explanation of what the promise of transfer "to a human member of our Privacy Team" means operationally, and what happens when no human follows up.
- Confirmation of whether customers were notified before the data-export deadline that removed a year of conversation history.

## Not verified here

- Whether later replies exist below the five-message limit in any thread.
- Whether any of these reports progressed internally without a reply to the reporter.
- HackerOne's reason for rejecting identity verification. None was given.
