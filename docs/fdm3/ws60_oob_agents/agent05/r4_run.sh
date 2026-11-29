#!/bin/bash
# round 4 (agent05): fresh builds of every member, from the authors' own code, in a fresh scratch copy of the tree.
# bash r4_run.sh   -> a05/r4preds/<name>.out (r2_build.py format)
S=/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/a05
export A05_TREE=$S/tree4
OUT=$S/r4preds
H=/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05
mkdir -p $OUT
# agent01's r2/get2.py writes the copy's agent01/r2/preds (needed by its r2/new2.py, C65)
(cd $A05_TREE/agent01/r2 && python3 -B get2.py C41c > $OUT/a01_get_C41c.log 2>&1 && python3 -B get2.py B41 > $OUT/a01_get_B41.log 2>&1 \
  && cd $H && python3 -B r3_c65.py > $OUT/C65a01.out 2> $OUT/C65a01.err) &
for n in C1 C16 C41c A01NEW2 C47 C48c4 C48c8 C12 C13 A10i52 "A10i52L:ws3r,ws10r,ws15r,ws30r" "A10i52L:ws3r" \
         "A10i52L:ws3r,ws15r,ws30r" "A10turnbase:ws3r,ws5r,ws10r" "A10turnbase:ws3r,ws10r,ws15r,ws30r" "A10turnbase:ws3r" \
         "A10turnbase:ws3r,ws15r,ws30r"; do
  (cd $H && python3 -B r2_build.py "$n" > "$OUT/$n.out" 2> "$OUT/$n.err") &
done
wait
ls -la $OUT
