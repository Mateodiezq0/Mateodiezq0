#!/bin/sh
# Render every set at full quality, four at a time. BLENDER points to the executable (5.x).
cd "$(dirname "$0")/../.." || exit 1
mkdir -p render/raw
draw() { "${BLENDER:-blender}" -b --factory-startup -P src/model/sets.py -- 96 1 "$@"; }
draw banner awards & draw course vision crowd & draw nodux talk & draw lockit pandu &
wait
python src/model/pack.py
