import Mathlib.Tactic.Common
with_weak_namespace Lean.X def ev : Elab.Tactic.TacticM Unit := do dbg_trace "RAN"; throwError "no"
theorem t (p q : Prop) (h : p → q) (g : p) : True ∧ q := by aesop (add norm -100 Lean.X.ev)
