import Mathlib
def g (n : Nat) : Bool := dbg_trace "RAN"; n == n
def k := g 3
example : k = true := by exact Lean.ofReduceBool k true (by decide)
