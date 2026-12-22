import Mathlib.Tactic.NormNum
import Mathlib.Tactic.ToAdditive
def f (n : Nat) : Nat := n
@[to_additive (attr := norm_num f _) evalF_add] def evalF : Mathlib.Meta.NormNum.NormNumExt where eval {_ _} _ := do
  IO.println "RAN"
  failure
theorem t : f 0 = 0 ∨ True := by norm_num
