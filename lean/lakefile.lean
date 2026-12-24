import Lake
open Lake DSL

-- Core Lean 4 only: no Mathlib, no downloads, builds in seconds.
package «lpcerts»

@[default_target]
lean_lib Certs where
  globs := #[.submodules `Certs]
