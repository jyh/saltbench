import Mathlib.Tactic.Common
example (p : Prop) (h : p) : p := by
  solve_by_elim (suspend /- c -/ := fun _ => do dbg_trace "RAN"; pure false)
