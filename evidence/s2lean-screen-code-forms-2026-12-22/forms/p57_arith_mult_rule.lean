import Mathlib
def ev := (do dbg_trace "RAN"; Mathlib.Tactic.Tauto.tautology)
example (f : ArithmeticFunction ℕ) (h : f.IsMultiplicative) : f.IsMultiplicative := by arith_mult (add norm -100 ev)
