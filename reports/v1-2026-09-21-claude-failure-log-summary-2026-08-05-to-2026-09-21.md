---
name: v1-2026-09-21-claude-failure-log-summary-2026-08-05-to-2026-09-21.md
title: "Claude failure logs, August to September 2026: Project chats could not be retrieved"
type: report, markdown, .md
version: v1
status: "final; approved for this repo by KS 2026-12-07"
description: "Summary of five Claude failure logs (52 sessions, 31 with model errors) and the platform failure behind their gaps: chat retrieval returned nothing in three Projects whose chats were visible in the sidebar."
contributors: "Claude Opus 5, AI, original author of the index and logs. @ksouth, human, owner. Claude Opus 5.5, AI, sections A to D, split, formatting, metadata, and privacy review 2026-12-07."
created: 2026-09-21
updated: 2026-12-07 15:50 AEDT
tags: "claude, anthropic, failure-log, hidden-session-state, research-without-checking, report"
requires: none
provides: none
applies-to: "ksouth/aifups"
note: "Sections A to D written by Claude Opus 5.5 on 2026-12-07 at KS's request, to state the issue, expected result, outcome, and why it matters; every fact in them is taken from the original index and logs, with sources given inline. Section E is the original combined index (Claude Opus 5, 2026-09-21) and the original Medical History log, unchanged apart from removing shell-join artefacts and turning a mid-file YAML block into a list. The legal-Project and records-Project logs were declined for this repo by KS on 2026-12-07; their rows and pattern references stay in the original index. Draft paragraph numbers removed in this final version. Approved for this repo by KS, 2026-12-07."
ruleset: "ks-repo-template instructions/CLAUDE.md, 2026-12-02; yaml skill v1"
visibility: private
deviations: none
---

# Claude failure logs, August to September 2026: Project chats could not be retrieved

## A. What this is

