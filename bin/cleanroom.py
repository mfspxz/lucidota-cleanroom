#!/usr/bin/env python3
"""Read-only intake of pinned ZIPs, map projects, provision a single Cargo directory source."""
import argparse, collections, concurrent.futures, hashlib, io, json, os, re, shutil, stat, tarfile, tempfile, time, tomllib, urllib.request, zipfile
from pathlib import Path, PurePosixPath

ROOT=Path(__file__).resolve().parent.parent
R=ROOT/'receipts'
for d in ('receipts','toolchains','staging','projects','deps','cargo-home','targets'):(ROOT/d).mkdir(exist_ok=True)
INPUTS={
 'estate':'be4f76d2929bb08f25e56a83293585301ea3fbecd3a9d054bcec1af968f46b36',
 'build':'15c7ec9914c463459097e95e212bdff098696cf050b88bcac565815ed65da0d4',
}
REG={'registry+https://github.com/rust-lang/crates.io-index','sparse+https://index.crates.io/'}
def digest(b): return hashlib.sha256(b).hexdigest()
def dump(p,o):
 t=p.with_suffix(p.suffix+'.tmp')
 t.write_text(json.dumps(o,indent=2,sort_keys=True)+'\n'); t.replace(p)
def path_ok(n):
 return bool(n) and not n.startswith('/') and '\\' not in n and not any(x in ('','..','.') for x in n.split('/'))
def dep_paths(v,p=''):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and ('dependencies' in p or p.startswith('patch.') or p.startswith('replace.')):
   yield p,v['path']
  for k,x in v.items(): yield from dep_paths(x,(p+'.' if p else '')+k)
def intake(inp):
 projects=[]; missing=[]; scope=[]; crates={}; exceptions=[]
 for tag,h in INPUTS.items():
  input_file=inp/(tag+'.zip')
  with input_file.open('rb') as f: assert hashlib.file_digest(f,'sha256').hexdigest()==h,tag
  mount=ROOT/'projects'/tag
  mount.mkdir(parents=True,exist_ok=True); staged=[]
  with zipfile.ZipFile(input_file) as z:
   infos=[i for i in z.infolist() if not i.is_dir()]
   ns={i.filename:i for i in infos}
   assert len(ns)==len(infos),f'{tag}: duplicate members'
   # Development sources and their complete workspace subtrees; untouched original ZIP remains authoritative.
   manifests=[n for n in ns if n.endswith('/Cargo.toml') or n=='Cargo.toml']
   roots=sorted({n.rsplit('/',1)[0] for n in manifests},key=lambda x:(x.count('/'),x))
   selected=[]
   for d in roots:
    if not any(d==x or d.startswith(x+'/') for x in selected):selected.append(d)
   if tag=='build':selected+=['exact-build/source/sun-eater-integration','exact-build/source/capability-registry','exact-build/manifest']
   for n,i in sorted(ns.items()):
    if not any(n.startswith(d+'/') for d in selected):continue
    mode=stat.S_IFMT(i.external_attr>>16)
    if not path_ok(n) or mode not in (0,stat.S_IFREG) or any(s in ('.git','.ssh','.aws','target') for s in n.split('/')) or re.search(r'(^|/)(\.env(?:\.[^/]+)?|credentials(?:\.toml)?|id_(?:ed25519|rsa))$|\.(?:pem|key|p12|pfx|sqlite|sqlite3|db)$',n,re.I):
     exceptions.append([tag,n,'not staged: special, build output, state or credential-shaped']);continue
    b=z.read(i); dst=mount/n; dst.parent.mkdir(parents=True,exist_ok=True)
    if dst.exists():
     if digest(dst.read_bytes())!=digest(b):raise ValueError(f'locally modified, not overwritten: {dst}')
    else: dst.write_bytes(b)
    staged.append(n)
   for n in sorted(manifests):
    try: m=tomllib.loads(z.read(n).decode())
    except Exception as e: exceptions.append([tag,n,str(e)]);continue
    local=mount/n; pkg=m.get('package',{}); w=m.get('workspace')
    projects.append(dict(snapshot=tag,manifest=n,manifest_sha256=digest(z.read(n)),package=pkg.get('name'),rust_version=pkg.get('rust-version'),workspace=w is not None,declared_members=len(w.get('members',[])) if w is not None else None,lock_here=local.with_name('Cargo.lock').exists(),root=str(local.parent.relative_to(ROOT))))
    for key,p in dep_paths(m):
     dst=(local.parent/p/'Cargo.toml').resolve()
     if not dst.is_relative_to(mount) or not dst.is_file(): missing.append([tag,n,key,p])
   for n in sorted(x for x in ns if x.endswith('/Cargo.lock') or x=='Cargo.lock'):
    try: lock=tomllib.loads(z.read(n).decode())
    except Exception as e: exceptions.append([tag,n,str(e)]);continue
    scope.append([tag,n,digest(z.read(n))])
    for p in lock.get('package',[]):
     s=p.get('source')
     if s is None:continue
     if s not in REG or not re.fullmatch('[0-9a-f]{64}',p.get('checksum','')):
      exceptions.append([tag,n,'unsupported source or missing checksum',p['name'],p['version'],s]);continue
     name,v=p['name'],p['version']; sha=p['checksum']
     if not re.fullmatch(r'[A-Za-z0-9_-]+',name) or not re.fullmatch(r'[0-9][A-Za-z0-9.+-]*',v):raise ValueError((name,v))
     k=(name,v)
     if k in crates and crates[k]!=sha:raise ValueError(f'checksum conflict: {k}')
     crates[k]=sha
   dump(R/(tag+'-stage.json'),dict(archive=h,scope=selected,staged_files=len(staged),bytes=sum(ns[n].file_size for n in staged)))
 dump(R/'projects.json',projects);dump(R/'missing-paths.json',missing);dump(R/'intake-exceptions.json',exceptions);dump(R/'lockfiles.json',scope)
 dump(R/'crate-union.json',[dict(name=n,version=v,sha256=h) for (n,v),h in sorted(crates.items())])
 cards=R/'project-cards';cards.mkdir(exist_ok=True)
 with zipfile.ZipFile(inp/'build.zip') as z: commits=json.loads(z.read('exact-build/manifest/RELEASE-PROVENANCE.json'))['built_from']['source_commits']
 aliases=json.loads((ROOT/'project-aliases.json').read_text())
 lines=[]
 for p in projects:
  key=p['snapshot']+':'+p['manifest']; loc=ROOT/p['root']; mount=ROOT/'projects'/p['snapshot']
  parent=next((x for x in (loc,*loc.parents) if x.is_relative_to(mount) and (x/'Cargo.lock').is_file()),None)
  card=dict(p,key=key,aliases=[a for a,k in aliases.items() if k==key],archive_sha256=INPUTS[p['snapshot']],nearest_lock=str((parent/'Cargo.lock').relative_to(ROOT)) if parent else None,nearest_lock_sha256=digest((parent/'Cargo.lock').read_bytes()) if parent else None,vcs_state='archive snapshot; working tree and complete ancestry unverified',release_context={'dispatcher_manifest_commits':commits,'note':'Recorded release provenance only, not an identity assertion for every directory.'} if p['snapshot']=='build' else None)
  slug=loc.name+'-'+digest(key.encode())[:10]+'.json'
  dump(cards/slug,card);lines.append((key,slug,card['nearest_lock'] or 'UNLOCKED'))
 (R/'REPO-MAP.tsv').write_text('project_key\tcard\tnearest_lock\n'+''.join('\t'.join(x)+'\n' for x in sorted(lines)))
 print(f'{len(projects)} manifests; {len(scope)} lockfiles; {len(crates)} unique registry packages; {len(missing)} unresolved path references; {len(exceptions)} exceptions')
