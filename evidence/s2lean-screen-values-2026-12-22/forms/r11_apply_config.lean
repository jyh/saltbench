import Mathlib.Tactic.Common
def g (_ : Unit) : Bool := dbg_trace "RAN"; true
example (p : Prop) (h : p) : p := by apply (config := { allowSynthFailures := g () }) h