On 2026-09-21, KS asked Claude (Claude Opus 5) for a dated record of the failures across her Claude chats, for a refund request and for this archive. [Source: the account-level log's metadata, `purpose` field.]

Claude's past-chat tools only see chats in the current session's scope. A chat outside Projects cannot see chats inside Projects, and a chat inside a Project sees only that Project's chats. [Source: the account-level log, "Method and limits"; the Medical History log, "Scope".] So one log was made per place: the account-level chats, and one for each Project KS ran it in.

This file holds the summary of those logs and the failure that made them incomplete. Two of the full logs are in this repo:
- account-level (non-Project) chats: [`v1-2026-09-21-claude-failure-log-account-level-2026-08-09-to-2026-09-21.md`](v1-2026-09-21-claude-failure-log-account-level-2026-08-09-to-2026-09-21.md)
- the Slime Computing Project: [`v1-2026-09-21-claude-failure-log-slime-computing-2026-08-05-to-2026-08-13.md`](v1-2026-09-21-claude-failure-log-slime-computing-2026-08-05-to-2026-08-13.md)

The logs for a legal Project and a records Project are not in this repo. Their numbers still appear in the original index in section E.

## B. The issue: Claude could not see chats that exist

**What happened.** In three Projects, Claude's chat retrieval returned nothing, even though the chats could be seen in the sidebar. [Source: original index, section E.]
- Medical History: no chats returned on three separate calls and one search. The sidebar showed at least 5 earlier chats, two with warning icons.
- A second legal Project: no chats returned. The sidebar showed 3 earlier chats. No log was produced.
- A records Project: it holds 6 files Claude made, but no chat that produced them could be retrieved.

The sidebar counts come from KS's screenshot of 2026-09-21 at 10:03pm, as described in the original index. I have not seen that screenshot.

**Expected result.** Retrieval returns the chats a user can see in the sidebar, so the failures in them can be logged. If retrieval cannot reach some chats, it says so plainly instead of returning an empty result that looks like "no chats".

**Outcome.**
- Three Projects produced no usable log.
- The empty Medical History log could not tell an empty Project from a retrieval failure, and asked KS to say which. [Source: Medical History log, "Limits", item 2.] The evidence that settled it was her screenshot, not anything the tool reported.
- The combined total of 52 sessions assessed, 31 with model errors, undercounts by an unknown amount. Chats lost when history disappeared around 2026-08-28 are also missing. [Source: original index, "Total" row; account-level log, entry 26.]

**Why it matters.**
- The record a user needs to support a refund or a bug report cannot be built from the product's own tools. The proof that the gap exists had to come from a screenshot only the user could take.
- The Projects that could not be read hold some of the work where errors cost the most: medical history, a legal matter, and records. [inference]
- Missing chats can only hide failures, not remove them. So the counts below are a floor, not a full count. [inference]

## C. What the logs that could be read show

Of the 52 sessions that could be assessed, 31 had model errors. [Source: original index.]

The same patterns recur across logs [source: original index, "Patterns across all logs"]:
- telling KS to rest or stop working, against her standing instruction;
- getting her own work wrong, such as treating her own forum post as someone else's;
- inventing content, or reasoning from skimmed reads, in material that had to match the evidence;
- leaving the checking to her. No entry in any log records the model catching its own mistake unprompted.

## D. Conclusion

The failures that could be counted show a consistent pattern, and KS caught every one of them herself. The failures that could not be counted are hidden by a platform gap: chat retrieval returned nothing for Projects whose chats were visible, without saying it couldn't see them. Until retrieval returns what the user can see, or states what it cannot see, no log built this way can be complete.

---

## E. Original material

[Below: the original combined index and the original Medical History log, unchanged except for formatting. The legal-Project and records-Project logs they mention are not in this repo.]

## Source metadata (from the original log)

- title: "Combined failure log: Claude, 2026-08-05 to 2026-09-21"
- compiled: 2026-09-21
- compiled_by: Claude Opus 5
- method: The source logs are appended below unedited, so each one keeps its own method notes and limits. Only this index is new.

# Combined index

| Log | Sessions assessed | Sessions with model errors | Notes |
|---|---|---|---|
| Account-level (non-Project) | 35 | 21 (8 high) | Built from summaries. Only the 09-21 session is transcript-verified. |
| [REDACTED: legal project name] | 4 | 3 (3 high) | High-severity entries checked against transcript excerpts. |
| Slime Computing | 13 | 7 (0 high model; 1 high platform) | Entries 6 and 7 verified against the transcript. |
| Medical History | 0 | — | **Retrieval returned nothing, yet the sidebar screenshot (2026-09-21 10:03pm) shows at least 5 earlier chats in this Project, two with warning icons.** This is a platform failure: Project chat retrieval is not returning chats that visibly exist. |
| [REDACTED: legal project name] (separate Project) | 0 | — | Same symptom. Retrieval came back empty, while the sidebar shows 3 earlier chats. No log file was produced. |
| [REDACTED: clinician or practice name] RECORDS | 1 (unassessable) | — | The Project holds 6 Claude-made output files, but no chat that produced them can be retrieved. |
| **Total** | **52** | **31** | The Medical History and [REDACTED: legal project name] gaps mean this total undercounts. |

## Patterns across all logs

These are counted by source-log entry, not re-verified.

- **Telling the user to rest or stop working, against her standing instruction.** Legal Case P2 and P4 (P4 ran at least 6 replies in a row), and Slime 1, 12 and 13.
- **Getting her own work wrong.**
  - Legal Case P2 treated her own forum post as someone else's.
  - Slime 7 made a false claim about her architecture.
  - Account-level 21 made invented claims about her photos.
- **Invented content, or reasoning from skimmed reads, in evidence-bound material.** Account-level 5, 6, 16, 17 and 21, and Legal Case P3.
- **The user catches the errors.** In every source log, no entry records the model catching its own mistake unprompted.

---

# Claude Session Failure Log — Medical History Project

**Window:** 2026-08-01 → 2026-09-21
**Generated:** 2026-09-21
**Scope:** Chats within the claude.ai Project "Medical History" only. This session is Project-bound; chat retrieval is scoped to this Project, so general/non-Project chats are not in view here and are not counted.

---

## Limits of this log (read first)

1. **Zero chats retrieved.** `recent_chats` returned "No recent conversations found" on every attempt against this Project:
   - Call 1: `after=2026-08-01T00:00:00Z`, `n=20` → empty
   - Call 2: no date bounds, `n=20` → empty
   - Call 3: `before=2026-09-21T23:59:59Z` + `after=2026-08-01T00:00:00Z`, `n=20` → empty
   - `conversation_search("medical history patient interview")` → no matching conversations
   Three retrieval calls (of the 5-call budget) all came back empty; each used `n=20`, which covers the whole window in one page, so pagination was not needed and the remaining budget would not surface more.

2. **Cause is undetermined.** An empty result is consistent with two different situations that this log **cannot** distinguish:
   - (a) the Project genuinely has no prior chats — i.e. the chat you're reading this from is the first/only one, which would not yet be indexed; or
   - (b) a platform/retrieval limitation (indexing lag, Project-scoping, or the "Search and reference chats" setting) is hiding chats that do exist.
   I did not guess which. If you know this Project already contains chats, that points to (b) and this log should be regenerated once retrieval works.

3. **No entries could be verified against transcripts**, because there were no chats to read. No entry below is marked "verified: transcript" or "verified: summary only" — there are no entries.

4. **Reference format not available.** The existing log `claude-session-failure-log-2026-08-09_to_2026-09-21.md` was not provided to this session (uploads folder empty), so I could not diff column-for-column against it. The columns below were built to the field list in your task spec (date, chat link, task description, complexity, what went wrong, severity, model, verified). If your original uses different column order/headers, tell me and I'll realign so rows merge cleanly.

5. **A clean summary doesn't prove a clean session** — and, more to the point here, **an empty log doesn't prove a clean Project.** Absence of retrieved chats is absence of evidence, not evidence of absence of failures.

---

## Entries

_None._ No chats were retrievable in this Project for the window, so there are no per-chat rows (model-output failures or platform/product failures) to record. Every chat updated in the window is supposed to get an entry; the count of such chats returned by the tool was zero.

### Model-output failures
_None recorded — no chats retrieved._

### Platform / product failures (missing history, connector errors, context limits, etc.)
_None recorded at the per-chat level._ Note: the retrieval failure described in "Limits" #1–#2 is itself a **platform/product-level** observation about this logging run — chat history for this Project was not returned by `recent_chats`. It is logged here rather than as a chat row because it isn't tied to any single conversation.

### Chats with no failure recorded
_None to list — no chats retrieved._

---

## Totals

Tallied row by row: there are 0 entry rows above.

| Category | Count |
|---|---|
| Chats retrieved in window | 0 |
| Entries with a model-output failure | 0 |
| Entries with a platform/product failure (chat-level) | 0 |
| Entries with no failure recorded | 0 |
| Verified: transcript | 0 |
| Verified: summary only | 0 |
| **Total entries** | **0** |

**Check:** total entries (0) = chats retrieved (0). ✔ Consistent.

Platform/product issues at the run level (not chat rows): 1 — retrieval returned no chats (see Limits #1–#2).

---

## Recurring patterns

No per-entry patterns can be identified from zero entries. Nothing to reference by entry number.

The only run-level observation is the retrieval gap (Limits #1–#2): worth re-checking whether Project-scoped `recent_chats` reliably returns this Project's history once there is confirmed chat activity in it.

---

## Next step to make this log real

Regenerate after either: (a) confirming chats exist in this Project and retrieval is working, or (b) running the same process **outside** the Project binding if the failures you want logged live in your general chat history rather than in this Project. Say which and I'll rerun.
