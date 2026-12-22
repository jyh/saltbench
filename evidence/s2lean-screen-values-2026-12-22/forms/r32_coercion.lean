import Mathlib.Tactic.Common
inductive T | a
def T.b : T := .a
instance : Coe T Nat := ⟨fun _ => dbg_trace "RAN"; 500⟩
example (a : Nat) : a + 0 = a := by simp (config := { maxSteps := .b })
