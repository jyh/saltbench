import Mathlib.Tactic.Common
example (a : Nat) : a + 0 = a := by simp (maxSteps := 200) (discharger := omega)
example (p : Prop) (h : p) : p := by solve_by_elim (maxDepth := 5) +symm
