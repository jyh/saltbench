import Mathlib.Tactic.Common
set_library_suggestions fun _ _ => do dbg_trace "RAN"; pure #[]
example (p : Prop) (h : p) : p := by suggestions; exact h
