import Mathlib.Tactic.Common
example : True := by trace (dbg_trace "RAN"; "x"); trivial
