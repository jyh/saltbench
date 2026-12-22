import Mathlib
def g (n : Nat) : Bool := dbg_trace "RAN"; n == n
example (a : Nat) : a + 0 = a := by simp (discharger := simp (maxSteps := 500 + (g 3).toNat))
