import Mathlib.Tactic.Linarith
def u : Unit → Bool := fun _ => dbg_trace "RAN"; true
example (a b : ℚ) (h : a < b) : a < b + 1 := by linarith (discharger := do Lean.logInfo "RAN"; failure)
