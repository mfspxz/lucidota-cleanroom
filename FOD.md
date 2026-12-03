# Git and FOD closeout

## Before work

- Name the approved project, Git commit or input archive, operation and intended output.
- Run `bin/lab-job status` and `bin/lab-git status`. They report leftovers without deleting them.
- For a versioned checkout, run `bin/lab-git open NAME --local /path/to/local-repo --ref COMMIT`. It imports local objects into a managed repository, creates a named branch and checks it out under git-worktrees. One managed object store is shared across imported revisions of each source path. No credentials, remote fetch, or push. Omit --local to work on the control repository itself. Git-imported projects use the parent Cargo config and the same sealed vendor set; older, missing, or unverified dependencies still block frozen resolution.
- The control repository holds operating files and maps, not staged source, dev logs, targets, or toolchain/vendor data. The source snapshots are not Git repositories.

## During work

- A mapped workspace uses `bin/project-cargo PROJECT check|build|test|clippy|doc|fmt`. The facade sends executable operations through a managed job automatically. Fmt is check-only. Use `CLEANROOM_REVIEWED=yes` only after reviewing what may run. Metadata and tree remain read-only inspection commands.
- A clean committed Git worktree uses `CLEANROOM_REVIEWED=yes bin/lab-job git-run NAME check`. Commit actual work on its named branch before this verification step. A missing lock, unavailable native tool, or unreviewed Cargo config is a blocker.
- For staged archives, the driver verifies the complete staged file roster and hashes before running; the receipt records the archive hash and source seal hash. Source is read-only inside the builder. Cargo is frozen, the process has no external network, and home/temp/Cargo home are disposable. Both Cargo's target and intermediate directories are job-owned. No repo-local build output. Cargo's own dry-run clean is only for a specific legacy target, never a broad wipe.
- Successful and failed jobs save a log (up to 256 KiB plus a truncation marker) and a receipt with the digest of the captured stream. New jobs stop at a 128 MiB job-receipt budget rather than silently deleting evidence. A 2 GiB free-space floor is checked before and sampled during a job; it is not a disk quota. Builds deliberately retain no binary by default. An intended release output requires a separate approved export before cleanup.

## End of work

Complete the live checklist in [WORK-ORDER.md](WORK-ORDER.md), including on a failed or interrupted job. Carry forward unresolved items in the project record or [OPEN-ITEMS.md](OPEN-ITEMS.md).

1. Reconcile the log and receipt. The normal job path removes only its own scratch output after writing the receipt, and verifies its removal.
2. A forced process kill or VM loss can interrupt cleanup. An independent waiting process holds the same job lock until the child exits, preventing recovery from racing a live child if the job controller dies. The next managed job stops if any output remains. Use `bin/lab-job recover` to preview and `bin/lab-job recover --apply` to remove only recognized abandoned job directories. Unknown directories are never auto-deleted. A terminal result missing its receipt stays unknown.
3. Close Git work with `bin/lab-git close NAME`. It refuses staged, unstaged, ignored or untracked material. Commit the intended diff or move valuable untracked work into an explicitly approved destination; then retry. The clean worktree is removed without force, and its final commit stays on its named branch.
4. Check both status commands and confirm the root has no unaccounted generated material. Logs, receipts, Git objects, signed artifacts, vendor and toolchain are intentional inventory, not disposable trash. They are not pruned automatically.

This is a lab housekeeping protocol, not a host-wide cleaner. Raw commands that bypass the wrapper, admin processes, and independent worktrees are outside its enforcement. Keep an external backup of durable evidence and refs.
