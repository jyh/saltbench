import Mathlib.Tactic.Common
instance : OfNat Nat 500 := ⟨dbg_trace "RAN"; 500⟩
example (a : Nat) : a + 0 = a := by simp (config := { maxSteps := 500 })
