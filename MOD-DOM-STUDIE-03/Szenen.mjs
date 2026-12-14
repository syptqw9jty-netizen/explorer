// Paderborn 1933 — separates Lademodul für den privaten Modellstand.
// Aufruf mit THREE und einem GLTFLoader der verwendeten Three.js-Version.
// const szene = await ladeDom(THREE, new GLTFLoader(), "innen", false)
// scene.add(szene) 
export async function ladeDom(THREE, loader, bereich = "innen", abend = false, lokal = false) {
  const basis = new URL("./", import.meta.url)
  const r = await fetch(new URL("karte.json", basis))
  if (!r.ok) throw new Error("Fehlende karte.json")
  const karte = await r.json()
  const eintrag = karte.szenen[bereich]
  if (!eintrag) throw new Error("Bitte innen, aussen oder glocken wählen.")
  const gruppe = new THREE.Group()
  gruppe.name = "D03_" + bereich
  const anker = karte.anker[eintrag.anker]
  gruppe.position.fromArray(lokal ? [0,0,0] : anker.position_xyz)
  gruppe.rotation.y = lokal ? 0 : anker.rotation_y_rad
  const lage = new THREE.Group()
  gruppe.add(lage)
  lage.rotation.y = -anker.rotation_y_rad
  const texturen = new Map()
  // Kleinere Gruppe gleichzeitig anfordern, um den Upload in den VRAM zu entzerren.
  for (let i=0;i<eintrag.module.length;i+=3) {
    await Promise.all(eintrag.module.slice(i,i+3).map(async pfad=>{
      const o = (await loader.loadAsync(new URL(pfad, basis).href)).scene
      if (pfad.startsWith("Bestand/")) {
        o.position.fromArray(anker.position_xyz).multiplyScalar(-1)
        lage.add(o)
      } else gruppe.add(o)
      o.traverse(t=>{
        if (!t.isMesh) return
        const m=t.material, e=m.userData[abend ? "abend_emissive_linear" : "tag_emissive_linear"]
        if (e && m.emissive) m.emissive.fromArray(e)
        if (!m.name.startsWith("PB03_") || pfad.startsWith("Bestand/")) return
        for (const art of ["map","normalMap"]) {
          const bild=m[art]
          if (!bild?.name) continue
          const id=art+"_"+bild.name.split("_").pop()
          if (!texturen.has(id)) texturen.set(id,bild)
          else if (texturen.get(id)!==bild) {bild.dispose(); m[art]=texturen.get(id)}
        }
      })
    }))
  }
  return gruppe
}
