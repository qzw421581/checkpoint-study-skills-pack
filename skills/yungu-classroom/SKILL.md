# Yungu Classroom read-only collection skill

## When to use
Use when authorized automation collects the learner's own task/course records and must report complete, partial, or failed collection clearly.

## Inputs
A trusted read-only client result, scope/date, completeness evidence, and per-item errors. Offline demonstrations use only synthetic fixture objects.

## Steps
1. Call only the existing approved read-only collector in its parent environment; do not construct HTTP requests or broaden source scope.
2. Verify pagination and learner ownership before persisting any record.
3. Preserve prior successful output and checkpoint when a task or attachment fails; report the gap and do not call partial history complete.
4. Keep collection separate from submission, edits, and messages. Never invoke a submit or mutation operation.
5. In this pack, use the offline demo to exercise success and failure-preservation behavior without credentials or network access.

## Outputs
A collection status with scope, counts, completeness, and failures; old successful state remains intact on failed/incomplete runs. The synthetic demo is not live Yungu evidence.

## How to test
Run `python3 demo.py yungu` and `python3 -m unittest discover -s tests -v`. Offline tests assert state preservation after an injected failure and exercise no mutation route; actual read-only compliance requires separately auditing the approved live collector's invoked operations and logs.

## Known limits
The demo does not authenticate or contact Yungu. Live collection depends on the separately maintained approved client and its credentials, which must remain outside this repository. No upload or assignment submission is supported.