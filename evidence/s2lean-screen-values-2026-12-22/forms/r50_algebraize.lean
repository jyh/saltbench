import Mathlib
def g (n : Nat) : Bool := dbg_trace "RAN"; n == n
example : True := by algebraize (properties := g 3) []; trivial
