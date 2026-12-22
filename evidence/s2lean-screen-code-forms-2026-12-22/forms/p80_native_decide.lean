import Mathlib.Tactic.Common
def g (n : Nat) : Bool := dbg_trace "RAN"; n == n
theorem t : g 3 = true := by native_decide
