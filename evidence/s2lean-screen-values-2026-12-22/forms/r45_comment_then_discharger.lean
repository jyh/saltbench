import Mathlib
def g (n : Nat) : Bool := dbg_trace "RAN"; n == n
example (a b : ℚ) (h : a < b) : a < b + 1 := by linarith ( /- c -/ discharger := do dbg_trace "RAN"; failure)
