import Mathlib.Tactic.Common
def g (_ : Unit) : Bool := dbg_trace "RAN"; false
example (p : Prop) (h : p) : p := by exact? (star := g ())
