# Rust clean-room workbench

One approved toolchain, one vendored crates.io source, immutable evidence inputs, individually mapped projects, separate targets. This is an aircraft-maintenance-inspired operating procedure, not ICAO accreditation or a SLSA level claim.

## Layout

| Path | Purpose |
|---|---|
| `.cargo/config.toml` | Parent Cargo source replacement; descendants inherit it when Cargo is invoked from their directory. |
| `deps/vendor` | One directory per unique locked crate/version across both inputs; no per-repo copies. |
| `toolchains/1.99.0` | Official Linux x86-64 rustc, Cargo, std, rustfmt and Clippy. SHA-256 acquisition receipts in `receipts/`. |
| `projects/{estate,build}` | Distinct development-source trees staged from the pinned ZIPs; neither is silently combined with the other. |
| `receipts/REPO-MAP.tsv`, `receipts/project-cards/` | Stable project key, scope, nearest lock, declared workspace and provenance. These are archive snapshots, not live Git clones. |
| `targets/` | Disposable per-job output; the driver writes a receipt before closeout removes the job target. See FOD.md. |
| `staging/` | Installer staging, dummy home, and generated synthetic fixtures. |
| `AGENTS.md`, `WORK-ORDER.md` | Standing rules and a release/sign-off template. |

## Use

```bash
source ./env.sh
cargo crates status
cargo crates projects
cargo crates gaps
cargo crates path louisiana
./bin/project-cargo louisiana metadata --format-version 1
./bin/project-cargo exact-organelles metadata --format-version 1
```

Aliases are conveniences. The keys printed by `cargo crates projects` select exact snapshot/manifests. To move between projects, pass another alias/key; no copying of crates, lock files or targets. Only after review of project code that runs in the build, operators can use `CLEANROOM_REVIEWED=yes ./bin/project-cargo <key> check` or `test`. The wrapper uses frozen Cargo and requires a Linux network/filesystem sandbox for build, check, test and Clippy. It mounts the workbench read-only except the selected target, uses an empty home, hides the host home, and starts without external network or imported credentials. A project that cannot build in that sandbox has a declared gap, not an exception.

Direct `cargo` run from outside the workbench does not inherit its config, even if given a manifest elsewhere. For auditable operations use the wrapper. Local-path dependencies and build requirements are not registry crates; the vendor tree cannot supply a missing sibling checkout, native library, asset, or a binary named only by provenance.

## Restore and change control

1. Put the original pinned archives in a local directory as `estate.zip` and `build.zip`, then run `./bin/cleanroom.py intake <directory>`; inputs are digest-checked. Existing changed staged files are not overwritten.
2. Run `./bin/install-toolchain` for the verified compiler components and `./bin/cleanroom.py vendor` to materialize the crate union. Freeze/review any changed lock before expanding the union. If you have a preserved vendor directory, run the local verifier rather than downloading again.
3. Run `./bin/verify-setup`. Use `receipts/metadata-results.json` to distinguish resolved dependency graphs from blocked ones. Resolution does not compile any actual project. Use sealed inputs, fresh source/target roots and independent hashes for a release reproduction.
4. Capture host/linker identity and exact dependency digests. Pin any build timestamps to a documented input date if the project needs one. Do not bake current host time or uncontrolled paths into release outputs. Keep signing authority outside the build machine. Use `WORK-ORDER.md` before changing an input, claiming certification or releasing anything.

References: [Cargo source replacement](https://doc.rust-lang.org/cargo/reference/source-replacement.html), [configuration hierarchy](https://doc.rust-lang.org/cargo/reference/config.html), [Cargo vendor and frozen resolution](https://doc.rust-lang.org/cargo/commands/cargo-vendor.html), [Rust toolchain overrides](https://rust-lang.github.io/rustup/overrides.html), [SLSA build requirements](https://slsa.dev/spec/v1.2/build-requirements), [SOURCE_DATE_EPOCH](https://reproducible-builds.org/docs/source-date-epoch/).
