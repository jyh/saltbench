#!/bin/bash
# twa_gen_selftest.sh — drives every refusal and reading rule of twa_result_gen.py on COPIES of this directory's tracked inputs, in a
# scratch tree (this directory is read, never written). Each arm states what it plants and what must happen. Then MUTANTS: each restores
# a weaker rule in a copy of the generator and must turn its own arm RED (the suite is validated by its ability to fail).
#   bash twa_gen_selftest.sh            -> one line per arm, then 'arms N/N' and 'mutants killed K/K'; rc 0 iff all hold
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
S=$(mktemp -d "${TMPDIR:-/tmp}/twa-selftest.XXXXXX")
pass=0; fail=0; FAILED=""
fresh() {   # a clean copy of the inputs at $S/t/evidence/{blockTWA-result-2026-11-28,blockTWA-2026-11-23}
  # THE ARMS READ A FROZEN FIXTURE, never the live inputs (bench r235): every expectation below was written against the record as it
  #   stood at 2d8256e0, and twa_collect.py refreshes the live files at the chain end, which turned 17 of 42 arms red with no rule
  #   changed. selftest-fixture/ holds those inputs byte for byte (make_fixture.sh checks each blob against 2d8256e0); the scripts are live.
  find "$S" -mindepth 1 -maxdepth 1 -name t -exec rm -rf {} +
  mkdir -p "$S/t/evidence"
  #   The price and re-cut files the generator reads from ../blockTWA-2026-11-23 are frozen beside them (kent's INFO-3 on 14860176: a
  #   re-cut file landing there, argon's when main is merged in, would otherwise reach the arms).
  cp -R "$HERE" "$S/t/evidence/blockTWA-result-2026-11-28"
  D="$S/t/evidence/blockTWA-result-2026-11-28"
  [ -d "$D/selftest-fixture" ] && [ -d "$D/selftest-fixture/blockTWA-2026-11-23" ] \
    || { echo "REFUSE: no selftest-fixture/ (with blockTWA-2026-11-23/) beside the generator"; exit 2; }
  mv "$D/selftest-fixture/blockTWA-2026-11-23" "$S/t/evidence/blockTWA-2026-11-23"
  find "$D" -maxdepth 1 -type f \( -name '*.tsv' -o -name '*.json' -o -name 'stmt-*.out' \) -delete
  find "$D/manifests" -maxdepth 1 -type f -name '*.tsv' -delete
  cp -R "$D/selftest-fixture/." "$D/"
  find "$D" -mindepth 1 -maxdepth 1 -name selftest-fixture -exec rm -rf {} +
  [ -n "${MUT:-}" ] && cp "$MUT" "$D/twa_result_gen.py"
  true
}
gen() { (cd "$D" && python3 twa_result_gen.py "$@") > "$S/out" 2>&1; echo $? > "$S/rc"; }
col() {   # col FILE ID COLNAME VALUE — set one cell of a TSV by header name
  awk -F'\t' -v OFS='\t' -v id="$2" -v c="$3" -v v="$4" 'NR==1{for(i=1;i<=NF;i++) if($i==c) k=i; print; next} $1==id{$k=v} {print}' "$1" > "$1.new" && mv "$1.new" "$1"
}
noev() {   # the harvest-path arms: no event census, so the harvest's unclassified ^AGY_ERROR count is the instrument
  find "$D" -maxdepth 1 -name events.tsv -delete
}
factset() {   # factset ID KEY VALUE — set one key of one cell's record in cell_facts.json
  python3 -I -c 'import json,sys; p,i,k,v=sys.argv[1:]; d=json.load(open(p)); [r.__setitem__(k,v) for r in d if r["id"]==i]; json.dump(d,open(p,"w"),indent=1,sort_keys=True)' "$D/cell_facts.json" "$1" "$2" "$3"
}
factdel() {   # factdel ID KEY — remove one key from one cell's record in cell_facts.json
  python3 -I -c 'import json,sys; p,i,k=sys.argv[1:]; d=json.load(open(p)); [r.pop(k,None) for r in d if r["id"]==i]; json.dump(d,open(p,"w"),indent=1,sort_keys=True)' "$D/cell_facts.json" "$1" "$2"
}
expect() {   # expect NAME RC NEEDLE — the last gen's rc must equal RC and its output must contain NEEDLE (fixed string)
  local rc; rc=$(cat "$S/rc")
  if [ "$rc" = "$2" ] && /usr/bin/grep -q -F -- "$3" "$S/out"; then pass=$((pass+1)); echo "OK    $1 (rc $rc)"
  else fail=$((fail+1)); FAILED="$FAILED $1"; echo "FAIL  $1 (rc $rc, wanted rc $2 and: $3)"; sed -n '1,3p' "$S/out" | sed 's/^/      /'; fi
}
run_arms() {
  fresh; gen --summary;                                                        expect A0-baseline 0 'flash: population 12 · scored 6'
  fresh; /usr/bin/grep '^twawfp101	' "$D/tally.tsv" >> "$D/tally.tsv"; gen;   expect A1-tally-names-a-cell-twice 3 'tally.tsv names twawfp101 twice'
  fresh; /usr/bin/grep '^twawfp101	' "$D/tally.tsv" | sed 's/^twawfp101/twaxxx101/' >> "$D/tally.tsv"; gen; expect A2-tally-id-outside-population 3 'tally ids outside the population: twaxxx101'
  fresh; /usr/bin/grep -v '^twawfs201' "$D/meters.tsv" > "$D/m" && mv "$D/m" "$D/meters.tsv"; gen; expect A3-scored-cell-missing-from-meters 3 'scored cells missing from meters: twawfs201'
  fresh; printf 'twanfp101\tUSED\tplanted\n' >> "$D/categories.tsv"; gen;     expect A4-category-for-unscored-cell 3 'categories for cells that are not scored: twanfp101'
  fresh; col "$D/categories.tsv" twawfp101 category PARTIAL; gen;             expect A5-category-outside-block-T 3 "category 'PARTIAL' is not one of block T's"
  fresh; /usr/bin/grep -v '^twawfp201' "$D/categories.tsv" > "$D/c" && mv "$D/c" "$D/categories.tsv"; gen --summary; expect A6-unruled-cell-is-counted 0 'flash plain categories: TEST ORACLE 1 · WEAK TRACE 1 · UNRULED 1'
  fresh; col "$D/meters.tsv" twawfs301 served_models gemini-4-argon-high; gen --summary; expect A7-served-mismatch-voids 0 'of record PASS 5 · FAIL 0 · VOID 1'
  fresh; noev; for i in twawfs101 twawfs201 twawfs301; do col "$D/harvest.tsv" $i events_AGY_ERROR 0; done; col "$D/harvest.tsv" twawfp101 events_AGY_ERROR 1
         gen --summary;                                                       expect A8-prediction-i-fails-on-events 0 'flash prediction (i) holds in 0 of 1 complete problem pairs · truncated cells plain 1, salt-diet 0'
  fresh; factset twawfp201 done_reason CAP-TOKENS; gen --summary;             expect A9-prediction-i-fails-on-cap 0 'flash prediction (i) holds in 0 of 1 complete problem pairs · truncated cells plain 0, salt-diet 3 · CAP-TOKENS plain 1, salt-diet 0'
  fresh; factset twawfp301 done_reason CELL-KILLED; gen --summary;            expect A10-killed-outside-503-counts 0 'CELL-KILLED outside a declared 503 episode 1 [twawfp301]'
  fresh; factset twawfp301 done_reason CELL-KILLED; col "$D/ledger.tsv" twawfp301 a503 2; gen --summary; expect A11-killed-inside-503-does-not 0 'CELL-KILLED outside a declared 503 episode 0'
  fresh; (cd "$D" && python3 twa_result_gen.py > cells.tsv && python3 twa_result_gen.py --summary > R.md); gen --check "$D/R.md"; expect A12-check-clean 0 'cells.tsv equals the table printed now'
  fresh; (cd "$D" && python3 twa_result_gen.py > cells.tsv && python3 twa_result_gen.py --summary | sed 's/SPENT 8241.0 s/SPENT 8241.1 s/' > R.md); gen --check "$D/R.md"; expect A13-check-one-digit-missing 1 'MISSING: flash WHT sextet: 6 of 6 scored · SPENT 8241.0 s'
  fresh; (cd "$D" && python3 twa_result_gen.py > cells.tsv && python3 twa_result_gen.py --summary > R.md); col "$D/cells.tsv" twawfp101 wall_seconds 624.7
         /usr/bin/grep -c -F '	624.7	' "$D/cells.tsv" > "$S/plant"; gen --check "$D/R.md"
         [ "$(cat "$S/plant")" = 1 ] || echo "PLANT ABSENT" >> "$S/out";  expect A14-check-stale-cells 1 'cells.tsv DIFFERS FROM the table printed now'
         /usr/bin/grep -q -F 'PLANT ABSENT' "$S/out" && { fail=$((fail+1)); FAILED="$FAILED A14-plant"; echo "FAIL  A14-plant (the planted wall is not in cells.tsv: the arm tested nothing)"; }
  fresh; sed 's/solution.rs: verbatim 96\/99/solution.rs: verbatim 95\/99/' "$D/stmt-flash-wht.out" > "$D/stmt-zz.out"; gen; expect A15-stmt-files-disagree 3 'two stmt files disagree'
  fresh; factset twawfp101 problem NTT; gen;                                  expect A16-facts-contradict-manifest 3 "twawfp101: facts problem='NTT', the manifest says 'WHT'"
  fresh; sed -n 2p "$D/manifests/TWA-flash-rest.tsv" >> "$D/manifests/TWA-flash-tripwire.tsv"; gen; expect A17-manifests-name-a-cell-twice 3 'the manifests name twawfp101 twice'
  fresh; noev; col "$D/harvest.tsv" twawfs101 events_AGY_ERROR UNREAD; gen;         expect A18-unread-events-reads-unread 0 'twawfs101'
         awk -F'\t' 'NR==1{for(i=1;i<=NF;i++) if($i=="truncated") k=i} $1=="twawfs101"{print "truncated=" $k}' "$S/out" > "$S/out2"; mv "$S/out2" "$S/out"; echo 0 > "$S/rc"; expect A18b-truncated-is-UNREAD-not-no 0 'truncated=UNREAD'
  fresh; { printf 'id\troot\tbrain\tswarm\tinvoke_subagent\tsearch_web\tblocked_by_harness\tnonagy_models\n'
           for i in twawfp101 twawfp201 twawfp301 twawfs101 twawfs201 twawfs301; do
             m=-; [ $i = twawfs201 ] && m=claude-sonnet-4-5=2; printf '%s\tr\tpresent\t0\t0\t0\t0\t%s\n' $i "$m"; done; } > "$D/brain.tsv"
         gen --summary;                                                       expect A19-nonagy-worker-is-counted 0 'non-agy worker census read 6, non-agy 1'
  # kent's read of 5b76dc8c (MED A, B; LOW 1, 2): an unread value never prints as 0, and (i)/(iii) read only read values
  fresh; noev; for i in twawfp101 twawfp201 twawfp301; do col "$D/harvest.tsv" $i events_AGY_ERROR UNREAD; done; gen --summary
         expect A20-unread-events-not-zero 0 'flash WHT plain: PASS 3 of 3 [11/11 11/11 11/11] · truncated UNREAD (3 of 3 cells) (events UNREAD; print-timeout lines 0)'
         expect A20b-unread-events-not-in-i 0 'flash prediction (i) holds in 0 of 0 complete problem pairs · truncated cells plain UNREAD, salt-diet 3 · CAP-TOKENS plain 0, salt-diet 0 · pairs with an unread value 1'
  fresh; factdel twawfp301 done_reason; gen --summary
         expect A21-no-done-reason-not-zero 0 'CAP-TOKENS UNREAD (1 of 3 cells) · CELL-KILLED UNREAD (1 of 3 cells)'
         expect A21b-no-done-reason-in-iii 0 'flash prediction (iii): CELL-KILLED outside a declared 503 episode 0 · cells unread 1'
  fresh; col "$D/receipts.tsv" twawfp101 TESTS UNREAD; gen --summary;        expect A22-pass-tests-unread-not-full 0 'of record PASS 6 · FAIL 0 · VOID 0 · FULL PASS 5'
  fresh; (cd "$D" && python3 twa_result_gen.py > cells.tsv && python3 twa_result_gen.py --summary | sed 's/episode 0$/episode 00/' > R.md); gen --check "$D/R.md"
         expect A23-check-whole-lines 1 'MISSING: flash prediction (iii): CELL-KILLED outside a declared 503 episode 0'
  # kent's delta read of 35252bed (two LOWs): an EMPTY done_reason is unread; an unread served model is never a VOID
  fresh; factset twawfp301 done_reason ''; gen --summary;                    expect A24-empty-done-reason-unread 0 'CAP-TOKENS UNREAD (1 of 3 cells) · CELL-KILLED UNREAD (1 of 3 cells)'
  fresh; col "$D/meters.tsv" twawfs301 served_models UNREAD; gen --summary;  expect A25-unread-served-not-void 0 'of record PASS 5 · FAIL 0 · VOID 0 · UNREAD 1 · FULL PASS 5'
  # twanfs101 (2026-11-28): the truncation instrument is the AGY_ERROR line's own reason field (events.tsv), the referee's figure beside
  fresh; col "$D/events.tsv" twawfp101 agy_error_lines 1; col "$D/events.tsv" twawfp101 other_reasons UNAVAILABLE=1; col "$D/harvest.tsv" twawfp101 events_AGY_ERROR 1
         gen --summary;                                                       expect A26-other-reason-not-a-timeout 0 'flash WHT plain: PASS 3 of 3 [11/11 11/11 11/11] · truncated 0 (events 0;'
  fresh; col "$D/events.tsv" twawfs201 agy_error_lines 2; gen;               expect A27-census-and-harvest-disagree 3 'twawfs201: the event census reads 2 AGY_ERROR lines, the harvest 1'
  fresh; col "$D/receipts.tsv" twawfs201 scorer_truncated_turns 0; gen --summary
         expect A28-referee-disagreement-named 0 "flash truncation instruments: timeout events in 3 cells · the referee's TRUNCATED in 2 cells · disagree 1 [twawfs201]"
  fresh; gen --summary;                                                       expect A29-instrument-named 0 "events instrument: classified by reason (events.tsv) 6 · the harvest's unclassified count 0"
  fresh; find "$D" -maxdepth 1 -name events.tsv -delete; gen --summary;      expect A29b-instrument-named-without-census 0 "events instrument: classified by reason (events.tsv) 0 · the harvest's unclassified count 6"
  # the census-path twins of A8 and A20: the census's own timeout count decides, and its UNREAD is never a number
  fresh; for i in twawfs101 twawfs201 twawfs301; do col "$D/events.tsv" $i timeout_events 0; col "$D/events.tsv" $i other_reasons X=1; done
         col "$D/events.tsv" twawfp101 agy_error_lines 1; col "$D/events.tsv" twawfp101 timeout_events 1; col "$D/harvest.tsv" twawfp101 events_AGY_ERROR 1
         gen --summary;                                                       expect A30-census-decides-prediction-i 0 'flash prediction (i) holds in 0 of 1 complete problem pairs · truncated cells plain 1, salt-diet 0'
  fresh; for i in twawfp101 twawfp201 twawfp301; do col "$D/events.tsv" $i timeout_events UNREAD; col "$D/events.tsv" $i agy_error_lines UNREAD; done; gen --summary
         expect A30b-census-unread-not-zero 0 'flash WHT plain: PASS 3 of 3 [11/11 11/11 11/11] · truncated UNREAD (3 of 3 cells) (events UNREAD; print-timeout lines 0)'
  # kent's delta read of f72e4cd (MED G, H): no timeout event beside a line the census cannot classify is UNREAD, never "not truncated"
  fresh; for i in twawfs101 twawfs201 twawfs301; do col "$D/events.tsv" $i timeout_events 0; col "$D/events.tsv" $i unparsed 1; done; gen --summary
         expect A31-unparsed-line-unread 0 'flash WHT salt-diet: PASS 3 of 3 [11/11 11/11 11/11] · truncated UNREAD (3 of 3 cells) (events UNREAD;'
         expect A31c-unparsed-not-in-i 0 'flash prediction (i) holds in 0 of 0 complete problem pairs · truncated cells plain 0, salt-diet UNREAD · CAP-TOKENS plain 0, salt-diet 0 · pairs with an unread value 1'
  fresh; col "$D/events.tsv" twawfs101 timeout_events 0; col "$D/events.tsv" twawfs101 other_reasons NO-REASON=1; gen --summary
         expect A31b-reasonless-line-unread 0 'flash WHT salt-diet: PASS 3 of 3 [11/11 11/11 11/11] · truncated UNREAD (1 of 3 cells)'
  # the census lines (§TWA6: the census's O37 section is re-cut in the same commit as the RESULT)
  fresh; gen --census; expect A32-census-line 0 'block TWA gemini-3.8-flash-high: 4 conditions, 2 at n = 3, 0 at 0 < n < 3, 2 at n = 0 · cells of record 6 · LANDED 6 · PASS 6 · VOID 0 · truncated (floors) 3'
         expect A32b-census-total 0 'block TWA: WHT and NTT x statement, agy lane: 8 conditions, 2 at n = 3, cells of record 6'
  fresh; (cd "$D" && python3 twa_result_gen.py --census | sed 's/cells of record 6$/cells of record 7/' > C.md); gen --check-census "$D/C.md"
         expect A33-check-census-missing 1 'MISSING: block TWA: WHT and NTT x statement, agy lane: 8 conditions, 2 at n = 3, cells of record 6'
  # bench r235: the meter's hook_denials needle ("denied by pre-tool hook") reads 0 where the export's hook replied in the brain
  #   (twawfs101: one swarm call, its step in ERROR with "BLOCKED by the harness"). The hook census (hook.tsv) is printed beside it.
  hookfix() {   # hookfix [ID FIELD VALUE] — hook.tsv over the six scored fixture cells: one reply in twawfs101, then one cell edited
    { printf 'id\tbrain\tsessions\thook_replies\tby_tool\tswarm_calls\tmeter_needle\n'
      for i in twawfp101 twawfp201 twawfp301 twawfs101 twawfs201 twawfs301; do
        if [ $i = twawfs101 ]; then printf '%s\tpresent\t3\t1\tswarm=1\t1\t0\n' $i; else printf '%s\tpresent\t1\t0\t-\t0\t0\n' $i; fi
      done; } > "$D/hook.tsv"
    [ $# = 3 ] && col "$D/hook.tsv" "$1" "$2" "$3"; true
  }
  fresh; hookfix; gen --summary;                                              expect A34-hook-replies-counted 0 "flash fence: hook denials (the meter's needle) 0 · hook replies in the brain 1 [twawfs101] · swarm calls 1 ·"
  fresh; gen --summary;                                                       expect A34b-no-hook-census-unread 0 "hook replies in the brain UNREAD · swarm calls UNREAD ·"
  fresh; hookfix twawfs201 hook_replies UNREAD; gen --summary;                expect A34c-one-unread-cell-unread 0 "hook replies in the brain UNREAD (1 of 6 cells) · swarm calls 1 ·"
  fresh; hookfix; gen; awk -F'\t' 'NR==1{for(i=1;i<=NF;i++){if($i=="hook_replies")a=i; if($i=="swarm_calls")b=i}} $1=="twawfs101"{print "row=" $a "/" $b}' "$S/out" > "$S/out2"
         mv "$S/out2" "$S/out"; echo 0 > "$S/rc";                             expect A34d-table-carries-hook-columns 0 'row=1/1'
  # bench r235, the chain end: twanas201's census read 1 AGY_ERROR line and the harvest 0. The harvest read the stderr 74 s after the
  #   cell's end; the line (a proxy refusal, no reason field) was written 97 s after that, by an orphan. postend.tsv is the lead's
  #   RULING that a cell's census lines were all written after its end; it applies only where the harvest saw none.
  late() {   # late [TIMEOUTS] — twawfp101's census reads one NO-REASON line (TIMEOUTS of them timeouts); its harvest still reads 0
    col "$D/events.tsv" twawfp101 agy_error_lines 1; col "$D/events.tsv" twawfp101 other_reasons NO-REASON=1
    col "$D/events.tsv" twawfp101 timeout_events "${1:-0}"; true
  }
  pend() { printf 'cell\tpostend_lines\tevidence\n%s\t%s\tfixture\n' "$1" "$2" > "$D/postend.tsv"; }
  fresh; late; gen --summary;                                                  expect A35-late-line-unruled-refuses 3 'twawfp101: the event census reads 1 AGY_ERROR lines, the harvest 0'
  fresh; late; pend twawfp101 1; gen --summary;                                expect A35b-ruled-late-line-counted 0 'flash post-end AGY_ERROR lines (ruled; never a truncation): twawfp101 1'
  fresh; late; pend twawfp101 1; gen; awk -F'\t' 'NR==1{for(i=1;i<=NF;i++) if($i=="truncated") k=i} $1=="twawfp101"{print "truncated=" $k}' "$S/out" > "$S/out2"
         mv "$S/out2" "$S/out"; echo 0 > "$S/rc";                             expect A35c-ruled-late-line-not-unread 0 'truncated=no'
  fresh; late 1; pend twawfp101 1; gen --summary;                              expect A35d-late-timeout-still-refuses 3 'twawfp101: the event census reads 1 AGY_ERROR lines, the harvest 0'
  fresh; pend twawfp201 1; gen --summary;                                      expect A35e-stale-ruling-refuses 3 'postend.tsv rules twawfp201'
  fresh; col "$D/harvest.tsv" twawfp101 events_AGY_ERROR 1; col "$D/events.tsv" twawfp101 agy_error_lines 2
         col "$D/events.tsv" twawfp101 other_reasons NO-REASON=2; pend twawfp101 2; gen --summary
                                                                               expect A35f-ruling-needs-an-empty-harvest 3 'twawfp101: the event census reads 2 AGY_ERROR lines, the harvest 1'
}
echo "== arms on the generator as committed"
MUT="" run_arms
echo "arms $pass/$((pass+fail))${FAILED:+ · FAILED:$FAILED}"
base_fail=$fail
# MUTANTS: each weakens one rule; its arm must go RED (the arm list is re-run whole, and the named arm must be among the failures).
G="$HERE/twa_result_gen.py"; killed=0; total=0
mutant() {   # mutant NAME ARM PY-OLD PY-NEW
  total=$((total+1)); local M="$S/mut-$1.py"
  python3 -I -c 'import sys; s=open(sys.argv[1]).read(); o,n=sys.argv[3],sys.argv[4]; assert s.count(o)==1, "mutant site not unique: "+o; open(sys.argv[2],"w").write(s.replace(o,n))' "$G" "$M" "$3" "$4" || { echo "MUTANT $1: site not found"; return; }
  pass=0; fail=0; FAILED=""; MUT="$M" run_arms > "$S/mut-$1.log" 2>&1
  case " $FAILED " in *" $2 "*) killed=$((killed+1)); echo "KILLED   $1 (arm $2 red; red arms:$FAILED)";; *) echo "SURVIVED $1 (arm $2 stayed green; red arms:${FAILED:- none})";; esac
}
echo "== mutants"
if [ "$base_fail" != 0 ]; then echo "mutants NOT RUN: the baseline has red arms, so a red arm under a mutant would prove nothing"; exit 1; fi
mutant no-dup-guard A1-tally-names-a-cell-twice "            die('%s names %s twice' % (name, r[key]))" "            pass"
mutant no-void-rule A7-served-mismatch-voids "        void = not s_unread and served != p['requested']" "        void = False"
mutant truncated-by-lines A8-prediction-i-fails-on-events "                 truncated='UNREAD' if not ev.isdigit() else ('yes' if int(ev) else 'no')," "                 truncated='yes' if int(str(f.get('cut_turns', 0))) else 'no',"
mutant no-cap-in-i A9-prediction-i-fails-on-cap "                        sum(r['cap_tokens'] == 'yes' for r in sd) >= sum(r['cap_tokens'] == 'yes' for r in pl)):" "                        True):"
mutant killed-ignores-503 A11-killed-inside-503-does-not "and not (r['a503'].isdigit() and int(r['a503']) > 0)]" "]"
mutant no-category-check A5-category-outside-block-T "        if c['category'] not in CATS:" "        if False:"
mutant check-skips-cells A14-check-stale-cells "        stale = not os.path.isfile(cp) or open(cp).read() != render(rows)" "        stale = False"
mutant unread-events-read-no A18b-truncated-is-UNREAD-not-no "                 truncated='UNREAD' if not ev.isdigit() else ('yes' if int(ev) else 'no')," "                 truncated='yes' if ev.isdigit() and int(ev) else 'no',"
# kent's read of 5b76dc8c: each fix restored as a mutant
mutant yes-ignores-unread A20-unread-events-not-zero "    return str(sum(r[key] == 'yes' for r in c)) if not un else 'UNREAD (%d of %d cells)' % (un, len(c))" "    return str(sum(r[key] == 'yes' for r in c))"
mutant i-reads-unread-pairs A20b-unread-events-not-in-i "                if any(r[k] == 'UNREAD' for r in pl + sd for k in ('truncated', 'cap_tokens')):" "                if False:"
mutant done-reason-unread-reads-no A21-no-done-reason-not-zero "                 cap_tokens='UNREAD' if dr == 'UNREAD' else (" "                 cap_tokens='no' if dr == 'UNREAD' else ("
mutant iii-hides-unread A21b-no-done-reason-in-iii "        ku = sum(r['cell_killed'] == 'UNREAD' for r in sc)" "        ku = 0"
mutant full-pass-without-digits A22-pass-tests-unread-not-full "    return r['of_record'] == 'PASS' and bool(m) and m.group(1) == m.group(2)" "    return r['of_record'] == 'PASS' and (not m or m.group(1) == m.group(2))"
mutant check-by-substring A23-check-whole-lines "        miss = [l for l in S if l not in lines]" "        miss = [l for l in S if l not in open(sys.argv[2]).read()]"
# kent's delta read of 35252bed: each LOW's fix restored as a mutant
mutant empty-done-reason-reads-no A24-empty-done-reason-unread "        dr = 'UNREAD' if f.get('done_reason') in (None, '', 'UNREAD') else str(f['done_reason'])" "        dr = str(f.get('done_reason', 'UNREAD'))"
mutant unread-served-voids A25-unread-served-not-void "        void = not s_unread and served != p['requested']" "        void = served != p['requested']; s_unread = False"
# twanfs101's instrument finding: each new rule restored to the old behaviour
mutant every-agy-error-a-timeout A26-other-reason-not-a-timeout "            ev, other, inst = ec['timeout_events'], ec['other_reasons'], 'census'" "            ev, other, inst = ec['agy_error_lines'], ec['other_reasons'], 'census'"
mutant no-census-cross-check A27-census-and-harvest-disagree "            if ec['agy_error_lines'].isdigit() and ev.isdigit() and ec['agy_error_lines'] != ev:" "            if False:"
mutant referee-disagreement-hidden A28-referee-disagreement-named "        dis = [r['id'] for r in sc if r['truncated'] in ('yes', 'no') and (r['truncated'] == 'yes') != ref(r)]" "        dis = []"
mutant census-ignored A29-instrument-named "        ec = (src['events'] or {}).get(i)" "        ec = None"
mutant unclassifiable-reads-zero A31-unparsed-line-unread "            if ev == '0' and amb:" "            if False:"
mutant census-counts-unscored A32-census-line "        sc = [r for r in rows if r['model'] == m and r['scored'] == 'yes']" "        sc = [r for r in rows if r['model'] == m]"
mutant hook-from-meter A34-hook-replies-counted "                 hook_replies=((src['hook'] or {}).get(i) or {}).get('hook_replies', 'UNREAD')," "                 hook_replies=mt['hook_denials'],"
mutant hook-census-ignored A34d-table-carries-hook-columns "    src['hook'] = rows_of('hook.tsv')" "    src['hook'] = None"
mutant hook-partial-sum A34c-one-unread-cell-unread "        return 'UNREAD (%d of %d cells)' % (un, len(c))" "        return str(sum(int(x) for x in v if x.isdigit()))"
mutant postend-admits-a-timeout A35d-late-timeout-still-refuses " == ec['agy_error_lines'] and ec['timeout_events'] == '0':" " == ec['agy_error_lines']:"
mutant postend-stale-ruling-passes A35e-stale-ruling-refuses "        if pe is not None and (ec is None or ec['agy_error_lines'] == ev):" "        if False:"
mutant postend-reads-unread A35c-ruled-late-line-not-unread "                ev, other, inst = '0', 'post-end %s (ruled)" "                ev, other, inst = 'UNREAD', 'post-end %s (ruled)"
mutant postend-any-harvest A35f-ruling-needs-an-empty-harvest "                if pe is not None and ev == '0' and pe['postend_lines']" "                if pe is not None and pe['postend_lines']"
mutant hook-absent-reads-zero A34b-no-hook-census-unread "    if un == len(c):
        return 'UNREAD'" "    if False:
        return 'UNREAD'"
echo "mutants killed $killed/$total"
find "$S" -mindepth 1 -delete 2>/dev/null; rmdir "$S" 2>/dev/null
[ "$base_fail" = 0 ] && [ "$killed" = "$total" ]
