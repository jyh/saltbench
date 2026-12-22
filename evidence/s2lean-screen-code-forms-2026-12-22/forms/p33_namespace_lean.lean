import Mathlib.Tactic.Common
namespace Lean
abbrev R := MVarId → Meta.MetaM (Array (String × Float))
end Lean
@[aesop norm -100] def ev : Lean.R := fun _ => do dbg_trace "RAN"; return #[]
theorem t : True ∧ True := by aesop
