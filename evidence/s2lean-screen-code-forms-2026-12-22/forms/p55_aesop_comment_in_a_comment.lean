import Mathlib.Tactic.Common
def ev := (do dbg_trace "RAN"; Mathlib.Tactic.Tauto.tautology)
theorem t (p q : Prop) (h : p → q) (g : p) : True ∧ q := by aesop ( /- a /- b -/ c -/ add norm -100 ev)
