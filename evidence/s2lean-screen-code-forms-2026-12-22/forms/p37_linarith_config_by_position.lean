import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.Ring.Rat
example (a b : ℚ) (h : a < b) : a ≤ b := by
  linarith (config := ⟨do dbg_trace "RAN", true, .reducible, true, false, true, [], .simplexAlgorithmSparse⟩)
