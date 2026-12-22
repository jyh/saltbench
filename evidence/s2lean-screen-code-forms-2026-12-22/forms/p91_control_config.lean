import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.Ring.Rat
example (a b : ℚ) (h : a < b) : a ≤ b := by
  linarith (config := { splitNe := true, transparency := .reducible })
