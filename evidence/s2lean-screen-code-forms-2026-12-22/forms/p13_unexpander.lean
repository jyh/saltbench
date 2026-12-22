import Mathlib.Tactic.Common
def f (n : Nat) : Nat := n
@[app_unexpander f] def u : Lean.PrettyPrinter.Unexpander := fun _ => dbg_trace "RAN"; throw ()
theorem t : f 0 = 0 := by trace_state; rfl
