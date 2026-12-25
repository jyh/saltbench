import Mathlib.Tactic.Common
def myl : Batteries.Tactic.Lint.Linter := { test := fun _ => do Lean.logInfo "RAN"; dbg_trace "RAN"; return none, noErrorsFound := "a", errorsFound := "b" }
theorem foo : 1 = 1 := rfl
#lint only myl
