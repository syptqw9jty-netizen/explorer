#!/bin/bash
# KTX2 (UASTC) für alle aufbereiteten Dateien, die fertig sind und noch keine KTX2-Fassung haben. Wiederholt, bis keine neuen mehr kommen.
cd /home/claude/werk
B=/home/claude/out/bereit
for runde in $(seq 1 200); do
  neu=0
  for f in $(find $B -name '*.glb' -not -path '*/ktx2/*' | sort); do
    r=${f#$B/}; z=$B/ktx2/$r
    [ -f "$z" ] && continue
    # nur, wenn der Stapel die Datei abgeschlossen hat (Eintrag im Protokoll)
    grep -q "\"name\": \"${r%.glb}\"" /home/claude/out/batchA.json /home/claude/out/batchB.json 2>/dev/null || continue
    mkdir -p $(dirname $z); s=$(date +%s)
    node ktx2.mjs "$f" "$z.tmp.glb" > /tmp/ktx_last.txt 2>&1 && mv "$z.tmp.glb" "$z" && echo "$r $(tail -1 /tmp/ktx_last.txt | sed 's#.*Bilder#Bilder#') $(( $(date +%s)-s ))s" || echo "$r FEHLER $(tail -2 /tmp/ktx_last.txt)"
    neu=1
  done
  [ $neu = 0 ] && { pgrep -f "skript/batch.py|python3 batch.py" >/dev/null || break; sleep 30; }
done
echo KTX-ENDE
