#!/bin/bash
# merge every model into two compact files
set -e; cd "$(dirname "$0")/.."; G=node_modules/.bin/gltf-transform; mkdir -p assets/models
CH="latch tuppence olm ledger brack snuffer drip skel proctor dunmore snib grosgrain moire moth gloom bittern bellwether matron redcap lampfish cat abbot howl hart weathercock sunface"
pk(){ local out=$1; shift; $G merge "$@" /tmp/m.glb --merge-scenes >/dev/null; $G prune /tmp/m.glb /tmp/m1.glb --keep-attributes true --keep-leaves true >/dev/null; $G meshopt /tmp/m1.glb $out --level medium >/dev/null; ls -la $out; }
if [ "$1" != props ]; then pk assets/models/chars.glb $(for c in $CH; do echo build/glb/$c.glb; done); fi
if [ "$1" != chars ]; then P=$(ls build/glb/*.glb | grep -v -E "/($(echo $CH|tr ' ' '|'))\.glb"); pk assets/models/props.glb $P; fi
