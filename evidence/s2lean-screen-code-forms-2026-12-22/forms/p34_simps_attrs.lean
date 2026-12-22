import Mathlib.Tactic.Common
namespace Lean
def myAttrs : Array Elab.Attribute := dbg_trace "RAN"; #[]
end Lean
@[simps (config := { attrs := Lean.myAttrs })] def e : Nat × Nat := (1, 2)
