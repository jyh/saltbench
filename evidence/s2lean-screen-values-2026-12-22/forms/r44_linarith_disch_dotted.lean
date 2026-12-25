import Mathlib
def g (n : Nat) : Bool := dbg_trace "RAN"; n == n
example (a b : ℚ) (h : a < b) : a < b + 1 := by linarith (discharger.x := failure)
