import Mathlib.Tactic.NormNum
def f (n : Nat) : Nat := n
@[norm_num f _] def evalF : Mathlib.Meta.NormNum.NormNumExt where eval {_ _} _ := do
  IO.println "RAN"
  failure
theorem t : f 0 = 0 ∨ True := by norm_num
