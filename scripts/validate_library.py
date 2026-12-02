"""Validate source/export consistency, references, baseline lock and render smoke tests."""
import sys,json,hashlib,re
from pathlib import Path
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'src'))
from models import *
issues=[]
def require(ok,msg):
 if not ok:issues.append(msg)
lock=json.loads((ROOT/'baseline.lock.json').read_text())
for name,digest in lock['sha256'].items():
 f=ROOT/name;require(f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest()==digest,'Baseline checksum: '+name)
S=ROOT/'assets/characters/baseline-v4/svg'
files=list(S.glob('*.svg'));require(len(files)==768,'Expected 768 model SVGs')
allsvg=files+list((ROOT/'assets/characters/baseline-v4/acting-poses').glob('*.svg'))
for f in allsvg:
 text=f.read_text();root=ET.fromstring(text);ids=[e.attrib['id'] for e in root.iter() if 'id' in e.attrib]
 require(len(ids)==len(set(ids)),'Duplicate SVG IDs: '+f.name)
 require(all(x in ids for x in re.findall(r'url\(#([^\)]+)\)',text)),'Unresolved clip: '+f.name)
 require(not any(x in text for x in ['<image','linearGradient','radialGradient','href="http','href="file:']),'Non-flat/external asset: '+f.name)
compared=0
for n in ORDER:
 for v,_ in VIEWS:
  for e in [None]+([x[0] for x in EXPRESSIONS] if v in ('front','profile') else []):
   name=f'{n}-{v}'+(f'-{e}' if e else '')+'.svg'
   require(doc(fragment(n,v,e or 'neutral'))==(S/name).read_text(),'Source/export mismatch: '+name);compared+=1
# Render all character angle masters; only current geometry needs raster smoke tests here.
rendered=0
for n in ORDER:
 for v,_ in VIEWS:
  im=renderfrag(fragment(n,v),w=440,h=640);bb=im.getbbox()
  require(bb is not None and bb[0]>0 and bb[1]>0 and bb[2]<440 and bb[3]<640,'Bounds: '+n+'/'+v);rendered+=1
from animation import actor,POSES
for n in ORDER:
 for p,e in [('wave','joy'),('startle','shocked'),('cross','annoyed')]:
  s=doc(actor(n,1,220,ground=620,scale=1,poses=POSES[p],emotion=e),440,640)
  im=Image.open(BytesIO(cairosvg.svg2png(bytestring=s.encode())))
  require(im.getbbox() is not None,'Pose render: '+n+'/'+p);rendered+=1
# New repository must be independently reusable and contain no embedded credentials.
for sub in ['src','scripts']:
 for f in (ROOT/sub).glob('*.py'):
  t=f.read_text()
  require(('/home'+'/user/') not in t,'Hardcoded workspace path: '+f.name)
  require(not re.search(r'gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}',t),'Credential-like string: '+f.name)
cat=json.loads((ROOT/'catalog.json').read_text())
for a in cat['assets']:
 for p in a.get('paths',[]):require((ROOT/p).exists(),'Catalog missing path: '+p)
result={'passed':not issues,'locked_files':len(lock['sha256']),'model_svgs':len(files),'acting_svgs':len(allsvg)-len(files),'source_export_comparisons':compared,'render_smoke_checks':rendered,'issues':issues}
(ROOT/'docs/validation_results.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
raise SystemExit(bool(issues))
