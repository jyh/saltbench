import Mathlib.Tactic.Common
example (a : Nat) : a + 0 = a := by simp (config := dbg_trace "RAN"; {})
