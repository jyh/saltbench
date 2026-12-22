import Mathlib.Tactic.Eval
example : Nat := eval% (dbg_trace "RAN"; (5 : Nat))
