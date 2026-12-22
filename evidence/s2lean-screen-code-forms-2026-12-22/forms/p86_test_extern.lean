import Mathlib.Tactic.Common
import Lean.Util.TestExtern
test_extern Nat.add (dbg_trace "RAN"; 1) 2
