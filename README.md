# Shab Models

[![Web page: search in 3D](https://img.shields.io/badge/web_page-search_in_3D-d9a94e)](https://lordversa.github.io/shab-models/)
[![Number of models](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FLordVersA%2Fshab-models%2Fmain%2Findex.json&query=%24.models.length&label=models&color=256461)](index.json)
[![Rules](https://github.com/LordVersA/shab-models/actions/workflows/check.yml/badge.svg)](https://github.com/LordVersA/shab-models/actions/workflows/check.yml)
[![Format: glTF binary](https://img.shields.io/badge/format-GLB-256461)](RULES.md)
[![Built with Shab Modeling](https://img.shields.io/badge/built_with-Shab_Modeling-174543)](https://github.com/LordVersA/shab-modeling)
[![License: MIT](https://img.shields.io/github/license/LordVersA/shab-models?color=174543)](LICENSE)

Free 3D models with their motion, ready to download as GLB for three.js, Blender, Godot and Unity. Each one is built from code with [Shab Modeling](https://github.com/LordVersA/shab-modeling), an open Blender Python toolkit that shapes, animates and checks every model.

[![3D props that open, swing and sway: the Shab Models web page](web/share.jpg)](https://lordversa.github.io/shab-models/)

**[Search the models and turn them round in 3D](https://lordversa.github.io/shab-models/)**

## Models

<!-- gallery -->

| | | |
|:-:|:-:|:-:|
| <a href="https://lordversa.github.io/shab-models/#canisters"><img src="models/canisters/hero.jpg" width="260" alt="Three kitchen canisters, free 3D model"></a><br>**[Three kitchen canisters](models/canisters)**<br>`canisters`, 2,280 triangles, still | <a href="https://lordversa.github.io/shab-models/#corner_shop"><img src="models/corner_shop/hero.jpg" width="260" alt="Small corner shop, free 3D model"></a><br>**[Small corner shop](models/corner_shop)**<br>`corner_shop`, 8,872 triangles, moves 2 s | <a href="https://lordversa.github.io/shab-models/#curtain_cupboard"><img src="models/curtain_cupboard/hero.jpg" width="260" alt="Cupboard with a curtain, free 3D model"></a><br>**[Cupboard with a curtain](models/curtain_cupboard)**<br>`curtain_cupboard`, 8,284 triangles, moves 5 s |
| <a href="https://lordversa.github.io/shab-models/#empty_room"><img src="models/empty_room/hero.jpg" width="260" alt="Empty room with a window, free 3D model"></a><br>**[Empty room with a window](models/empty_room)**<br>`empty_room`, 11,552 triangles, moves 5 s | <a href="https://lordversa.github.io/shab-models/#old_door"><img src="models/old_door/hero.jpg" width="260" alt="Old courtyard street door, free 3D model"></a><br>**[Old courtyard street door](models/old_door)**<br>`old_door`, 6,256 triangles, moves 3.3 s | <a href="https://lordversa.github.io/shab-models/#puppet"><img src="models/puppet/hero.jpg" width="260" alt="Block-headed puppet, free 3D model"></a><br>**[Block-headed puppet](models/puppet)**<br>`puppet`, 924 triangles, moves 2 s |
| <a href="https://lordversa.github.io/shab-models/#tea_caddy"><img src="models/tea_caddy/hero.jpg" width="260" alt="Glazed tea caddy, free 3D model"></a><br>**[Glazed tea caddy](models/tea_caddy)**<br>`tea_caddy`, 1,340 triangles, still | <a href="https://lordversa.github.io/shab-models/#travel_chest"><img src="models/travel_chest/hero.jpg" width="260" alt="Travel chest, free 3D model"></a><br>**[Travel chest](models/travel_chest)**<br>`travel_chest`, 3,140 triangles, moves 2 s |  |

<!-- gallery -->

## Use one

Every folder under `models/` holds `model.glb`, a standard picture (`hero.jpg`), contact sheets (`looks.jpg`, `form.jpg`), its motion (`motion.mp4`), a card (`model.json`) and its recipe. [RULES.md](RULES.md) says exactly what each must be.

```sh
curl -LO https://raw.githubusercontent.com/LordVersA/shab-models/main/models/old_door/model.glb
```

The models are in metres, stand on the floor at 0 and open in three.js, Blender, Godot or Unity (with a glTF importer). Empties called `Grip…` mark where a hand goes.

## For programs and AI agents

[`llms.txt`](https://lordversa.github.io/shab-models/llms.txt) explains the library to an AI agent in one page. No key or sign-in is needed.

[`index.json`](https://raw.githubusercontent.com/LordVersA/shab-models/main/index.json) has every card in one file: title, description, tags, size, triangles, what moves, and the path of each file. Put `base` before a path to download it, and compare `sha256` with the GLB.

## The web page

`index.html` and `web/` read `index.json`, so a new model shows up by itself. `python3 tools/library.py index` also writes a page per model, `llms.txt` and `sitemap.xml` from the cards. After changing classes or `web/site.src.css`, run `npm install` once and `npm run css`. `python3 tools/light.py` makes the day and night light.

## License

[MIT](LICENSE), models and recipes. The web page shows them with [model-viewer](https://modelviewer.dev), [Apache 2.0](viewer/LICENSE), and is set in [Gabarito](https://github.com/naipefoundry/gabarito), [OFL 1.1](web/fonts/gabarito-LICENSE).
