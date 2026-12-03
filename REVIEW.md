# Sequential Rust review worksheet

Use with one live WORK-ORDER checklist. Do not run unreviewed project commands,
modify source, change lints, or apply fixes while reviewing.

## Scope

- Source identity, diff/base, artifact, requested behavior and exclusions:
- Toolchain, lock, target/features, actual entry point and verifier:
- Compact project map: include the relevant files/functions only.
- Ponytail scope check: affected callers/data and deliberate omissions:
- Prior grades kept separate for any independent assessment:

## Pass 1: engineering standards

Read affected contracts and callers. Attach machine receipts once. Record the
pinned advisory result if applicable. Load unsafe, concurrency or error
checklists only if triggered. Separate high impact from style findings.
For each finding write location, expected/observed, consequence, evidence
scope and next verifier.

## Pass 2: operator intent

Independently check requirements implemented, missing, or exceeded. A green
lint or build result is not evidence of scope compliance. Do not authorize
new work just because the review found it.

## Reconcile and close

Merge by root cause and evidence, not by label. Preserve disagreements and
negative results. Mark unrun checks Unknown. Name meaningful things to keep.
Return blockers, next actions and evidence; the operator authorizes promotion.
