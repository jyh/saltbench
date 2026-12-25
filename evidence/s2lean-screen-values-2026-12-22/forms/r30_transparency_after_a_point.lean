import Mathlib.Tactic.Common
def Nat.foo : Nat := dbg_trace "RAN"; 5
example (a b : Nat) (h : a = b) : a = b := by rw (config := { transparency := .default }) [h]