def vendor_one(p):
 n,v,h=p['name'],p['version'],p['sha256']; nv=f'{n}-{v}'; dest=ROOT/'deps'/'vendor'/nv
 if dest.exists():
  record=json.loads((dest/'.cargo-checksum.json').read_text())
  if record['package']!=h or not all((dest/x).is_file() and digest((dest/x).read_bytes())==y for x,y in record['files'].items()):raise ValueError(f'vendor tamper {nv}')
  return 'reverified'
 u=f'https://static.crates.io/crates/{n}/{nv}.crate'
 for i in range(3):
  try:
   with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Lucidota cleanroom intake/1.0'}),timeout=15) as res: b=res.read(70_000_001)
   break
  except Exception:
   if i==2:raise
   time.sleep(i+1)
 if len(b)>70_000_000 or digest(b)!=h:raise ValueError(f'package checksum or size mismatch {nv}')
 with tempfile.TemporaryDirectory(dir=ROOT/'staging') as tmp:
  t=Path(tmp)/nv;t.mkdir(); files={}; expanded=0
  with tarfile.open(fileobj=io.BytesIO(b),mode='r:gz') as z:
   for m in z:
    s=m.name.rstrip('/')
    if s==nv and m.isdir():continue
    if not s.startswith(nv+'/'): raise ValueError(f'wrong tar root {nv}')
    rel=s[len(nv)+1:]
    if not path_ok(rel) or (not m.isdir() and not m.isreg()) or rel=='.cargo-checksum.json':raise ValueError(f'unsafe tar path {nv}')
    if m.isdir(): continue
    expanded+=m.size
    if expanded>256_000_000 or rel in files:raise ValueError(f'oversize or duplicate {nv}')
    raw=z.extractfile(m).read();dst=t/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(raw);files[rel]=digest(raw)
  if 'Cargo.toml' not in files:raise ValueError(f'no Cargo.toml {nv}')
  dump(t/'.cargo-checksum.json',{'files':files,'package':h})
  t.rename(dest)
 return 'downloaded'
def vendor(concurrency):
 items=json.loads((R/'crate-union.json').read_text()); (ROOT/'deps'/'vendor').mkdir(exist_ok=True)
 result=[]; stats=collections.Counter()
 def run(p):
  try:return dict(p,status=vendor_one(p))
  except Exception as e:return dict(p,status='blocked',error=str(e))
 with concurrent.futures.ThreadPoolExecutor(max_workers=concurrency) as pool:
  for i,r in enumerate(pool.map(run,items),1):
   result.append(r);stats[r['status']]+=1
   if i%40==0: print(i,dict(stats),flush=True);dump(R/'vendor-status.json',result)
 dump(R/'vendor-status.json',result); print(len(result),dict(stats),flush=True)
 return int(bool(stats['blocked']))
if __name__=='__main__':
 p=argparse.ArgumentParser();s=p.add_subparsers(dest='action',required=True);i=s.add_parser('intake');i.add_argument('archives',type=Path);v=s.add_parser('vendor');v.add_argument('--transfers',type=int,choices=range(1,13),default=1);a=p.parse_args()
 if a.action=='intake':intake(a.archives)
 else: raise SystemExit(vendor(a.transfers))
