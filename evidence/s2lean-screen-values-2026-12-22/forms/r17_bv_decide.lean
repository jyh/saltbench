import Std.Tactic.BVDecide
theorem t (a : BitVec 8) : a &&& a = a := by bv_decide
#print axioms t
