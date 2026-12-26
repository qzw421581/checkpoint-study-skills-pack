# Verified schedule evidence (Asia/Shanghai)

This page distinguishes schedule definitions, scheduled execution records, and business outcome. It does not present three business-success runs. Source of the redacted execution matrix: `../定时任务验收/定时证据矩阵.md` (outside this standalone repository). The matrix records scheduler timestamps and business statuses; private raw outputs remain outside the repository.

| Action | Schedule | Recorded run | Result |
|---|---|---|---|
| Daily learning-memory pipeline (includes Yungu collection) | Daily 21:30 | 2026-12-23 21:30 scheduled; 21:31 output for Yungu success. Also 2026-12-24 21:30 scheduled; started 22:09:02, finished 22:09:04. | Dec 23 Yungu: 57 selected/collected, pagination complete, 0 failures (existing audit). Dec 24 scheduler completed late but pipeline `complete=false` (lock/sync timeout). Neither establishes success of every source. |
| Desktop learning-material collection | Every 15 minutes | 2026-12-25 12:30 scheduled; started 12:30:32, finished 12:30:38. | Scheduler completed and business status `ok`. This is evidence of one genuine automatic business-success run; earlier 12:15 output in prior log reported 496 unchanged, but no such count is inferred for 12:30. |
| Learner profile and due-review update | Every 60 minutes | 2026-12-25 12:04:31 scheduled execution recorded. | Scheduler completed but business result partial: `yungu.ok=false` (school source read failed), `attention.ok=true` (new 0, due 3). No fully successful school-source or profile correction is claimed. |

These are redacted summaries of existing scheduled actions, not runs created by this repository. The separate audit matrix supplies the run times and statuses; its underlying private scheduler records are not embedded here. On independent delivery, recheck those original records rather than treating this summary as raw log proof. No additional business-success log is claimed.

The standalone demos in this repository are manual synthetic tests. They are not scheduled evidence and do not replace any run above.

## Partial-failure handling (bounded statement, no production change made)

- Each run must report per-source status instead of one overall flag: a school-source read failure (`yungu.ok=false`) with an attention step that still succeeded (`attention.ok=true`, due=3) is a **partial** run, not a success and not an empty source.
- On a source read failure, keep the previous successful state and checkpoint, mark the source as failed, and let the next scheduled run retry. Do not overwrite old records, do not treat a failure as "no tasks", and do not infer learner ability from a failed read.
- The same rule is what the offline demo exercises (`python3 demo.py yungu`): an injected failure preserves the prior state and reports the failure.
- The 2026-12-24 daily pipeline delay (scheduler completed, business `complete=false`) is likewise recorded as incomplete, not as a silent success; whether the lock conflict has cleared is not proven by that record.
- Fixing the underlying causes (lock contention, school-source read failure) would change production configuration and needs the owner's separate approval; this pack only documents the boundary and the expected behaviour.