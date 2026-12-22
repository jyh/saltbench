import Mathlib.Tactic.Common
import Qq
open Qq in
theorem t : True := by_elabq do
  Lean.logInfo "RAN"
  return q(True.intro)
