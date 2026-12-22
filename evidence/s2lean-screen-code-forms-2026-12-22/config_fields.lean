import Mathlib
open Lean Meta Elab Command in
run_cmd liftTermElabM do
  let env ← getEnv
  -- every structure of the pinned packages named *Config*, *Configuration or Options, with each field that is a function or a monadic value
  let mut n := 0
  for (nm, _) in env.constants.map₁.toList do
    if isStructure env nm && !nm.isInternal then
      let s := nm.toString
      if (s.splitOn "Config").length > 1 || s.endsWith "Options" || s.endsWith "Options'" then
        n := n + 1
        for f in getStructureFieldsFlattened env nm (includeSubobjectFields := false) do
          let some p := (getFieldInfo? env ((findField? env nm f).getD nm) f) | continue
          let some ci := env.find? p.projFn | continue
          let t := (toString (← ppExpr ci.type)).replace "TransparencyMode" "" |>.replace "StructMode" ""
          let bad := (t.splitOn "M ").length > 1 || (t.splitOn "→").length > 2
          if bad then IO.println s!"FIELD {nm} {f} : {← ppExpr ci.type}"
  IO.println s!"STRUCTURES {n}"
