"""The library's one tool. Python 3 only; `add` also needs Blender, ffmpeg and a checkout of shab-modeling.

python3 tools/library.py add <id> <build folder of ./make.sh>   [--toolkit ../shab-modeling]
python3 tools/library.py index      rewrites index.json and the gallery in README.md
python3 tools/library.py check      every rule of RULES.md
"""
import hashlib
import json
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODELS = ROOT/'models'
BASE = 'https://raw.githubusercontent.com/LordVersA/shab-models/main/'
FILES = ('model.glb', 'model.json', 'recipe.py', 'hero.jpg', 'looks.jpg', 'form.jpg', 'motion.mp4')
OPTIONAL = ('brief.md',)
CATEGORIES = ('architecture', 'character', 'container', 'furniture', 'room', 'street')
WRITTEN = ('title', 'description', 'category', 'tags', 'status')     # by a person; `add` fills in the rest
LIMIT = 10_000_000     # bytes, each file
MARK = '<!-- gallery -->'


def glb(path):
    """The JSON part of a GLB."""
    b = path.read_bytes()
    if len(b) < 20 or b[:4] != b'glTF' or struct.unpack('<I', b[8:12])[0] != len(b) or b[16:20] != b'JSON':
        raise ValueError('not a whole .glb')
    return json.loads(b[20:20+struct.unpack('<I', b[12:16])[0]])


