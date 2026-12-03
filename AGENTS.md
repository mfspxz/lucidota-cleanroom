# Rust clean-room maintenance order

This is a single-operator checklist inspired by aircraft maintenance controls, not an ICAO approval or certification.

1. Open a work order. Name the pinned archive or checkout, project-map key, change limits, intended verification, operator and UTC time. Preserve the original evidence and don't silently switch revisions.
2. Use `bin/project-cargo` and the shared Cargo source under `deps/vendor`. No new per-repo package stores, floating toolchains, unchecked overrides, regenerated locks, or online fallbacks. Missing crates, local sources or toolchains are recorded gaps, not permission to substitute.
3. Separate acquisition, inspection, work and release. Do not run scripts from a supplied project during intake. Review build scripts, proc macros, native dependencies, configuration, and tests; run executable work in a disposable, secret-free, OS-network-isolated runner. Cargo offline only constrains Cargo, not child processes.
4. Keep targets partitioned by mapped project; use two fresh target directories and separate source roots for reproducibility. Confirm free bytes before/after; stop on low space. No cleanup of evidence, source archives, or vendor without separate authority. No remote writes, signing keys, pushes, package publication or deployment from this lab.
5. Log the exact input IDs, lock and toolchain hashes, command, platform, flags, expected result, actual output and artifact hash. A vendored crate, resolved graph, compiled build, passing test and released artifact are different states.
6. Change-control: snapshot a project mapping and its source/dependency identity before replacing it. Review configuration overrides, path dependencies and file digests on re-intake. Preserve separate source/build/evidence trees. An independent review and explicit human release decision are required before claiming release readiness.

## Ken: working method for engineering tasks

Apply this to engineering work done by people or models. These rules guide the work; they do not grant authority or replace the maintenance order above.

1. **Understand before changing.** Trace the real entry point, current contract, and failure. State the invariant and the observation that would falsify your explanation.
2. **Reuse before inventing.** Look for an existing repository capability, standard-library primitive, or established algorithm. Explain why it does or does not fit before adding an abstraction or dependency.
3. **Build bottom-up.** Start with primitives you can explain. Keep interfaces small. Add layers only when they have a concrete job.
4. **Measure the plain approach first.** Use the simplest correct algorithm as a baseline. Optimize only when measured workload and equivalent results justify it.
5. **Run the check.** Verify through the real entry point in the approved clean room. Record the command, expected result, observed result, and receipt. If you cannot run it, record the blocker and leave the claim Unknown.
6. **Stop before patch four.** If the same unit has already needed three corrective patches, require a design review before another. Bring the history, root cause, and smallest proposed replacement or justified exception. A review trigger is not authorization to rewrite.

### When invoking an LLM

Pass the applicable rules explicitly in the task prompt; don't assume the worker loaded this file. Include the pinned input, authorized scope, expected verifier and stop condition. Use deterministic tools directly for fetching, hashing, counting and routine checks. For a blind reviewer, pass its verification rules and evidence boundary, not the implementer's conclusions or previous grades. No invocation or delegation is authorized by this section alone.

Adapted from [rajnandan1/ken](https://github.com/rajnandan1/ken). Text only; no plugin or hooks.

## Git and FOD closeout

Use the workflow in [FOD.md](FOD.md). Open a pinned work order. Use a managed
Git worktree when real Git history is available; leave archive provenance as
archive provenance. Run executable Cargo checks through the managed job
facade. Give every build a disposable target, retain the verification receipt,
and verify the job area is empty at close. Do not force-close a dirty worktree
or remove unknown files. Recover a hard-interrupted job only after it is
identified by its ownership record. Leave Git branches, evidence, and pinned
inputs intact.

## Live job checklist

Use the checklist in [WORK-ORDER.md](WORK-ORDER.md) for every job, including
builds, audits, research, maintenance, failures, and interrupted runs.

- **Open:** Read [OPEN-ITEMS.md](OPEN-ITEMS.md) and the previous relevant
  closeout. Start one checklist for the pinned job before acting. Give each
  item an ID, a specific outcome, and the check that would establish it.
- **Maintain:** Add newly found tasks, gaps and missing evidence as soon as
  they are identified. Refresh after each meaningful check, at each handoff,
  and before pausing or exiting. Mark what happened, not what was intended.
  A discovery does not expand the current authorization.
- **Reconcile:** At closeout, account for every item. Check off only verified
  outcomes; attach a receipt or location. Mark unfinished items OPEN, BLOCKED,
  or DEFERRED, with the reason, exact next action and owner if known. Record why
  any item is N/A. An interrupted or unverified result stays unknown.
- **Carry forward:** Put open items that matter to a later job into the
  project record or OPEN-ITEMS.md without deleting their prior record. On a
  read-only project, put the checklist and carry-forward in the approved
  evidence location. When an LLM participates, tell it which checklist it owns
  or updates and who verifies closure. Do not close a job with an unreconciled
  checklist, or call incomplete work complete.

## Maps, maintenance and intact reviews

Start jobs with the smallest sufficient project or function map. Use the
local index before asking a model to rediscover a tree; never infer an
actual call from a definition edge. Prefer the smallest complete change.
Name affected callers/data and deliberate omissions. For a Rust review use
the sequential [REVIEW.md](REVIEW.md) passes and one receipt set. Do not
install or load a prompt pack to interpret deterministic results.

For dependency or toolchain maintenance follow the clean-room manual.
Report findings without changing the pinned input. Draft upgrades in a
separate candidate, verify and review diffs, then await explicit promotion.
Quarantine only known unreferenced sources after retention review.
