from pathlib import Path
import json,base64
R=Path('MOD-RATHAUS-1933-01');W=Path('work')
three=Path('/workspace/scratch/1bdb17fd07d7/haus/test/node_modules/three/build/three.min.js').read_text();loader=Path('/workspace/scratch/1bdb17fd07d7/haus/test/node_modules/three/examples/js/loaders/GLTFLoader.js').read_text()
assert json.loads(Path('/workspace/scratch/1bdb17fd07d7/haus/test/node_modules/three/package.json').read_text())['version']=='0.128.0'
js=Path('work/viewer.js').read_text();body=Path('work/viewer_body.html').read_text()
models=['rathaus_aussen_korpus.glb','rathaus_aussen_details.glb','rathaus_innen_eg.glb','rathaus_innen_og.glb','rathaus_keller_dach.glb']
header='<!doctype html><html lang="de"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Paderborn · Rathaus 1933</title>'
css=Path('work/viewer.css').read_text()
for selfcontained,name in [(False,'pruefung.html'),(True,'Rathaus_1933_Besichtigung.html')]:
 data={f:base64.b64encode((R/f).read_bytes()).decode() for f in models}if selfcontained else None
 html=header+'<style>'+css+'</style>'+body+'<script>'+three+'</script><script>'+loader+'</script><script>const MODEL_DATA='+json.dumps(data,separators=(',',':'))+';'+js+'</script></html>'
 (R/name).write_text(html)
print('viewer', (R/'Rathaus_1933_Besichtigung.html').stat().st_size)
