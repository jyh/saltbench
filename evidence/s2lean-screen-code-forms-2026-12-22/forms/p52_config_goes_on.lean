import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.Ring.Rat
example (a b : ℚ) (h : a < b) : a ≤ b := by
  linarith (config := {} |> fun (c : Mathlib.Tactic.Linarith.LinarithConfig) => { c with discharger := do dbg_trace "RAN" })
