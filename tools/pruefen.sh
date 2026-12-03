#!/bin/sh
# Vor jedem Commit ausfuehren: doppelte Funktionsnamen und globale Variablen ueberdecken sich in westerntor.html
# still (zuletzt RING/ringTick v13-81, sgNah/sgLaden v13-91). Bricht mit Fehler ab, wenn etwas doppelt ist.
f=${1:-daemmerungsrand/westerntor.html}
d=$(grep -o "function [a-zA-Z_\$][a-zA-Z0-9_\$]*(" "$f" | sort | uniq -d)
if [ -n "$d" ]; then echo "Doppelte Funktionsnamen: $d"; exit 1; fi
v=$(grep -o "^var [A-Z][A-Z0-9_]\{2,\}=\|;var [A-Z][A-Z0-9_]\{2,\}=" "$f" | sed 's/^;//' | sort | uniq -d | grep -v "^var ZT=$")
if [ -n "$v" ]; then echo "Doppelte Variablen: $v"; exit 1; fi
echo "pruefen: ok"
