import Mathlib.Tactic.Common
def g (_ : Unit) : Lean.Meta.Occurrences := dbg_trace "RAN"; .all
example (a b : Nat) (h : a = b) : a = b := by rw (occs := g ()) [h]
