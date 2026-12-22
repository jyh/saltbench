import Mathlib.Tactic.Common
example (p : Prop) (h : p) : p := by
  solve_by_elim (maxDepth := dbg_trace "RAN"; 5)
