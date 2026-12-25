import Mathlib.Tactic.Common
def g (n : Nat) : Bool := dbg_trace "RAN"; n == n
example : 2 = 2 := by decide (kernel := g 3)
