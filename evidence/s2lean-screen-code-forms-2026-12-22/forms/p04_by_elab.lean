import Mathlib.Tactic.Common
theorem t : True := by_elab do
  Lean.logInfo "RAN"
  return .const ``True.intro []
