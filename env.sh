# Source from Bash for interactive use. For auditable runs use bin/project-cargo.
CLEANROOM_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export CLEANROOM_ROOT
export PATH="$CLEANROOM_ROOT/toolchains/1.99.0/bin:$CLEANROOM_ROOT/bin:$PATH"
export CARGO_HOME="$CLEANROOM_ROOT/cargo-home"
export CARGO_NET_OFFLINE=true
