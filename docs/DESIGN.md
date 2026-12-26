# HIMAYE — design bible

*himaye* (n.) — the old word. Shelter given. "You are under my hand now, and what comes for you comes through me."

## Pillars
1. **Protection you can feel.** Every system (light, ward, call, carry) is about somebody smaller than you.
2. **Late-90s CGI dark fantasy.** Ultramarine nights, violet fire, orange lamps, emerald accents, crushed blacks,
   embossed high-contrast textures, phong glints, absurd scale. The look comes from models, textures and light, not from a CRT filter.
3. **Plain voice.** Dry, concrete, short sentences. No prophecy-speak. Jokes are allowed. Grief is said sideways.

## World
- A giant knelt and put her Hand over a village the night the sky fell. She died like that. The village lived.
  They made a law out of it: whoever stands in your light, you answer for. That is himaye.
- The Hand is on every horizon, closer each chapter. Under its palm: the Foundling House, and the sun, which
  **Mother Cope** had put under a snuffer eleven years ago so that no child would ever walk out into a morning again.
- The Hand is closing. A grip is only a shelter that will not stop.
- **Snuffers**: lamplighters who took the House's wage. They wear the bell over their heads so they don't have to see.
- **Drips**: night-candle ends from the nursery that got up and went looking for somebody to be lit for.

## People
- **Latch** — player. Old lamplighter: crooked tall hat, oilskin coat, hooked pole, brass lantern. "I left one undone once."
- **Tuppence** — the ward, about seven. Nightshirt, patchwork blanket for a cape, copper saucepan for a helmet. Named for what was paid for her.
- **Mother Cope** — keeper of the Foundling House. She and Latch had a daughter, **Penny**. Penny walked out of an unlatched
  door one bright morning. He took to lighting lamps. She took to closing doors.
- Reveal: Tuppence got out because Cope herself left the door off the latch. "She was crying. She said don't tell her."
- **Widow Brack** (oil shop), **Grosgrain** (toll toad), **the Perch brothers** (dead anglers who argue about which died first),
  **Brother Ledger** (writes down the name of every child who went up, because somebody should).

## Chapters
1. **The Lamp Round** — Undercap, mushroom village. Learn lamps, ward, call. Oath. First snuffers. Toll toad.
2. **The Soak** — moonlit marsh. Blue flame *Rime* (freeze enemies and cold water). Boss: the Bittern.
3. **Saint Nobody's** — endless nave. Violet flame *Vesper* (shows what is hidden). Boss: the Bellwether.
4. **Morrow** — a drowned village and the dry end of it, which was Latch's. The ferry toad **Moire**, a raft over the roofs, Penny's
   footprints under *Vesper* (out to the stone, and halfway back), and then the dark comes up the road and you run. The one thing
   Latch never knew: she had seen the sun come up and turned round. She was coming home to tell them.
5. **Low Tide** — red causeway and the Drownstair. Coal of morning. The Provost. Latch falls.
6. **What She Carried** — you are Tuppence. No pole, a heavy lamp, the dark itself. She answers for him.
7. **Under the Hand** — the House. All flames. The nursery, and then **the rope**: seven children in kitchen helmets, hand in hand,
   each with a night-light on a string. Cope calls them by name and the lights go out one at a time; Tuppence says the name louder.
   At the gate they are allowed to say no, and do. Then Mother Cope. The snuffer over the sun. Hold on / Let go.
Epilogue: Morning. Stinger for DLC: *Low Tide's other boat*.
Extra: **The Long Night**, endless ward mode, unlocked by finishing.

## Systems
- HP pips, oil. Light combo (3), dodge, **ward** (dome, hold; first 0.25 s is a perfect ward), flame skill, call/stay, interact.
- Tuppence: follows breadcrumbs, holds your coat, hides from threats, can be carried off by snuffers (rescue or fail), does small-person tasks.
- Way-lamps: checkpoint, refill, spend tallow on 5 upgrades x3.
- Keepsakes: 3 per chapter, 21 total. All of them changes the epilogue.
- Pegs in the Late House: eight hats for Tuppence, more of them after every chapter (the lampshade is a loan from the quiet one). Portraits use them too.
- The seven: Biscuit (colander), Moll (paper crown), George (bucket), Pip (teapot), Nan (flowerpot), Wick (a Snuffer's hat), and the quiet one (lampshade, blue light).
  They follow the exact steps the player took. `Rope` and `Kid` in `src/levels/set.js`.
- The ledger: nineteen deeds, kept across new games. Pictures: the world stands still, the camera does not.
- Nights setting (gentle, as they are, unkind). Losing the same fight again also softens it a little each time.

## Tech
- three.js + esbuild, static site. Blender (bpy) scripts in `tools/blender` build every model. Textures from `tools/textures.py`.
  Music is by Kevin MacLeod, effects are recordings; `tools/audio` cuts both to size (credits in `LICENSE-ASSETS.md`).
- `src/render/fx.js` `Post`: the brush. The picture's own edges decide where every stroke goes (structure tensor, then line integrals).
- `src/game/cloth.js`: coats, capes and robes are cloth. `src/game/rig.js` `locomote`: feet are planted and the knees are solved.
- `src/adapt.js`: smaller picture when a phone is slow, put back when that buys nothing. Shadows are redrawn every other frame on phones.
- `src/files.js` + `src/sw.js`: fingerprinted files and an offline copy.
- `src/levels/*.js` are self-contained chapter modules: theme + layout + stages. A new chapter = a new file in `src/levels/index.js`.
- `?sim` hooks let a bot play the whole story headless (`tools/test`).

## Look, from the references (own designs only, mood shared)
- Blue-violet ambient everywhere, blacks crushed, one or two small saturated lights doing all the work: amber, violet, emerald, red.
- Everything is a bit wet: bone, metal, mushroom skin and velvet all throw hard glints. Cloth reads as crushed velvet / marble noise.
- Dark-fantasy creatures doing ordinary cosy things. Lava lamps, jewel-coloured bottles, sagging sofa, a glowing glass box everyone stares at.

## The Late House (hub between chapters)
A door that stands on its own wherever it is needed, light under it. Inside, Widow Brack's front room. Everyone you take in ends up on the sofa:
Snib (goblin, giant jumper), Sir Dunmore (knight, will not take the helmet off), the Perch brothers (skeletons), Magister Olm (an actual wizard;
people keep mistaking Latch for one), Brother Ledger. "The Glass" is the box they watch; it plays The Long Night.
Latch's lamp is a glass bulb with a lit blob of tallow swimming in it. Colour = flame.
