import Mathlib.Tactic.Common
import Plausible
def g (n : Nat) : Bool := dbg_trace "RAN"; n == n
#test ∀ n : Nat, g n = true
