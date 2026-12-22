import Mathlib.Tactic.Common
def ev := (do dbg_trace "RAN"; Mathlib.Tactic.Tauto.tautology)
add_aesop_rules norm -100 ev
theorem t (p q : Prop) (h : p → q) (g : p) : True ∧ q := by aesop
