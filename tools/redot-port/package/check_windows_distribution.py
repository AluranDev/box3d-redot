"""Strict Windows distribution scan with narrowly reviewed upstream metadata."""
import argparse, hashlib, json, re, sys
from pathlib import Path

PATTERNS = [re.compile(rb'(?i)[a-z]:[\\/]users[\\/][^\\/\x00\r\n]+[\\/]'), re.compile(rb'(?i)/home/[^/\x00\r\n]+/')]
REQUIRED = ['Redot-LICENSE.txt','Redot-COPYRIGHT.txt','Redot-AUTHORS.md','Redot-REDOT_AUTHORS.md','Box3D-LICENSE.txt','Box3D-addon-LICENSE.txt','redot-cpp-LICENSE.md']
POLICY_PATH = Path(__file__).with_name('upstream-exe-policy.json')

def collect(data):
    hits=[]
    for enc,text in [('ascii',data),('utf16le',data.decode('utf-16le',errors='ignore').encode('utf-8'))]:
        for pattern in PATTERNS:
            for m in pattern.finditer(text):
                context=text[max(0,m.start()-64):m.end()+96]
                hits.append({'encoding':enc,'offset':m.start(),'match_hex':m.group().hex(),'context_sha256':hashlib.sha256(context).hexdigest()})
    return hits

def _identities(policy):
    if isinstance(policy, dict) and 'identities' in policy:
        return policy['identities']
    return [policy]

def classify(data, name, policy):
    sha=hashlib.sha256(data).hexdigest(); hits=collect(data); exe=Path(name).suffix.lower()=='.exe'
    identities=_identities(policy)
    identity=next((item for item in identities if sha==item['exe_sha256']), None)
    recognized=False; findings=[]
    if exe and identity is not None:
        entries=identity['inventory']; expected=[{k:v for k,v in e.items() if k!='classification'} for e in entries]
        recognized=hits==expected
        for i,hit in enumerate(hits):
            entry=dict(hit)
            if recognized:
                entry['classification']=entries[i]['classification']
                entry['reason']=('Upstream build metadata with exact identity and inventory' if entry['classification']=='upstream_build_metadata' else 'Controller input sequence, not a personal directory')
                entry['provenance']=identity['source']; entry['review']=identity['review']; entry['source_url']=identity['source_url']
            else:
                entry['classification']='unresolved_personal_path';entry['reason']='Does not match an authorized identity and inventory'
            findings.append(entry)
    else:
        for hit in hits:
            entry=dict(hit)
            entry['classification']='unresolved_personal_path';entry['reason']='Does not match an authorized identity and inventory'
            findings.append(entry)
    errors=[]
    if exe and identity is None:errors.append('unrecognized_executable_identity')
    if exe and identity is not None and not recognized:errors.append('authorized_inventory_mismatch')
    if any(x['classification']=='unresolved_personal_path' for x in findings):errors.append('unresolved_personal_path')
    return {'sha256':sha,'bytes':len(data),'recognized_upstream_exe':recognized,'findings':findings,'errors':errors}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('directory',type=Path);parser.add_argument('--output',type=Path,required=True);parser.add_argument('--policy',type=Path,default=POLICY_PATH);args=parser.parse_args()
    root=args.directory.resolve(strict=True)
    if not root.is_dir() or args.output.exists():raise SystemExit('directory required and output must not already exist')
    policy=json.loads(args.policy.read_text(encoding='utf-8')); missing=[x for x in REQUIRED if not (root/'licenses'/x).is_file()];files={}
    for p in sorted(root.rglob('*')):
        if p.is_file():files[p.relative_to(root).as_posix()]=classify(p.read_bytes(),p.name,policy)
    result={'ok':not missing and not any(x['errors'] for x in files.values()),'missing_notices':missing,'policy_sha256':hashlib.sha256(POLICY_PATH.read_bytes()).hexdigest(),'files':files,'limit':'ASCII/UTF-16 screening; compressed and other encodings or license completeness require review.'}
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');return 0 if result['ok'] else 1
if __name__=='__main__':sys.exit(main())
