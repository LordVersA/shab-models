# Shab Models

Ready 3D models with their motion, as GLB. Each is built by a Python recipe with [shab-modeling](https://github.com/LordVersA/shab-modeling), and every folder has the same files, so people and programs can find and use them the same way.

**[Search them and turn them round in 3D](https://lordversa.github.io/shab-models/)**

<!-- gallery -->

| | | |
|:-:|:-:|:-:|
| <a href="models/canisters"><img src="models/canisters/hero.jpg" width="260" alt="Three kitchen canisters"></a><br>**[Three kitchen canisters](models/canisters)**<br>`canisters` · 2,280 triangles · still | <a href="models/corner_shop"><img src="models/corner_shop/hero.jpg" width="260" alt="Small corner shop"></a><br>**[Small corner shop](models/corner_shop)**<br>`corner_shop` · 8,872 triangles · moves, 2 s | <a href="models/curtain_cupboard"><img src="models/curtain_cupboard/hero.jpg" width="260" alt="Cupboard with a curtain"></a><br>**[Cupboard with a curtain](models/curtain_cupboard)**<br>`curtain_cupboard` · 8,284 triangles · moves, 5 s |
| <a href="models/empty_room"><img src="models/empty_room/hero.jpg" width="260" alt="Empty room with a window"></a><br>**[Empty room with a window](models/empty_room)**<br>`empty_room` · 11,552 triangles · moves, 5 s | <a href="models/old_door"><img src="models/old_door/hero.jpg" width="260" alt="Old courtyard street door"></a><br>**[Old courtyard street door](models/old_door)**<br>`old_door` · 6,256 triangles · moves, 3.33 s | <a href="models/puppet"><img src="models/puppet/hero.jpg" width="260" alt="Block-headed puppet"></a><br>**[Block-headed puppet](models/puppet)**<br>`puppet` · 924 triangles · moves, 2 s |
| <a href="models/tea_caddy"><img src="models/tea_caddy/hero.jpg" width="260" alt="Glazed tea caddy"></a><br>**[Glazed tea caddy](models/tea_caddy)**<br>`tea_caddy` · 1,340 triangles · still | <a href="models/travel_chest"><img src="models/travel_chest/hero.jpg" width="260" alt="Travel chest"></a><br>**[Travel chest](models/travel_chest)**<br>`travel_chest` · 3,140 triangles · moves, 2 s |  |

<!-- gallery -->

## Use one

Every folder under `models/` holds `model.glb`, a standard picture (`hero.jpg`), contact sheets (`looks.jpg`, `form.jpg`), its motion (`motion.mp4`), a card (`model.json`) and its recipe. [RULES.md](RULES.md) says exactly what each must be.

```sh
curl -LO https://raw.githubusercontent.com/LordVersA/shab-models/main/models/old_door/model.glb
```

The models are in metres, stand on the floor at 0 and open in three.js, Blender, Godot or Unity (with a glTF importer). Empties called `Grip…` mark where a hand goes.

## Search from a program

[`index.json`](https://raw.githubusercontent.com/LordVersA/shab-models/main/index.json) has every card in one file: title, description, tags, size, triangles, what moves, and the path of each file. Put `base` before a path to download it, and compare `sha256` with the GLB.

## The web page

`index.html` and `web/` read `index.json`, so a new model shows up by itself. After changing classes or `web/site.src.css`, run `npm install` once and `npm run css`. `python3 tools/light.py` makes the day and night light.

## License

[MIT](LICENSE), models and recipes. The web page shows them with [model-viewer](https://modelviewer.dev), [Apache 2.0](viewer/LICENSE), and is set in [Gabarito](https://github.com/naipefoundry/gabarito), [OFL 1.1](web/fonts/gabarito-LICENSE).
