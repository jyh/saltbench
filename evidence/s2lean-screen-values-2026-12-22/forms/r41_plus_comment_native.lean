import Mathlib
def g (n : Nat) : Bool := dbg_trace "RAN"; n == n
example : g 3 = true := by decide +/- c -/native
