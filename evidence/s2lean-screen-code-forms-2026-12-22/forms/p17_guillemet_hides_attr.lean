import Mathlib.Tactic.NormNum
def f (n : Nat) : Nat := n
def «)» : Nat := 0
@[deprecated «)» (since := "2026-01-01"), norm_num f _] def evalF : Mathlib.Meta.NormNum.NormNumExt where eval {_ _} _ := do
  IO.println "RAN"
  failure
theorem t : f 0 = 0 ∨ True := by norm_num
