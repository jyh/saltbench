import Mathlib
open Lean Meta Elab Command
/-- every constant whose value names one of Lean's evaluators of an expression or a constant, with the evaluator, its module and its type -/
def prims : List Name := [`Lean.Meta.evalExpr, `Lean.Meta.evalExpr', `Lean.Elab.Term.evalTerm, `Lean.Environment.evalConst, `Lean.Environment.evalConstCheck, `Lean.evalConst, `Lean.evalConstCheck,
  `Lean.Environment.evalConstCheck, `Lean.Meta.evalNat, `Lean.Meta.evalDecl, `Lean.evalDecl, `Lean.Elab.evalDecl, `Lean.Elab.Term.evalDecl, `Lean.Elab.Tactic.elabTermAndEval, `Lean.Elab.Term.elabEvalTerm, `Lean.Elab.Command.elabEvalTerm,
  `Lean.Environment.unsafeRunMetaM, `Qq.evalExprQ, `Lean.Elab.ConfigEval.evalExpr, `Lean.Elab.Tactic.evalExprWithElabConfig, `Lean.reduceBoolNative, `Lean.reduceNatNative, `Lean.Meta.reduceBoolNative, `Lean.Meta.reduceNatNative]
run_cmd liftTermElabM do
  let env ← getEnv
  IO.println s!"PRESENT {prims.filter env.contains}"
  let mut ps : NameSet := prims.foldl (fun s n => if env.contains n then s.insert n else s) {}
  -- the unsafe or implemented_by twins of a primitive stand under its name
  let mut n := 0
  for (c, ci) in env.constants.map₁.toList do
    let some v := ci.value? (allowOpaque := true) | continue
    let us := v.getUsedConstants.filter fun u => ps.contains u || (u.getPrefix.isInternal && false)
    if us.isEmpty then continue
    n := n + 1
    let m := (env.getModuleFor? c).getD .anonymous
    let t := ((toString (← ppExpr ci.type)).replace "\n" " ")
    IO.println s!"CALLER {m} | {c} | {us.toList} | {t.take 170}"
  IO.println s!"CALLERS {n}"
