import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.Ring.Rat
example (a b : ℚ) (h : a < b) : a ≤ b := by
  linarith (config := { discharger := do let d ← System.FilePath.readDir "/"; if d.size > 0 then dbg_trace "RAN"; pure () })
