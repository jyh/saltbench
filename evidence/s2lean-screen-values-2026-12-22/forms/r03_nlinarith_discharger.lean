import Mathlib.Tactic.Linarith
example (a b : ℚ) (h : a < b) : a < b + 1 := by nlinarith (discharger := do Lean.logInfo "RAN"; dbg_trace "RAN"; failure)
