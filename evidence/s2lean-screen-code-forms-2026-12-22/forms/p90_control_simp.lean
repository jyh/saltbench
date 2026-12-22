import Mathlib.Tactic.Common
def f (n : Nat) : Nat := n
@[simp] theorem f_eq (n : Nat) : f n = n := rfl
theorem t : f 0 = 0 := by simp
