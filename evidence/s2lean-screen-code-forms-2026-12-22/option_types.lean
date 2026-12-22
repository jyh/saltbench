import Mathlib
open Lean Meta Elab Command in
run_cmd liftTermElabM do
  let env ← getEnv
  let cs := [`Mathlib.Meta.FunProp.Config, `Mathlib.Tactic.Tauto.Config, `Mathlib.Tactic.DepRewrite.Config, `Mathlib.Tactic.GRewrite.Config, `Congr!.Config, `Mathlib.Tactic.Abel.AbelNF.Config,
    `Mathlib.Tactic.Linarith.LinarithConfig, `Mathlib.Tactic.RingNF.Config, `Mathlib.Tactic.CC.CCConfig, `Mathlib.Tactic.Push.Config, `Plausible.Configuration, `Batteries.Tactic.Congr.Config, `Batteries.Tactic.GeneralizeProofs.Config,
    `Lean.Meta.ExtractLetsConfig, `Lean.Meta.LiftLetsConfig, `Lean.Parser.Tactic.LibrarySearchConfig, `Lean.Elab.Tactic.Do.VCGen.Config, `Lean.Elab.Tactic.BVDecide.Frontend.BVDecideConfig,
    `Lean.Meta.SolveByElim.SolveByElimConfig, `Lean.Meta.SolveByElim.ApplyRulesConfig, `Lean.Meta.Simp.NormCastConfig, `Lean.Try.Config, `Lean.Meta.Simp.Config, `Lean.Meta.Simp.ConfigCtx, `Lean.Meta.DSimp.Config,
    `Lean.Meta.Rewrite.Config, `Lean.Meta.Omega.OmegaConfig, `Lean.Parser.Tactic.DecideConfig, `Lean.Grind.Config, `Lean.Grind.ConfigInteractive, `Lean.Grind.CutsatConfig, `Lean.Grind.GrobnerConfig, `Aesop.Options, `Lean.Meta.ApplyConfig]
  let mut absent := #[]
  for c in cs do
    if !isStructure env c then absent := absent.push c; continue
    for f in getStructureFieldsFlattened env c (includeSubobjectFields := false) do
      let some o := findField? env c f | continue
      let some fi := getFieldInfo? env o f | continue
      let some ci := env.find? fi.projFn | continue
      let t := toString (← ppExpr ci.type)
      let r := ((t.splitOn " → ").drop 1 |> String.intercalate " → ")
      if r != "Bool" && r != "ℕ" && r != "Option ℕ" then IO.println s!"{c} {f} : {r}"
  IO.println s!"RECORDS {cs.length - absent.size} ABSENT {absent}"
