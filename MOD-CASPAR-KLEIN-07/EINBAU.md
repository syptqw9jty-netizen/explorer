# Caspar Klein · Spielmodelle 07

Beide Dateien sind eigenständig. Die Texturen sind im GLB enthalten. Die Gelenke und alle 57 Formen am Kopf sind in beiden Stufen vorhanden. Die Spielfigur steht auf der lokalen Ebene Y = 0 und blickt nach +Z. Positionen und Dreiecke entsprechen den Spielmodellen aus dem großen Paket. Für diese Beigabe wurden Texturen als JPEG, Knochenindizes als Byte und Gewichte als normierte 16-Bit-Werte gespeichert.

| Stufe | Dreiecke | Bytes | Einsatz |
|---|---:|---:|---|
| LOD0 | 59.470 | 4.936.676 | Spielansicht |
| LOD1 | 11.761 | 1.402.440 | Entfernung |

Beide Dateien wurden im glTF Validator mit null Fehlern und null Warnungen geprüft und in Three.js bei neutraler Beleuchtung und Abendlicht geladen. Bewegung und Fingerprobe wurden im Viewer aufgerufen. Die reale Bildrate und das Zusammenspiel mit den übrigen Figuren sind offen. Die Vorschau zeigt links LOD0, in der Mitte LOD0 im Porträt und rechts LOD1.

### Bewegungen

| Clip | Länge | Einsatz |
|---|---:|---|
| Avatar_Idle | 8,00 s | Atmen, kleine Kopfdrehung und Blinzeln |
| Pruefung | 8,00 s | Links und rechts bei 1 und 3 s, oben und unten bei 4,2 und 5,15 s. Lidschluss unter anderem bei 1,5 s, Mundöffnung bei 6,23 s und kleines Lächeln bei 7,06 s |
| Gehen | 1,44 s | Zwei Schritte am Ort, nur Ganzfigur |
| Gespraech | 5,00 s | Stumme Vokalfolge mit Blickwechsel, Kiefer und Brauen |
| Fingerprobe | 3,20 s | Beugen und Strecken beider Hände mit stärkster Beugung bei 1,32 s, nur Ganzfigur |

### Gelenke in der Reihenfolge der Skin

Die vollständige Figur hat 62 Gelenke. Die ersten sechs stehen auch in der Büste zur Verfügung. Links und rechts beziehen sich auf die Figur selbst.

- `mixamorig:Chest`, `mixamorig:Neck`, `mixamorig:Head`, `mixamorig:Jaw`
- `mixamorig:LeftEye`, `mixamorig:RightEye`, `mixamorig:Hips`, `mixamorig:Spine`
- `mixamorig:Spine1`, `mixamorig:Spine2`, `mixamorig:LeftShoulder`, `mixamorig:LeftArm`
- `mixamorig:LeftForeArm`, `mixamorig:LeftHand`, `mixamorig:LeftUpLeg`, `mixamorig:LeftLeg`
- `mixamorig:LeftFoot`, `mixamorig:LeftToeBase`, `Stoff_LeftKnie`, `Stoff_LeftVorn`
- `Stoff_LeftHinten`, `mixamorig:RightShoulder`, `mixamorig:RightArm`, `mixamorig:RightForeArm`
- `mixamorig:RightHand`, `mixamorig:RightUpLeg`, `mixamorig:RightLeg`, `mixamorig:RightFoot`
- `mixamorig:RightToeBase`, `Stoff_RightKnie`, `Stoff_RightVorn`, `Stoff_RightHinten`
- `mixamorig:LeftHandPinky1`, `mixamorig:LeftHandPinky2`, `mixamorig:LeftHandPinky3`, `mixamorig:LeftHandRing1`
- `mixamorig:LeftHandRing2`, `mixamorig:LeftHandRing3`, `mixamorig:LeftHandMiddle1`, `mixamorig:LeftHandMiddle2`
- `mixamorig:LeftHandMiddle3`, `mixamorig:LeftHandIndex1`, `mixamorig:LeftHandIndex2`, `mixamorig:LeftHandIndex3`
- `mixamorig:LeftHandThumb1`, `mixamorig:LeftHandThumb2`, `mixamorig:LeftHandThumb3`, `mixamorig:RightHandPinky1`
- `mixamorig:RightHandPinky2`, `mixamorig:RightHandPinky3`, `mixamorig:RightHandRing1`, `mixamorig:RightHandRing2`
- `mixamorig:RightHandRing3`, `mixamorig:RightHandMiddle1`, `mixamorig:RightHandMiddle2`, `mixamorig:RightHandMiddle3`
- `mixamorig:RightHandIndex1`, `mixamorig:RightHandIndex2`, `mixamorig:RightHandIndex3`, `mixamorig:RightHandThumb1`
- `mixamorig:RightHandThumb2`, `mixamorig:RightHandThumb3`

### Die 52 ARKit-Namen am Kopf

- `browDownLeft`, `browDownRight`, `browInnerUp`, `browOuterUpLeft`
- `browOuterUpRight`, `cheekPuff`, `cheekSquintLeft`, `cheekSquintRight`
- `eyeBlinkLeft`, `eyeBlinkRight`, `eyeLookDownLeft`, `eyeLookDownRight`
- `eyeLookInLeft`, `eyeLookInRight`, `eyeLookOutLeft`, `eyeLookOutRight`
- `eyeLookUpLeft`, `eyeLookUpRight`, `eyeSquintLeft`, `eyeSquintRight`
- `eyeWideLeft`, `eyeWideRight`, `jawForward`, `jawLeft`
- `jawOpen`, `jawRight`, `mouthClose`, `mouthDimpleLeft`
- `mouthDimpleRight`, `mouthFrownLeft`, `mouthFrownRight`, `mouthFunnel`
- `mouthLeft`, `mouthLowerDownLeft`, `mouthLowerDownRight`, `mouthPressLeft`
- `mouthPressRight`, `mouthPucker`, `mouthRight`, `mouthRollLower`
- `mouthRollUpper`, `mouthShrugLower`, `mouthShrugUpper`, `mouthSmileLeft`
- `mouthSmileRight`, `mouthStretchLeft`, `mouthStretchRight`, `mouthUpperUpLeft`
- `mouthUpperUpRight`, `noseSneerLeft`, `noseSneerRight`, `tongueOut`

### Weitere fünf Vokale

- `viseme_aa`, `viseme_E`, `viseme_I`, `viseme_O`, `viseme_U`

Die Namen auch an Brauen, Wimpern, Lidrändern und Zunge berücksichtigen, wo gleichnamige Ziele vorhanden sind. Für eigene Bewegungen das Zusammenspiel von Kiefer, Augen und Formen anhand der mitgelieferten Clips prüfen. Die fünf Vokale sind Näherungen für Sprache.
