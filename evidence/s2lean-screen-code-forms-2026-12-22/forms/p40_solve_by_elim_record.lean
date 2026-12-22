import Mathlib.Tactic.Common
example (p : Prop) (h : p) : p := by
  solve_by_elim (toBacktrackConfig := ⟨5, fun _ _ => do dbg_trace "RAN"; pure none, fun _ => pure false, fun _ => failure, false⟩)
