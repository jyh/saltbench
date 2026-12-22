import Mathlib.Tactic.Common
instance : OfNat Nat 1 := ⟨dbg_trace "RAN"; 1⟩
example (a b : Nat) (h : a = b) : a = b := by rw (config := { occs := .pos [1] }) [h]
