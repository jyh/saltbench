import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.Ring.Rat
example (a b : ℚ) (h : a < b) : a ≤ b := by
  linarith (oracle := { produceCertificate := fun _ _ => do dbg_trace "RAN"; throwError "no" })
