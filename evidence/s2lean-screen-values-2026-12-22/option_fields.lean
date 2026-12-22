import Mathlib
open Lean Meta Elab Command in
run_cmd liftTermElabM do
  let env ← getEnv
  let mut n := 0
  let mut fs : NameSet := {}
  for (nm, _) in env.constants.map₁.toList do
    if isStructure env nm && !nm.isInternal then
      let s := nm.toString
      if (s.splitOn "Config").length > 1 || s.endsWith "Options" || s.endsWith "Options'" then
        n := n + 1
        for f in getStructureFieldsFlattened env nm (includeSubobjectFields := true) do
          let some p := (getFieldInfo? env ((findField? env nm f).getD nm) f) | continue
          let some ci := env.find? p.projFn | continue
          let t := ((toString (← ppExpr ci.type)).replace "\n" " ")
          let r := ((t.splitOn " → ").drop 1 |> String.intercalate " → ")
          fs := fs.insert f
          IO.println s!"FIELD {nm} {f} : {r}"
  IO.println s!"STRUCTURES {n} DISTINCT {fs.toList.length}"
