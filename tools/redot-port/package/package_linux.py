"""Create deterministic Linux addon and demo archives; never overwrite output."""
import argparse, pathlib, hashlib, json, zipfile, re

P = pathlib.Path
parser = argparse.ArgumentParser()
parser.add_argument('--output', required=True)
parser.add_argument('--source', default='redot/demo')
args = parser.parse_args()
root = P(args.output).resolve()
root.mkdir(parents=True, exist_ok=False)
demo = P(args.source)
addon = demo / 'addons/box3d'
files = {}


def put(name, data):
    if name in files:
        raise ValueError('duplicate ' + name)
    files[name] = data


manifest = (addon / 'box3d.gdextension').read_text(encoding='utf-8')
lines = manifest.splitlines(keepends=True)
section = False
new = []
for line in lines:
    if line.strip() == '[libraries]':
        section = True
        new.append(line)
        continue
    if section and line.startswith('['):
        section = False
    if section and re.match(r'^\s*(windows|macos|android|web)\.', line):
        continue
    new.append(line)
manifest = ''.join(new)
for line in manifest.splitlines():
    m = re.match(r'^linux\.(debug|release)\.x86_64\s*=\s*"res://addons/box3d/bin/([^"/]+)"', line)
    if m:
        library = addon / 'bin' / m.group(2)
        if not library.is_file():
            raise SystemExit('missing Linux library: ' + str(library))
        put('addons/box3d/bin/' + m.group(2), library.read_bytes())
assert len([x for x in files if x.endswith('.so')]) == 2
put('addons/box3d/box3d.gdextension', manifest.encode())
for f in [addon / 'box3d.gdextension.uid', addon / 'LICENSE']:
    put('addons/box3d/' + f.name, f.read_bytes())
for f in sorted((addon / 'icons').glob('*.svg')):
    put('addons/box3d/icons/' + f.name, f.read_bytes())
put('addons/box3d/README.md', b'# Box3D for Redot: Linux x86_64\n\nCopy addons/box3d into a project and restart Redot. This package contains Linux x86_64 debug and release libraries. Validated with Redot 26.3 stable (Web) and 26.4 alpha standard 9ad6bae5; release-only distribution. The debug export template is deferred.\n')
put('addons/box3d/LICENSE-redot-cpp.md', P('redot/redot-cpp/LICENSE.md').read_bytes())
for f in sorted(P(__file__).with_name('licenses').iterdir()):
    if f.is_file():
        put('licenses/' + f.name, f.read_bytes())
addon_files = dict(files)
for folder in ['branding', 'common', 'compare', 'samples']:
    for f in sorted((demo / folder).rglob('*')):
        if f.is_file() and f.suffix.lower() in {'.gd', '.uid', '.tscn', '.tres', '.png', '.svg', '.json', '.b3rec', '.wav', '.ogg', '.jpg', '.jpeg', '.gdshader', '.res', '.glb', '.gltf', '.obj', '.mtl', '.webp'}:
            put(f.relative_to(demo).as_posix(), f.read_bytes())
for f in demo.iterdir():
    if f.is_file() and f.suffix.lower() in {'.gd', '.uid', '.tscn', '.godot'}:
        put(f.name, f.read_bytes())
put('LICENSE', P('LICENSE').read_bytes())


def archive(name, items):
    inv = {k: hashlib.sha256(v).hexdigest() for k, v in sorted(items.items())}
    payload = dict(items)
    payload['SHA256SUMS.json'] = (json.dumps(inv, indent=2, sort_keys=True) + '\n').encode()
    with zipfile.ZipFile(root / name, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for k, v in sorted(payload.items()):
            info = zipfile.ZipInfo(k, (1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, v)
    (root / (name + '.sha256')).write_text(hashlib.sha256((root / name).read_bytes()).hexdigest() + '\n')


archive('box3d-linux-addon.zip', addon_files)
archive('box3d-linux-demo.zip', files)
