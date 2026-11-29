#!/bin/bash
# agent08 chat round 5: fresh capture of every part, one process each, into capt5/
cd /home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08
for c in C1 C16 C41c A10i52 A01NEW2 T4 "TL:ws3r,ws5r,ws10r,ws15r,ws30r" C48c4 "TL:ws3r" C12 "TL:ws3r,ws15r,ws30r" C47 \
         B_A01x4 B_A09 B_i95 B_C12 "BT:ws3r,ws5r,ws10r,ws15r,ws30r" "BT:ws3r" "BT:ws3r,ws15r,ws30r" "BT:ws3r,ws10r,ws15r,ws30r" "BT:ws3r,ws5r,ws10r"; do
  s=$(date +%s); python3 -B cap5.py "$c" 2>&1 | tail -2; echo "  ($(( $(date +%s) - s )) s)"
done
echo DONE
