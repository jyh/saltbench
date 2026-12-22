import Mathlib.Tactic.Common
namespace Foo
def true : Bool := dbg_trace "RAN"; Bool.true
example (a : Nat) : a + 0 = a := by simp (config := { decide := true })
end Foo
