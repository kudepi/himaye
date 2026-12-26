// Every file in assets/ carries a short fingerprint in its address (filled in by tools/build.mjs), so a phone never mixes an old model with new code.
const H=typeof __FILES__==='undefined'?{}:__FILES__;
export const at=p=>H[p]?`${p}?h=${H[p]}`:p;
/** everything the game needs without a connection: all of it except the music */
export const offline=()=>Object.keys(H).filter(p=>!p.startsWith('assets/music/')).map(at);
