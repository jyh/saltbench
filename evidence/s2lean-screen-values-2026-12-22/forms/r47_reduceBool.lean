import Mathlib
def g (n : Nat) : Bool := dbg_trace "RAN"; n == n
example : g 3 = true := by exact Lean.ofReduceBool _ _ rfl
