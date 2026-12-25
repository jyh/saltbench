import Mathlib.Tactic.Common
namespace Nat
def foo : Nat := dbg_trace "RAN"; 500
end Nat
example (a : Nat) : a + 0 = a := by simp (config := { maxSteps := .foo })
