#!/bin/bash
# merge every model into a few compact files: what is needed everywhere (chars, props) and one more for each side road (tools/packs.txt)
set -e; cd "$(dirname "$0")/.."; G=node_modules/.bin/gltf-transform; mkdir -p assets/models
CH="latch tuppence olm ledger brack snuffer drip skel proctor dunmore snib grosgrain moire moth gloom bittern bellwether matron redcap lampfish cat abbot howl hart weathercock sunface"
pk(){ local out=$1; shift; $G merge "$@" /tmp/m.glb --merge-scenes >/dev/null; $G prune /tmp/m.glb /tmp/m1.glb --keep-attributes true --keep-leaves true >/dev/null; $G meshopt /tmp/m1.glb $out --level medium >/dev/null; ls -la $out; }
APART=""; while read -r name pats; do [ -z "$name" ] && continue; F=""; for q in $pats; do F="$F $(ls build/glb/$q.glb 2>/dev/null || true)"; done; APART="$APART $F"; if [ -n "$(echo $F)" ] && { [ -z "$1" ] || [ "$1" = "$name" ]; }; then pk assets/models/$name.glb $F; fi; done < tools/packs.txt
if [ -z "$1" ] || [ "$1" = chars ]; then pk assets/models/chars.glb $(for c in $CH; do echo build/glb/$c.glb; done); fi
if [ -z "$1" ] || [ "$1" = props ]; then P=$(ls build/glb/*.glb | grep -v -E "/($(echo $CH|tr ' ' '|'))\.glb" | grep -v -x -F -f <(echo $APART | tr ' ' '\n')); pk assets/models/props.glb $P; fi
