import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.Ring.Rat
example (a b : ℚ) (h : a < b) : a ≤ b := by
  linarith (preprocessors := [{ name := `x, description := "x", transform := fun g l => do dbg_trace "RAN"; pure [(g, l)] }])
