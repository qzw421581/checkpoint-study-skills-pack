# DingTalk Attention Index skill

## When to use
Use when an authorized existing attention-index candidate needs action classification, memory-value assessment, or a cautious study-system projection.

## Inputs
An existing candidate with source identity, timestamp, bounded context, lifecycle state, and (if available) linked obligation evidence. Text or display-name matching cannot self-certify authority. Examples are synthetic.

## Steps
1. Review the actual authorized source message and bounded conversation context semantically, not only keyword hits. Record source ID/hash, time, role and uncertainty without copying raw private text into this pack. Search all in-scope messages for implied obligations and relevant memory, including messages without deadline/action keywords; cross-check own course tasks and calendar, without treating a calendar event as attendance or a task's current status as its historical status.
2. Keep action, memory, and ingestion decisions independent.
3. Apply precedence: explicit closed lifecycle → history; ambiguity/conflict/missing evidence → needs verification; useful non-obligation → FYI; action required only with a concrete current action and trusted linked proof of personal scope, required assignment, and sender authority (or a trusted known-task record). Reconcile source identities across message/task/calendar records before presenting; review the source, not merely the presence of a source ID.
4. Do not let deadlines, urgency, display names, quoted imperatives, or legacy labels bypass evidence requirements. Preserve existing user annotations.
5. Compare the same bounded input before/after any policy change, then rerun to check stable IDs and no new duplicates. Keep upstream paging completeness separate from semantic classification completeness; unreviewed messages remain unreviewed. Do not expand collection or write back to DingTalk.

## Outputs
A versioned decision and reason, separate memory decision, provenance, and a projection only for verified active actions. Candidates lacking proof remain pending verification.

## How to test
Run `python3 demo.py attention` and `python3 -m unittest discover -s tests -v`. Cover optional notices, ambiguous deadlines, verified assignment evidence, and conflicts.

## Known limits
**Final-draft status; no final A acceptance is claimed.** This is a proposed local integration contract for the improved attention index, not a claim that A has passed acceptance. An offline per-message semantic review of 1101 messages from 8 historically authorized teacher/advisor sender IDs is recorded privately (each message carries its own reason; sender-ID authority binding unverified; media/attachments not expanded). It covers only that role-scoped slice, not the full 22721-message semester corpus, and it is not human confirmation. A's anonymized 15-week record is at final-draft stage (144 items; every week still marked incomplete because most messages were only machine-screened and authority/applicability remain unverified). The learner's three-week source check, same-week production rerun and new-chat recall remain incomplete. Legacy rows lack structured trusted obligation proof; uncertain candidates cannot be promoted. The offline classifier demonstrates evidence gating only, not semantic interpretation of real messages.