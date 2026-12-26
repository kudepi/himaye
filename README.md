# HIMAYE

![HIMAYE](assets/ui/card.jpg)

**Play it here: https://kudepi.github.io/himaye/**

It has been night for eleven years. You are Latch, an old lamplighter with bad knees. Somebody small has climbed out of the
Foundling House and into an oil barrel, and there is an old law about that: whoever stands in your light, you answer for.

The law is called *himaye*.

A third-person adventure that runs in the browser, on a computer or a phone. Seven chapters, four bosses, two endings, a
sofa for everyone you take in on the way, and an endless mode for afterwards.

It saves by itself, at every lamp you light. Once it has been opened it also plays without a connection (the music needs one).
There is a ledger of nineteen small deeds, twenty-one keepsakes, eight hats for her to wear, and a camera in the pause menu.

## Pictures

Straight out of the game, nothing touched up.

| | |
|:---:|:---:|
| ![Latch walking a cobbled village lane past a lit lamp](docs/img/village.jpg)<br>*The Lamp Round* | ![Latch and Tuppence at the end of a jetty over black water with blue lanterns](docs/img/marsh.jpg)<br>*The Soak* |
| ![A stone nave full of violet flames that does not seem to end](docs/img/nave.jpg)<br>*Saint Nobody's* | ![The two of them on a raft drifting over a drowned village, a huge moon and a giant stone hand behind](docs/img/raft.jpg)<br>*Morrow* |
| ![Two skeletons and a goblin on a red velvet sofa](docs/img/sofa.jpg)<br>*The Late House* | ![Latch and Tuppence sitting by the fire](docs/img/fireside.jpg)<br>*By the fire* |
| ![Children in nightshirts wearing a colander, a paper crown, a bucket, a teapot and a flowerpot](docs/img/children.jpg)<br>*Has everybody got something on their head?* | ![Latch leading a line of small lights out through a stone arch](docs/img/hall.jpg)<br>*Under the Hand* |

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
- `tools/test` a bot that plays the whole story: `npm run play 0 11` (and takes pictures of it: `stills.mjs`)
- `docs/DESIGN.md` the world, the people, the rules

Pushing to `main` publishes the site.
