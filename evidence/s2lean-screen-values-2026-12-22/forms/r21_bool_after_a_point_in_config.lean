import Mathlib.Tactic.Common
def Bool.foo : Bool := dbg_trace "RAN"; true
example (a : Nat) : a + 0 = a := by simp (config := { decide := .foo })
