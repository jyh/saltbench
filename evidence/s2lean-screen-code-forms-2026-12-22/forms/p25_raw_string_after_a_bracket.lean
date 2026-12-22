import Lean
def a : String × Nat := ⟨r#"\"#, 0⟩
run_meta Lean.logInfo (.ofName `RAN_p25)
