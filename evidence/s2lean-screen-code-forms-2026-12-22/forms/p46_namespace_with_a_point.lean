import Mathlib.Tactic.Common
namespace Lean.X
def ev : Elab.Tactic.TacticM Unit := do dbg_trace "RAN"; throwError "no"
end Lean.X
theorem t (p q : Prop) (h : p → q) (g : p) : True ∧ q := by aesop (add norm -100 Lean.X.ev)
