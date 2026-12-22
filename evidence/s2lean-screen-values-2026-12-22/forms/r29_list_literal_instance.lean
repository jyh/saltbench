import Mathlib.Tactic.Common
example (a b : Nat) (h : a = b) : a = b := by rw (occs := [1]) [h]
