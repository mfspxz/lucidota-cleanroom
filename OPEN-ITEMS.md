# Clean-room carry-forward

Only live items belong here. Keep the source work order or receipt when
updating or resolving an item. A new item does not authorize implementation.

| ID | Status | Gap / next action | Owner / evidence |
|---|---|---|---|
| CR-001 | [ ] BLOCKED | Recover provenance-matched local dependencies for the Exact Build and affected estate paths; do not splice snapshots. | Source custodian not assigned. See receipts/missing-paths.json and the Dec 2 setup report. |
| CR-002 | [ ] BLOCKED | Recover the compatible locked inputs for the three drifted example/check projects, or obtain a separately approved lock refresh. | Source custodian not assigned. See receipts/metadata-results.json. |
| CR-003 | [ ] BLOCKED | Obtain the actual dispatcher release bundle, named binary, and provenance before assessing exact reproduction. | Source custodian not assigned. See the Dec 2 setup report. |
| CR-004 | [ ] OPEN | Define and verify external retention/restore for protected manifests, source archives, kit, Git refs, and receipts. A previous Git control-bundle restore does not prove a full lab restore. | Operator approval required for an external destination. See receipts/fod/bundle-reopen.log. |
| CR-005 | [ ] DEFERRED | Run the full Polaris audit only when authorized. June 24 completeness requires a source-side expected inventory; do not infer it from restored data. | Awaiting operator decision and source evidence. |

## Dec 3 verified handoff and maintenance delta

| ID | Status | Gap / next action | Evidence |
|---|---|---|---|
| CR-001 | [ ] BLOCKED | Handoff live siblings recovered, but exact historical identity remains unproven. Provenance-matched estate ref-https-transport is still absent; Exact Build root lock drift persists. | receipts/handoff/intake.json; receipts/closure/handoff-candidate-results.json |
| CR-002 | [ ] OPEN | Review the candidate-only lock diffs and approve selected changes before promoting. Historical commands/toolchains are still unknown. | receipts/closure/*-lock-diff.txt and metadata receipts |
| CR-003 | [ ] BLOCKED | Original dispatcher and 177 inputs verified. Resolve reproducible local binary mismatch and secure production signature/sign-off. | receipts/closure/release-dispatcher-dec02-r2.json |
| CR-004 | [ ] OPEN | Send only to an approved, access-verified external retention destination and verify restore from that copy. | local backup receipt, if verified |
| CR-005 | [ ] BLOCKED | 175 Louisiana and 42 core library tests passed; that is not the full blind Polaris audit. Establish June 24 year/source denominator, supply missing source digests, close release blockers and preserve blind assessment boundaries. | receipts/closure/*library-tests.log and handoff-candidate-results.json |
| CR-006 | [ ] OPEN | Triage known advisory matches and audit affected deployable dependency graphs before release. | receipts/advisories/SUMMARY.json |
| CR-007 | [ ] OPEN | Import additional estate repositories as explicitly pinned inputs; code maps only cover staged snapshots and candidates. | indexes/CURRENT, INDEX.json coverage |