def facts(path):
    """What the file itself says about the model."""
    doc = glb(path)
    nodes, acc = doc['nodes'], doc['accessors']
    tris = [sum(acc[p['indices']]['count']//3 for p in m['primitives']) for m in doc['meshes']]
    skin = {}     # bone -> the meshes it moves: bones have no meaning outside the file
    for n in nodes:
        for j in doc['skins'][n['skin']]['joints'] if 'skin' in n else ():
            skin.setdefault(j, []).append(n['name'])
    clips = doc.get('animations', [])
    moving = {name for a in clips for c in a['channels'] for name in skin.get(c['target']['node'], [nodes[c['target']['node']]['name']])}
    return {
        'triangles': sum(tris[n['mesh']] for n in nodes if 'mesh' in n),
        'seconds': round(max((acc[s['input']]['max'][0] for a in clips for s in a['samplers']), default=0), 2),
        'moving': sorted(moving),
        'grips': sorted(n['name'] for n in nodes if 'mesh' not in n and 'grip' in n['name'].lower()),
        'materials': sorted(m['name'] for m in doc['materials']),
        'bytes': path.stat().st_size,
        'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
    }


def jpeg_size(path):
    b, i = path.read_bytes(), 2
    if b[:2] != b'\xff\xd8':
        raise ValueError('not a JPEG')
    while i < len(b):
        kind, long = b[i+1], struct.unpack('>H', b[i+2:i+4])[0]
        if 0xc0 <= kind <= 0xcf and kind not in (0xc4, 0xc8, 0xcc):
            return struct.unpack('>HH', b[i+5:i+9])[::-1]
        i += 2+long
    raise ValueError('no size in the JPEG')


def rows():
    return [json.loads((d/'model.json').read_text()) for d in sorted(MODELS.iterdir()) if d.is_dir()]


def index_text():
    models = [{**m, 'files': {f.name: f'models/{m["id"]}/{f.name}' for f in sorted((MODELS/m['id']).iterdir()) if f.name != '.DS_Store'}} for m in rows()]
    return json.dumps({'version': 1, 'base': BASE, 'models': models}, indent=1, ensure_ascii=False)+'\n'


def readme_text():
    cells = [f'<a href="models/{m["id"]}"><img src="models/{m["id"]}/hero.jpg" width="260" alt="{m["title"]}"></a><br>**[{m["title"]}](models/{m["id"]})**<br>'
             f'`{m["id"]}` · {m["triangles"]:,} triangles · {"moves, %g s" % m["seconds"] if m["seconds"] else "still"}' for m in rows()]
    lines = ['| | | |', '|:-:|:-:|:-:|'] + ['| '+' | '.join((cells[i:i+3]+['', ''])[:3])+' |' for i in range(0, len(cells), 3)]
    before, _, after = (ROOT/'README.md').read_text().split(MARK)
    return before+MARK+'\n\n'+'\n'.join(lines)+'\n\n'+MARK+after


def index():
    (ROOT/'index.json').write_text(index_text())
    (ROOT/'README.md').write_text(readme_text())


def add(name, build, toolkit):
    build, toolkit, home = Path(build).resolve(), Path(toolkit).resolve(), MODELS/name
    recipe = build.parent.name
    home.mkdir(parents=True, exist_ok=True)
    motion = build/'review/motion.mp4'
    for src, file in ((build/'asset.glb', 'model.glb'), (toolkit/f'examples/{recipe}.py', 'recipe.py'), (build/'review/looks.jpg', 'looks.jpg'),
                      (build/'review/form.jpg', 'form.jpg'), (toolkit/f'briefs/{recipe}.md', 'brief.md'), (motion, 'motion.mp4')):
        if src.exists():
            shutil.copyfile(src, home/file)
        elif file not in ('brief.md', 'motion.mp4'):
            sys.exit(f'missing: {src}')
    subprocess.run(['blender', '-b', '--factory-startup', '--python-exit-code', '1', '-P', toolkit/'hero.py', '--', home/'model.glb', home],
                   check=True, stdout=subprocess.DEVNULL)
    card = home/'model.json'
    old = json.loads(card.read_text()) if card.exists() else {}
    width, depth, height = (round(v, 3) for v in json.loads((build/'report.json').read_text())['dimensions_m'])
    surfaces = next(iter(json.loads((toolkit/'shab_modeling/styles.json').read_text()).values()))
    f = facts(home/'model.glb')
    out = {'id': name, **{k: old.get(k, [] if k == 'tags' else '') for k in WRITTEN}, 'size_m': {'width': width, 'depth': depth, 'height': height}, **f,
           'repaintable': [m for m in f['materials'] if m in surfaces], 'recipe': f'examples/{recipe}.py', 'license': 'MIT', 'author': 'LordVersA'}
    card.write_text(json.dumps(out, indent=2, ensure_ascii=False)+'\n')
    print(f'{name}: now write {", ".join(k for k in WRITTEN if not out[k]) or "nothing"} in {card}')


def faults():
    for home in sorted(MODELS.iterdir()):
        if home.name == '.DS_Store':
            continue
        say = lambda text: f'{home.name}: {text}'
        if not home.is_dir() or not re.fullmatch(r'[a-z][a-z0-9_]*', home.name):
            yield say('a model is a folder named with a-z, 0-9 and _')
            continue
        have = {f.name for f in home.iterdir()}-{'.DS_Store'}
        missing = set(FILES)-have
        if have-set(FILES)-set(OPTIONAL):
            yield say(f'files that do not belong: {sorted(have-set(FILES)-set(OPTIONAL))}')
        if missing:
            yield say(f'missing {sorted(missing)}')
            continue
        for f in have:
            if not 0 < (home/f).stat().st_size <= LIMIT:
                yield say(f'{f} is empty or over {LIMIT//10**6} MB')
        try:
            m, f, doc = json.loads((home/'model.json').read_text()), facts(home/'model.glb'), glb(home/'model.glb')
            sizes = {p: jpeg_size(home/p) for p in ('hero.jpg', 'looks.jpg', 'form.jpg')}
        except (ValueError, KeyError) as e:
            yield say(f'cannot be read: {e!r}')
            continue
        if m.get('id') != home.name:
            yield say('id is not the folder name')
        for k, v in f.items():
            if m.get(k) != v:
                yield say(f'model.json says {k} = {m.get(k)}, the file says {v}')
        if any(x.get('uri') for x in [*doc.get('buffers', []), *doc.get('images', [])]):
            yield say('model.glb needs other files')
        if any(re.search(r'[\s\[\].:/]', n['name']) for n in doc['nodes']):
            yield say('node names with spaces or any of [].:/')
        if not m.get('title') or not 40 <= len(m.get('description', '')) <= 400:
            yield say('needs a title and a description of 40 to 400 characters')
        if m.get('category') not in CATEGORIES:
            yield say(f'category is one of {", ".join(CATEGORIES)}')
        if len(m.get('tags', [])) < 5 or any(t != t.lower().strip() or not t.isascii() for t in m['tags']):
            yield say('needs five tags or more, lower case, in English')
        if m.get('status') not in ('approved', 'demo'):
            yield say('status is approved or demo')
        if not all(m.get('size_m', {}).get(k, 0) > 0 for k in ('width', 'depth', 'height')) or not m.get('license') or not m.get('author'):
            yield say('needs size_m, license and author')
        if sizes['hero.jpg'] != (2048, 2048):
            yield say(f'hero.jpg is {sizes["hero.jpg"]}, not 2048 x 2048')
        if (home/'motion.mp4').read_bytes()[4:8] != b'ftyp':
            yield say('motion.mp4 is not an MP4')
        if 'def build(' not in (home/'recipe.py').read_text():
            yield say('recipe.py has no build()')


def check():
    bad = list(faults())
    if not bad and ((ROOT/'index.json').read_text() != index_text() or (ROOT/'README.md').read_text() != readme_text()):
        bad = ['index.json or the gallery is old: python3 tools/library.py index']
    if bad:
        sys.exit('\n'.join(bad))
    print(f'{len(rows())} models, all rules hold')


if __name__ == '__main__':
    command, *rest = sys.argv[1:] or ['']
    toolkit = ROOT.parent/'shab-modeling'
    if '--toolkit' in rest:
        at = rest.index('--toolkit')
        toolkit = rest[at+1]
        del rest[at:at+2]
    if command == 'add' and len(rest) == 2:
        add(*rest, toolkit)
    elif command in ('index', 'check') and not rest:
        {'index': index, 'check': check}[command]()
    else:
        sys.exit(__doc__)
