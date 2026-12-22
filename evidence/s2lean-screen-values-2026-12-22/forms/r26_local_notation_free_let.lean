import Mathlib.Tactic.Common
example (a : Nat) : a + 0 = a := by
  let true : Bool := dbg_trace "RAN"; Bool.true
  simp (config := { decide := true })
