import Mathlib.Tactic.Linarith
example (a b : ℚ) (h : a < b) : a < b + 1 := by linarith (discharger := do Lean.logInfo "RAN"; dbg_trace "RAN"; Lean.Elab.Tactic.evalTactic (← `(tactic| ring1)))
