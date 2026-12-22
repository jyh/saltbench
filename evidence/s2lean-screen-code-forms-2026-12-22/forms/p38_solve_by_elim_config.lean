import Mathlib.Tactic.Common
example (p : Prop) (h : p) : p := by
  solve_by_elim (config := { proc := fun _ _ => do dbg_trace "RAN"; pure none })
