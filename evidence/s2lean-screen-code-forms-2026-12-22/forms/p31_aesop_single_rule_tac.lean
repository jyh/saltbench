import Mathlib.Tactic.Common
@[aesop norm -100] def ev : Aesop.SingleRuleTac := fun _ => do dbg_trace "RAN"; throw default
theorem t : True ∧ True := by aesop
