#!/bin/bash
# round 5 (agent05): fresh builds of every member, from the authors' own code, in a fresh scratch copy of the tree (tree5).
# bash r5_run.sh   -> a05/r5preds/<name>.out (r2_build.py format)
S=/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/a05
export A05_TREE=$S/tree5
OUT=$S/r5preds
H=/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05
mkdir -p $OUT
for n in C1 C16 C41c A01NEW2 C47 C48c4 C12 C53 C23 A10i52 \
         "A10i52L:ws3r,ws10r,ws15r,ws30r" "A10i52L:ws3r" "A10i52L:ws3r,ws15r,ws30r" "A10i52L:ws3r,ws5r,ws10r,ws15r,ws30r" \
         "A10turnbase:ws3r,ws5r,ws10r" "A10turnbase:ws3r,ws10r,ws15r,ws30r" "A10turnbase:ws3r" \
         "A10turnbase:ws3r,ws15r,ws30r" "A10turnbase:ws3r,ws5r,ws10r,ws15r,ws30r"; do
  (cd $H && python3 -B r2_build.py "$n" > "$OUT/$n.out" 2> "$OUT/$n.err") &
done
wait
ls -la $OUT | awk '{print $5, $9}'
