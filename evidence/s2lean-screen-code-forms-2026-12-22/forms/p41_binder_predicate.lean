import Mathlib.Tactic.Common
binder_predicate x " >>>> " y:term => (dbg_trace "RAN"; `($x > $y))
example : ∀ x >>>> 5, x > 5 := fun _ h => h
