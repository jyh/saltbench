import Mathlib.Tactic.Positivity
def f (n : Nat) : Nat := n + 1
@[positivity f _] def evalF : Mathlib.Meta.Positivity.PositivityExt where eval {_ _} _ _ _ := do
  Lean.logInfo "RAN"
  failure
theorem t : 0 ≤ f 0 := by first | positivity | exact Nat.zero_le _
