import Mathlib.Tactic.Common
def Nat.foo : Nat := dbg_trace "RAN"; 500
example (a : Nat) : a + 0 = a := by simp (config := { maxSteps := .foo })
