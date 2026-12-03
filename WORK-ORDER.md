# Work order and return-to-service record

- Work order / UTC / operator:
- Source identity (archive SHA-256 or commit plus working-tree state):
- Project map key and expected entry point:
- Scope and no-change boundaries:
- Toolchain checksum, target triple, linker/sysroot, lock digest, vendor receipt:
- Review of build scripts, proc macros, config, and native libraries:
- Runner isolation, free bytes, paths and exact command:
- Expected result and independent verifier:
- Actual result, exit status, logs and artifact digests:
- Discrepancies, disposition, and rerun conditions:
- Independent reviewer / operator release decision (or not released):

## Live checklist

Copy this table into the job record. Keep one authoritative list per job.
Do not put transient build artifacts or secrets in the checklist.

| ID | Check | Status | Evidence, or gap / next action / owner |
|---|---|---|---|
| 01 | Pinned inputs, authorized scope and prior open items recorded | [ ] OPEN | |
| 02 | Job-specific action or audit check (add rows as needed) | [ ] OPEN | |
| 03 | Expected vs. observed outcome verified, or obstruction recorded | [ ] OPEN | |
| 04 | Deliverables and receipts saved; generated output and Git accounted for | [ ] OPEN | |
| 05 | All new and unresolved items carried forward | [ ] OPEN | |

Use **[x] DONE** only with evidence. Leave **[ ] OPEN**, **[ ] BLOCKED** or
**[ ] DEFERRED** unchecked. Record **N/A** with the reason, not a pass.
Add discovered work immediately. After a meaningful step, update the row.
Even on a failed, stopped or interrupted run, fill out closeout:

- Closeout UTC / recorder:
- Job result: COMPLETE / PARTIAL / BLOCKED / STOPPED
- Checked-off IDs and receipt references:
- Unchecked IDs, blockers, next actions and owners:
- Carry-forward record:
- What did not run or remains unknown:
- Next person or job to pick this up (if known):
