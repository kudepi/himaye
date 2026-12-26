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
- `tools/test` a bot that plays the whole story: `npm run play 0 11`
- `docs/DESIGN.md` the world, the people, the rules

Pushing to `main` publishes the site.
