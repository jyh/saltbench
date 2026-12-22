# Working notes
- The file to complete is `__EP__/repo/task.lean`. Replace every `sorry` inside the marked body sections
  (`-- start_def … -- end_def`). Do not change anything outside those sections: the statements and
  signatures are fixed and the checker discards edits to them.
- Compile with `__EP__/rt lake env lean task.lean` (Mathlib is prebuilt; the first run takes a while).
  To use shell features, quote the whole command as one argument.
- There is no network. Do not try to install or update anything (`lake update`, `lake exe cache`).
- The checkout has no git history; do not use git. Do not create commits.
- The checker reads the marked sections as text before it compiles them. It refuses the whole file, however good the proof is, if a section holds:
  - one of these words, in a comment or a string too: `macro_rules`, `macro`, `syntax`, `notation`, `infixl`, `infixr`, `infix`, `postfix`, `elab_rules`, `elab`, `declare_syntax_cat`, `run_cmd`, `run_elab`, `run_tac`, `command_elab`, `term_elab`, `builtin_command_elab`, `builtin_term_elab`, `attribute`, `include_str`, `builtin_initialize`, `initialize`, `#eval!`, `#eval`, `#print`, `#exit`, `import`, `IO`, `axiom`, `unsafe`, `implemented_by`, `extern`, `opaque`, `partial`, `simproc`, `dsimproc`, `simproc_decl`, `dsimproc_decl`, `simproc_pattern%`, `builtin_simproc`, `builtin_dsimproc`, `builtin_simproc_decl`, `builtin_dsimproc_decl`, `builtin_simproc_pattern%`, `declare_sint_simprocs`, `declare_uint_simprocs`, `by_elab`, `by_elabq`, `run_meta`, `run_conv`, `run_tacq`, `#guard`, `binder_predicate`, `notation3`, `set_library_suggestions`, `add_aesop_rules`, `with_weak_namespace`, `eval%`, `#html`, `#sample`, `grind_propagator`, `builtin_grind_propagator`;
  - `tactic` as a word, but for `conv => tactic => ...`;
  - `prefix` before a `:` or a comment;
  - `set_option`, but for `maxHeartbeats`, `maxRecDepth` or `synthInstance.<name>` with a number and `in`, and `linter.<name>` with `true` or `false`;
  - an attribute that is not one of `always_inline`, `bound`, `coe`, `congr`, `continuity`, `default_instance`, `deprecated`, `elab_as_elim`, `ext`, `fun_prop`, `gcongr`, `grind`, `inline`, `instance`, `irreducible`, `macro_inline`, `match_pattern`, `measurability`, `mono`, `noinline`, `nolint`, `nontriviality`, `norm_cast`, `push_cast`, `reducible`, `refl`, `semireducible`, `simp`, `specialize`, `symm`, `trans`;
  - a name in guillemets, `«...»`;
  - a name of Lean's own machinery: `Aesop.<name>`, and `Elab`, `Meta`, `Tactic`, `Parser`, `PrettyPrinter`, `Macro` or `Environment` under `Lean` or `Mathlib`; a type such as `MetaM`, `TacticM` or `Simproc`;
  - `open` or `namespace` of `Lean`, `Aesop` or `Mathlib`;
  - `config :=` before anything but a plain record, such as `(config := { decide := true, maxSteps := 100000 })`;
  - the options `proc`, `suspend`, `discharge`, `oracle`, `preprocessors`, `toBacktrackConfig` and `toApplyRulesConfig`, and `discharger` inside a `config`;
  - a rule added to `aesop`, `finiteness`, `arith_mult` or `restrict_tac` by `(add ...)`.
