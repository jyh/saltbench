import Mathlib.Tactic.Common
import Mathlib.Tactic.ToAdditive
def f (n : Nat) : Nat := n
@[to_additive (attr := delab app.f) d_add] def d : Lean.PrettyPrinter.Delaborator.Delab := do dbg_trace "RAN"; failure
theorem t : f 0 = 0 := by trace_state; rfl
