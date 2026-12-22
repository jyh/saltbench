import Mathlib
def ev := (do dbg_trace "RAN"; Mathlib.Tactic.Tauto.tautology)
example (a : ENNReal) (h : a ≠ ⊤) : a ≠ ⊤ := by finiteness (add norm -100 ev)
