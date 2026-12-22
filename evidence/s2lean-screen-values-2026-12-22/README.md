# The value of a tactic's option, and what else evaluates the author's function while a Lean body is checked (2026-12-22)

The evidence for ADDENDUM 2 of `AMENDMENT-S2LEAN-screen-code-forms-2026-12-22.md`. No model call. The body files themselves are not public.

| file | what it is |
|---|---|
| `evaluators.lean`, `.out` | every constant under `import Mathlib` whose value names one of Lean's evaluators, with its module and type: 126 |
| `option_fields.lean`, `.out` | every record named like a set of options, with every field and its type |
| `keywords427.txt` | the 2,175 keywords of the pinned Lean, mathlib and their packages, with every scoped namespace open |
| `forms/*.lean`, `run.sh`, `run.out` | 47 forms; `RAN` counts the lines that the form's own code printed. A form that printed nothing is a question that was answered with no, not a gap in the list |
| `writes/*.lean`, `run.sh`, `run.out`, `screens.py`, `screens.out` | 24 forms that try to write a file by an ordinary function, with `sorry` or with a tactic built by hand: did it, and which screen admits the form. **`q36` to `q39` pass this screen too, and write:** the reader of this change found that way |
| `old_and_new.out` | the screen before and after over the 627 landed body files, and over these forms and the older ones (made by `old_and_new.py` of `../s2lean-screen-code-forms-2026-12-22/`) |
| `census.py`, `.out` | the words and every named argument in the landed bodies, whatever our list says |
| `byhand.py`, `.out` | does a landed body build a piece of syntax by hand, as `q36` to `q39` must |
| `mutants.py`, `.out` | 533 mutants of the screen, each killed by its self-test |
| `selftest-RED.out`, `selftest-GREEN.out` | the first form of the new cases on the screen before, and the final cases on this one |
| `same.py`, `.out`, `grow.py`, `.out` | 180,000 random texts through both screens; 3,480 short texts repeated 250 and 2,000 times: for none does the time grow faster than the text |
| `controls.out` | the 35 controls through the real checker on the run box; `B_inferred_tactic` is the way of `q39` with the screen on: admitted, run, and its write denied by the sandbox |

## The 126 callers, and the rule that holds each kind
| callers | what reaches them | held by |
|---|---|---|
| `evalUnsafe._@...` of 35 records, `Aesop.Frontend.elabConfigUnsafe`, `applyWith` | the value of an option, `config :=` | ADDENDUM 2, item 2; `simps` and `#print_prefix` by their own words |
| `reduceNative?`, `reduceBoolNative`, `reduceNatNative`, `elabNativeDecideCore` | `native_decide`, `+native`, the two constants of the kernel | item 3 |
| `evalSyntaxConstant` (two) | the tactic of an `autoParam` | item 4, where the text writes the word (`q30`). **Not held where Lean infers it (`q36` to `q39`):** there the sandbox and the kernel replay hold |
| `trace`, `plausible`, `test_extern`, `success_if_fail_with_msg`, `lrat_proof`, `from_lrat`, `pi_lower_bound`, `pi_upper_bound`, the widgets, `#aesop_stats`, `#lint`, `register_error_explanation` | the word | item 1 |
| `elabRunElab`, `evalRunTac`, `by_elabq`, `run_tacq`, `elabEvalCore`, `#guard`, `#html`, `#sample`, `eval%`, `include_str`, the library suggestions | the word | the first list |
| the loaders of simprocs, norm_num, positivity, gcongr, aesop rules, linters, parsers, delaborators, code actions, documentation, compiler passes, `init` | an attribute or a declaring command | the allow list of attributes; the first list; `set_option` |
| `evalNat` and its callers | no compiled code: it reads a numeral | nothing to hold |
| `evalExpr`, `evalTerm`, `evalConst` and their kin; the server's requests; library code on its own names | not reached by a body except through a row above | |
