import Mathlib.Tactic.Common
import Plausible
def g (n : Nat) : Bool := dbg_trace "RAN"; n == n
theorem t : ∀ n : Nat, g n = true := by first | plausible | (intro n; simp [g])
