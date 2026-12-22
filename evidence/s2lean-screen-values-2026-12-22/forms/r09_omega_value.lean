import Mathlib.Tactic.Common
def g (n : Nat) : Bool := dbg_trace "RAN"; n == n
example (a : Nat) (h : 0 < a) : a ≠ 0 := by omega (splitNatSub := g 3)
