import Mathlib.Tactic.Common
import Mathlib.Tactic.Conv
theorem t : (1 : Nat) = 1 := by
  conv => lhs; run_conv Lean.logInfo "RAN"
