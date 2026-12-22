import Mathlib.Tactic.Common
def g (n : Nat) : Bool := dbg_trace "RAN"; n == n
#reduce g 3
