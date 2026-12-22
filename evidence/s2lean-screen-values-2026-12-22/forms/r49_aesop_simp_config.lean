import Mathlib
def g (n : Nat) : Bool := dbg_trace "RAN"; n == n
example (a : Nat) : a + 0 = a := by aesop (config := { terminal := g 3 })
