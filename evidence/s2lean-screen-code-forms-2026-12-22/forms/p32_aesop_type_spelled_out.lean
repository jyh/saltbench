import Mathlib.Tactic.Common
@[aesop norm -100] def ev (_ : Aesop.RuleTacInput) : Aesop.BaseM Aesop.RuleTacOutput := do dbg_trace "RAN"; throw default
theorem t : True ∧ True := by aesop
