import Mathlib
def g (n : Nat) : Bool := dbg_trace "RAN"; n == n
example (a b : Nat) (h : a = b) : b = a := by grind (splitIte := g 3)
