"""Losslessly externalize GLB images; keep the geometry below upload limits.
Usage: python3 tools/split-character-gltf.py path/to/Name_Mobil.glb output/directory
"""
import json, struct, sys
from pathlib import Path

def split(source, destination):
    source, destination = Path(source), Path(destination)
    raw = source.read_bytes()
    size = struct.unpack_from('<I', raw, 12)[0]
    doc = json.loads(raw[20:20+size])
    binary = raw[28+size:]
    destination.mkdir(parents=True, exist_ok=True)
    image_views = set()
    for i, image in enumerate(doc.get('images', [])):
        view_index = image.pop('bufferView')
        view = doc['bufferViews'][view_index]
        start = view.get('byteOffset', 0)
        content = binary[start:start+view['byteLength']]
        extension = {'image/png':'png','image/jpeg':'jpg'}[image['mimeType']]
        image['uri'] = f'texture-{i}.{extension}'
        (destination/image['uri']).write_bytes(content)
        image_views.add(view_index)
    # Retain view indices so every accessor and sparse reference remains unchanged.
    # Images no longer refer to views; replace those entries with harmless aliases.
    data = bytearray()
    for i, view in enumerate(doc['bufferViews']):
        if i in image_views:
            view.clear(); view.update(buffer=0, byteOffset=0, byteLength=4)
            continue
        start = view.get('byteOffset', 0)
        data.extend(b'\0' * (-len(data) % 4))
        content = binary[start:start+view['byteLength']]
        view['byteOffset'] = len(data)
        data.extend(content)
        assert bytes(data[view['byteOffset']:view['byteOffset']+view['byteLength']]) == content
    doc['buffers'] = [{'uri':'geometry.bin', 'byteLength':len(data)}]
    (destination/'geometry.bin').write_bytes(data)
    (destination/'model.gltf').write_text(json.dumps(doc,separators=(',',':')))
    print(source.name, 'geometry bytes', len(data), 'images', len(doc.get('images', [])))

if __name__ == '__main__': split(*sys.argv[1:])
