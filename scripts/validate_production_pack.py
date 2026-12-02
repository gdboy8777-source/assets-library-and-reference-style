"""Validate reusable stage/prop/dialogue pack and isolated raw source, without artistic claims."""
import sys,json,hashlib,re,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
from io import BytesIO
from PIL import Image
import cairosvg
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'src'));sys.path.insert(0,str(R/'scripts'))
import environments as V
import stage_primitives as E
import dialogue_runtime as D
from render_story import load_plan,frame
issues=[];checks=0

def check(ok,msg):
 global checks
 checks+=1
 if not ok:issues.append(msg)

def inspect_svg(p):
 text=p.read_text();rt=ET.fromstring(text);ids=[e.get('id') for e in rt.iter() if e.get('id')]
 check(len(ids)==len(set(ids)),'Duplicate SVG IDs '+str(p.relative_to(R)))
 check(not any(s in text for s in ['<image','linearGradient','radialGradient','href="http','href="file:']),'External/non-flat SVG '+p.name)
 check(all(v in ids for v in re.findall(r'url\(#([^\)]+)\)',text)),'Missing clip ID '+p.name)
 return rt

bm=json.loads((R/'assets/backgrounds/bangladesh-v3/manifest.json').read_text());pm=json.loads((R/'assets/props/bangladesh-v1/manifest.json').read_text())
check(len(bm['stages'])==27,'Expected 27 stage variants');check(len(pm['props'])==33,'Expected 33 prop SVGs')
for stage in bm['stages']:
 p=R/stage['path'];rt=inspect_svg(p);check(hashlib.sha256(p.read_bytes()).hexdigest()==stage['sha256'],'Stage source digest '+stage['id'])
 check(any((R/stage['layers']).glob('*.svg')),'Missing layers '+stage['id'])
 for layer in (R/stage['layers']).glob('*.svg'):inspect_svg(layer)
 # Rebuild each stage from the standalone generic module and rasterize it independently.
 s=E.svg(V.BUILD[stage['id']]());im=Image.open(BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_width=480,output_height=270)))
 check(im.size==(480,270),'Stage rebuild '+stage['id'])
for prop in pm['props']:
 p=R/prop['path'];inspect_svg(p);im=Image.open(BytesIO(cairosvg.svg2png(bytestring=p.read_bytes(),output_width=320,output_height=320))).convert('RGBA');box=im.getbbox();check(box is not None,'Empty prop '+prop['id'])
# New-story renderer uses no archived film/audio/timing data.
plan,audio=load_plan(R/'examples/new-story-template/scene-plan.json');check(audio is None,'Synthetic starter must not borrow film narration')
for t,expected in [(.25,None),(1.5,'mitu'),(3.5,None),(5.5,'amena'),(7.5,None)]:
 im,svg,b=frame(plan,t,{});check(im.size==(1920,1080),'New-story frame size');check((b and b['speaker'])==expected,'Wrong bubble speaker at '+str(t))
 # frame() also asserts that only the one assigned actor is marked talking.
D.configure([{'dialogueId':'TEST','speaker':'mitu','start':1,'end':2,'words':[]}]);check(D.speech_pose(1.5,D.active(1.5))==('closed',0),'Unverified mouth heuristic must default OFF')
rejected=False
try:D.configure([{'dialogueId':'A','speaker':'mitu','start':1,'end':3},{'dialogueId':'B','speaker':'amena','start':2,'end':4}])
except AssertionError:rejected=True
check(rejected,'Overlapping direct dialogue should be rejected')
D.configure([])
# Raw source is a complete, pinned, reproducible example, not a path back into the sandbox film.
manifest=json.loads((R/'examples/film-maa-chair/source_snapshot.json').read_text());raw=R/'examples/film-maa-chair/source'
for f in manifest['sourceFiles']:
 p=raw/f['path'];check(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==f['packagedSha256'],'Raw source digest '+f['path'])
film=R/manifest['film']['path'];film_matched=film.stat().st_size==manifest['film']['bytes'] and hashlib.sha256(film.read_bytes()).hexdigest()==manifest['film']['sha256'];check(film_matched,'Full film hash/size')
lock=json.loads((R/'baseline.lock.json').read_text())['sha256'];baseline_ok=all((R/p).is_file() and hashlib.sha256((R/p).read_bytes()).hexdigest()==digest for p,digest in lock.items());check(baseline_ok,'Locked V4 artwork changed')
code="import sys;sys.path.insert(0,'scripts');import build_film_sequence_07 as m;m.prepare();im,act=m.render(903.5);assert im.size==(1920,1080);print(act)"
r=subprocess.run([sys.executable,'-c',code],cwd=raw,capture_output=True,text=True);check(r.returncode==0,'Isolated raw source render failed: '+r.stderr[-1200:])
# Credential scan only tracked/new pack content, never .git/config or installed dependencies.
for base in ['src','scripts','docs','examples','assets/backgrounds','assets/props']:
 for p in (R/base).rglob('*'):
  if not p.is_file() or '__pycache__' in p.parts or p.suffix.lower() in ['.pyc','.wav','.mp4','.png','.jpg','.pdf']:continue
  b=p.read_bytes();check(not re.search(rb'(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})',b),'Credential-like content: '+str(p.relative_to(R)))
result={'passed':not issues,'checks':checks,'stageVariants':27,'propSvgs':33,'newStorySamples':5,'isolatedRawSourceRenderPassed':r.returncode==0,'filmSha256Matched':film_matched,'baselineChanged':not baseline_ok,'technicalOnly':True,'artisticReviewComplete':False,'issues':issues}
(R/'docs/production_pack_validation.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2));raise SystemExit(bool(issues))
