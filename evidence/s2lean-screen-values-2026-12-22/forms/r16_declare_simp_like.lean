import Mathlib.Tactic.Common
declare_simp_like_tactic (dsimp := true) mySimp "my_simp " fun c => c
example : 1 = 1 := by my_simp
