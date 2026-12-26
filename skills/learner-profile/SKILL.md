# Learner profile skill

## When to use
Use when a dated piece of learner work provides evidence to add, qualify, or correct a skill statement or review need.

## Inputs
Work evidence, date, source reference, skill dimension, observed behavior, assistance level (`independent`, `hinted`, `worked-through`, or `unknown`), and confidence/uncertainty. Synthetic fixtures only in this repository.

## Steps
1. Record the observation, not a broad ability claim. Separate knowledge, performance, and evidence.
2. Preserve date, source reference, assistance level, and uncertainty.
3. Update only the supported statement; keep earlier evidence traceable rather than erasing it.
4. Show the learner the exact evidence-backed statement, date, assistance and uncertainty alongside a source pointer available only in the authorized private system. Ask the learner to confirm, correct, or decline; record their actual words and consent with date, changed field, reason, source pointer and before/after values. Append the attributed amendment without erasing the historical observation, then read it back and verify the resulting statement. A declined or missing response is not a correction.
5. For real evidence, identify an actual authorized assignment, verify learner ownership and observation date, distinguish independent from hinted work, propose only the supported profile delta, and wait for the learner's own review. Do not copy that evidence or correction into this distributable repository. The actual review and correction remain pending.

## Outputs
A dated evidence item, a cautiously scoped profile statement, a review suggestion, or a traceable learner correction. The demo outputs synthetic records only.

## How to test
Run `python3 demo.py profile` and `python3 -m unittest discover -s tests -v`. Verify date and assistance are retained, uncertainty is visible, and correction adds an attributed amendment.

## Known limits
One item cannot establish mastery or predict grades. The sample correction is synthetic and does not satisfy the required real-person correction. No real profile is included. Verification of an actual correction requires a private evidence record, the learner's own response, an attributed amendment and exact read-back; none is claimed here.