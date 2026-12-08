import pathlib,zipfile,json,hashlib,re,argparse,sys
ap=argparse.ArgumentParser();ap.add_argument('--packages',required=True);ap.add_argument('--output',required=True);a=ap.parse_args();root=pathlib.Path(a.output).resolve();root.mkdir(parents=True,exist_ok=False);out=root/'extracted';out.mkdir();packages=pathlib.Path(a.packages).resolve();results={}
for zpath in sorted(packages.glob('*.zip')):
 dest=out/zpath.stem;dest.mkdir()
 with zipfile.ZipFile(zpath) as z:
  for n in z.namelist():
   p=pathlib.PurePosixPath(n)
   if p.is_absolute() or '..' in p.parts:raise ValueError('unsafe archive')
  z.extractall(dest)
 inv=json.loads((dest/'SHA256SUMS.json').read_text()); errors=[]
 actual={f.relative_to(dest).as_posix() for f in dest.rglob('*') if f.is_file()}
 if actual != set(inv)|{'SHA256SUMS.json'}:errors.append('archive inventory set mismatch')
 if not (dest/'addons/box3d/LICENSE-redot-cpp.md').is_file():errors.append('redot-cpp license missing')
 for name,h in inv.items():
  f=dest/name
  if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest()!=h:errors.append('hash '+name)
 m=(dest/'addons/box3d/box3d.gdextension').read_text();refs=re.findall(r'^windows\.(?:debug|release)\.x86_64\s*=\s*"res://([^"]+)"',m,re.M)
 for ref in refs:
  if not (dest/ref).is_file():errors.append('missing '+ref)
 if len(refs)!=2:errors.append('manifest missing Windows entries')
 if not (dest/'addons/box3d/LICENSE').is_file():errors.append('license missing')
 missing=[]
 if 'demo' in zpath.name:
  for f in dest.rglob('*'):
   if f.is_file() and f.suffix in ['.gd','.tscn','.tres','.godot']:
    text=f.read_text(encoding='utf-8',errors='replace')
    for resource in re.findall(r'\[ext_resource[^\]]*path="res://([^"\]]+)"',text):
     if not (dest/resource).is_file():errors.append('missing ext_resource '+str(f.relative_to(dest))+' '+resource)
    for ref in re.findall(r'res://[A-Za-z0-9_./-]+',text):
     path=ref[6:].rstrip('.')
     if path and not (dest/path).exists():missing.append({'file':str(f.relative_to(dest)),'reference':ref})
 results[zpath.name]={'hash_errors':errors,'files':len(inv),'unresolved_text_references':missing}
(root/'inspection.json').write_text(json.dumps(results,indent=2),encoding='utf-8');print(json.dumps({k:{'hash_errors':v['hash_errors'],'files':v['files'],'unresolved_count':len(v['unresolved_text_references'])} for k,v in results.items()},indent=2))

if len(results)!=2 or any(v['hash_errors'] for v in results.values()): sys.exit(1)
