#!/bin/bash
# One-time: download free (CC0) Poly Haven materials/models/lighting, convert every model, rig the characters, compile.
cd "$(dirname "$0")"; pip install -q trimesh pillow scipy fast-simplification 2>/dev/null
[ -d lib/hdri ] || python3 ph.py; mkdir -p lib/bm
python3 convert.py lib/bm $(for d in lib/models/*/; do n=$(basename $d); echo $n=$d/m.gltf; done) cart=assets/models/cart.glb:1.15 office_chair=assets/models/office_chair.glb:1.05 scrubber=assets/models/scrubber.glb:1.05 bucket=assets/models/bucket.glb:.5 toilet=assets/models/toilet.glb:.75 urinal=assets/models/urinal.glb:.8 van=assets/models/van.glb:2.2 buffer=assets/models/buffer.glb:1.15 treadmill=assets/models/treadmill.glb:1.45 exam_table=assets/models/exam_table.glb:1.1
python3 rig.py && ./build.sh
