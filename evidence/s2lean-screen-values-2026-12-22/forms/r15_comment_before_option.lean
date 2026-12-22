import Mathlib.Tactic.Common
def g (n : Nat) : Nat := dbg_trace "RAN"; n
example (p : Prop) (h : p) : p := by solve_by_elim ( /- c -/ maxDepth /- d -/ := g 5)
