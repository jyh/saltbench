import Mathlib.Tactic.Common
instance : OfNat Nat 5 := ⟨dbg_trace "RAN"; 5⟩
example (p : Prop) (h : p) : p := by solve_by_elim (maxDepth := 5)
