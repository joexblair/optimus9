#!/bin/bash
# round 6 (agent10): fresh rebuild of every member from its author's builder, one process each, then parts and unions.
cd /home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent10
for c in C1 C12 C16 C47; do echo "== xc_dump $c $(date -u +%F' '%T)"; python3 -B xc_dump.py $c > xc/$c.r6log 2>&1; echo "rc $?"; done
for c in A01NEW2 C41c C48c4 C48c8; do echo "== r2_dump $c $(date -u +%F' '%T)"; python3 -B r2_dump.py $c > xc/$c.r6log 2>&1; echo "rc $?"; done
echo "== PARTS $(date -u +%F' '%T)"; python3 -B r4/r4_build.py PARTS > r6/parts.log 2>&1; echo "rc $?"
echo "== UNIONS $(date -u +%F' '%T)"; python3 -B r4/r4_build.py UNIONS > r6/unions.log 2>&1; echo "rc $?"
echo "== done $(date -u +%F' '%T)"
