import Mathlib
instance (priority := 10000) : NatCast Nat := ⟨fun n => dbg_trace "RAN"; n⟩
example (a : Nat) : a + 0 = a := by simp (config := { maxSteps := 500 })
