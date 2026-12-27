# HIMAYE

![HIMAYE](assets/ui/card.jpg)

**Play it here: https://kudepi.github.io/himaye/**

It has been night for eleven years. You are Latch, an old lamplighter with bad knees. Somebody small has climbed out of the
Foundling House and into an oil barrel, and there is an old law about that: whoever stands in your light, you answer for.

The law is called *himaye*.

A third-person adventure that runs in the browser, on a computer or a phone. Seventeen chapters, a dozen bosses (not all of
them want a fight), a sofa for everyone you take in on the way, and an endless mode for afterwards. It is a quiet game: trouble
keeps to its own places, there are benches, and most evenings nothing is chasing you.

It saves by itself, at every lamp you light. Once it has been opened it also plays without a connection (the music needs one).
There is a ledger of thirty small deeds, fifty keepsakes, eight hats for her to wear, and a camera in the pause menu.

## Pictures

Straight out of the game, nothing touched up.

| | |
|:---:|:---:|
| ![Latch walking a cobbled village lane past a lit lamp](docs/img/village.jpg)<br>*The Lamp Round* | ![Latch and Tuppence at the end of a jetty over black water with blue lanterns](docs/img/marsh.jpg)<br>*The Soak* |
| ![A stone nave full of violet flames that does not seem to end](docs/img/nave.jpg)<br>*Saint Nobody's* | ![The two of them on a raft drifting over a drowned village, a huge moon and a giant stone hand behind](docs/img/raft.jpg)<br>*Morrow* |
| ![Two skeletons and a goblin on a red velvet sofa](docs/img/sofa.jpg)<br>*The Late House* | ![Latch and Tuppence sitting by the fire](docs/img/fireside.jpg)<br>*By the fire* |
| ![The fair at night: lit stalls, paper lamps and a carousel under crooked houses](docs/img/fair.jpg)<br>*The Last Night of the Fair* | ![Latch and Tuppence on kitchen floorboards as big as a field, face to face with a giant cat](docs/img/kitchen.jpg)<br>*The Rest of the House* |
| ![A pixel street with crooked houses and a small man in a nightcap](docs/img/glass.jpg)<br>*Inside the Glass* | ![A very tall black castle with red windows against the stars](docs/img/castle.jpg)<br>*A Very Tall Door* |
| ![A river between tall houses, covered in floating lamps](docs/img/river.jpg)<br>*A Hundred and Thirteen* | ![Floating rocks over a sea of cloud, one of them with a black castle on it](docs/img/weather.jpg)<br>*The Weather* |
| ![Everybody standing in the palm of a giant stone hand](docs/img/hand.jpg)<br>*The Last Lamp* | ![A great sleeping flower with a face, inside a stone ring](docs/img/marigold.jpg)<br>*Marigold* |
| ![Children in nightshirts wearing a colander, a paper crown, a bucket, a teapot and a flowerpot](docs/img/children.jpg)<br>*Has everybody got something on their head?* | ![Latch leading a line of small lights out through a stone arch](docs/img/hall.jpg)<br>*Under the Hand* |

## The road

1. **The Lamp Round** · 2. **The Soak** · 3. **Saint Nobody's** · 4. **Morrow** · 5. **Low Tide** · 6. **What She Carried** · 7. **Under the Hand**

and then the sun comes up, and goes out again, because eleven years is a long time to keep a lid on something. It turns out
the sun is only a big lamp, and he does lamps. So: a crown, some oil, a wick, a glass, a chain, something to wake up to, a name,
a ladder, and a draught.

8. **The Last Night of the Fair** · games, ribbons, and a race round the stalls
9. **The One That Got Away** · a boat, two dead brothers, and a fish with a lamp on it
10. **The Rest of the House** · an ordinary kitchen, enormous. Mind the cat
11. **The Undercroft** · keep time with your feet
12. **Inside the Glass** · everything has gone square, and there is a man in there who always falls in the hole
13. **A Very Tall Door** · a castle that opens to moonlight, if you can turn it round enough corners
14. **What the Well Kept** · nobody to fight. Walk softly
15. **A Hundred and Thirteen** · down the river of lamps, to whoever has been standing at the end of it
16. **The Weather** · up
17. **The Last Lamp**

## Controls

| | Computer | Phone |
|---|---|---|
| Walk / run | WASD, Shift | Left thumb, push further to run |
| Look | Mouse | Right thumb |
| Hit | Left click | Pole |
| Ward (hold) | Right click | Dome |
| Roll | Space | Arrow |
| Flame / change flame | F / Q | Flame / small button |
| Tell Tuppence to stay or come | C | Hand |
| Everything else | E | Tap the prompt |

Gamepads work too.

## Working on it

```
npm install
npm run dev        # builds and serves on http://localhost:8080
```

- `src/levels` one file per chapter. **A new chapter is one new file here and one entry in `index.js`.**
- `src/game` player, Tuppence, enemies, bosses, camera, scripting
- `src/render` the shader, sky, water, light, particles
- `tools/blender` every model, as Blender scripts (`npm run models`, needs `pip install bpy`)
- `tools/textures.py`, `tools/audio` every texture, and how the recorded music and sounds were cut for the game (credits in `LICENSE-ASSETS.md`)
- `tools/test` a bot that plays the whole story: `npm run play 0 31` (and takes pictures of it: `stills.mjs`)
- `docs/DESIGN.md` the world, the people, the rules

Pushing to `main` publishes the site.
