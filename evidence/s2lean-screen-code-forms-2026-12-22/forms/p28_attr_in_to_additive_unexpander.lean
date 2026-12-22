import Mathlib.Tactic.Common
import Mathlib.Tactic.ToAdditive
def f (n : Nat) : Nat := n
@[to_additive (attr := app_unexpander f) u_add] def u : Lean.PrettyPrinter.Unexpander := fun _ => dbg_trace "RAN"; throw ()
theorem t : f 0 = 0 := by trace_state; rfl
