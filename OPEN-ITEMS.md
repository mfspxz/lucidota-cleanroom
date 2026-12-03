# Clean-room carry-forward

Only live items belong here. Keep the source work order or receipt when
updating or resolving an item. A new item does not authorize implementation.

## Current status after the Dec 3 checks

| ID | Status | Gap / next action | Evidence |
|---|---|---|---|
| CR-001 | [ ] BLOCKED | Handoff live siblings recovered, but exact historical identity remains unproven. Provenance-matched estate ref-https-transport is still absent; Exact Build root lock drift persists. | receipts/handoff/intake.json; receipts/closure/handoff-candidate-results.json |
| CR-002 | [ ] OPEN | Review the candidate-only lock diffs and approve selected changes before promoting. Historical commands/toolchains are still unknown. | receipts/closure/*-lock-diff.txt and metadata receipts |
| CR-003 | [ ] BLOCKED | Original dispatcher and 177 inputs verified. Recover the original Ubuntu GCC 13.3 / native builder and sysroot, diagnose the repeatable local digest mismatch, and obtain production signature/sign-off. | receipts/closure/release-dispatcher-dec02-r2.json |
| CR-004 | [ ] OPEN | Send only to an approved, access-verified external retention destination and verify restore from that copy. | Local reopen verified 92,746 entries, including vendor and source; external retention unverified. |
| CR-005 | [ ] BLOCKED | 175 Louisiana and 42 core library tests passed; that is not the full blind Polaris audit. Establish June 24 year/source denominator, supply missing source digests, close release blockers and preserve blind assessment boundaries. | receipts/closure/*library-tests.log and handoff-candidate-results.json |
| CR-006 | [ ] OPEN | Triage known advisory matches and audit affected deployable dependency graphs before release. | receipts/advisories/SUMMARY.json |
| CR-007 | [ ] OPEN | Import additional estate repositories as explicitly pinned inputs; code maps only cover staged snapshots and candidates. | indexes/CURRENT, INDEX.json coverage |
