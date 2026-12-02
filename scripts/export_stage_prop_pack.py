"""Rebuild prop SVGs, layer exports, stage anchors and navigable preview atlases."""
import sys,json,hashlib,xml.etree.ElementTree as ET
from pathlib import Path
from io import BytesIO
from PIL import Image,ImageDraw
import cairosvg
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'src'))
import environments as V
import stage_primitives as E
import story_props as P
from animation import actor,POSES
B=R/'assets/backgrounds/bangladesh-v3';D=R/'assets/props/bangladesh-v1';PRE=R/'reference/stages';D.mkdir(parents=True,exist_ok=True);PRE.mkdir(parents=True,exist_ok=True)
props={
 'cup-service':(E.cup,'0 -90 120 120',(-35,-65,100,100),{}),
}
# Every object retains origin (0,0) as its documented native contact/placement anchor.
items=[('cup-service',E.cup,{}),('cup-cracked-memory',E.cup,{'crack':True}),('cup-blue',E.cup,{'blue':True}),('kettle',E.kettle,{}),('wooden-chair',V.chair,{}),('cane-chair',V.cane_seat,{}),('stool',E.stool,{}),('terracotta-pot',V.pot,{}),('water-kolshi',V.pitcher,{}),('bucket',V.bucket,{}),('hand-tubewell',V.pump,{}),('hurricane-lantern',V.hurricane,{}),('alna-clothes-stand',V.alna,{}),('balance-scale',V.taka_scale,{}),('grain-sack',V.sack,{}),('stock-jar',V.jar,{}),('bowl',V.bowl,{}),('aluminium-hari',V.steelpot,{}),('mango-tree',V.tree,{}),('banana-clump',V.banana,{}),('palm-tree',V.palm,{}),('rickshaw',V.rickshaw,{}),('doll',P.doll,{}),('food-tray',P.food,{}),('shopping-bag',P.bag,{}),('glasses',P.glasses,{}),('chocolate',P.chocolate,{})]
meta=[];tiles=[]
for name,fn,kw in items:
 frag=fn(0,0,1,**kw);s=E.svg({'object':frag});s=s.replace('viewBox="0 0 1920 1080"','viewBox="-500 -750 1000 1000"').replace('width="1920" height="1080"','width="1000" height="1000"')
 # Tight SVG canvas is computed from a render, avoiding clipped tall/wide objects.
 im=Image.open(BytesIO(cairosvg.svg2png(bytestring=s.encode()))).convert('RGBA');box=im.getbbox();assert box,name
 assert box[0]>0 and box[1]>0 and box[2]<1000 and box[3]<1000,(name,box,"enlarge extraction viewport")
 x,y,w,h=box[0]-500-12,box[1]-750-12,box[2]-box[0]+24,box[3]-box[1]+24
 s=s.replace('viewBox="-500 -750 1000 1000"',f'viewBox="{x} {y} {w} {h}"').replace('width="1000" height="1000"',f'width="{w}" height="{h}"')
 p=D/(name+'.svg');p.write_text(s);crop=im.crop(box);crop.thumbnail((200,170));tile=Image.new('RGB',(240,205),'#f3e6ca');tile.paste(crop,((240-crop.width)//2,(176-crop.height)//2),crop);ImageDraw.Draw(tile).text((10,183),name,fill='#332f30');tiles.append(tile)
 meta.append({'id':'prop-'+name,'type':'prop','path':str(p.relative_to(R)),'source':'src/story_props.py' if fn.__module__=='story_props' else ('src/environments.py' if fn.__module__=='environments' else 'src/stage_primitives.py'),'function':fn.__name__,'kwargs':kw,'nativeOrigin':[0,0],'viewBox':[x,y,w,h],'status':'extracted-reference; shot contact must be reviewed'})
# Wider, coordinate-based furniture and portrait examples with explicit owner/story association.
for name,frag,view,origin,source in [
 ('table',E.table(0,0),[-230,-240,460,260],[0,0],'src/stage_primitives.py'),
 ('portrait-anwar-old',E.photo(0,0),[-10,-10,200,255],[0,0],'src/stage_primitives.py'),
 ('portrait-anwar-new',E.photo(0,0,new=True),[-10,-10,200,255],[0,0],'src/stage_primitives.py'),
 ('portrait-anwar-memorial',E.photo(0,0,new=True,garland=True),[-10,-10,200,255],[0,0],'src/stage_primitives.py'),
 ('empty-shelf',V.shelf(0,0),[-20,-20,340,95],[0,0],'src/environments.py'),
 ('sewing-workstation',P.sewing_workstation(0,0,1),[-380,-475,760,520],[0,0],'src/story_props.py')]:
 s=E.svg({'object':frag}).replace('viewBox="0 0 1920 1080"','viewBox="'+' '.join(map(str,view))+'"');p=D/(name+'.svg');p.write_text(s)
 meta.append({'id':'prop-'+name,'type':'prop','path':str(p.relative_to(R)),'nativeOrigin':origin,'viewBox':view,'source':source,'status':'story-specific portrait' if 'anwar' in name else 'extracted-reference; contact review required'})
(D/'manifest.json').write_text(json.dumps({'version':1,'props':meta,'warning':'Anwar portraits are story-specific. Replace portrait identity for another story. Cracked/blue cups are separate objects, never a recolour tween.'},indent=2)+'\n')
atlas=Image.new('RGB',(240*6,205*((len(tiles)+5)//6)),'#f3e6ca')
for i,im in enumerate(tiles):atlas.paste(im,(i%6*240,i//6*205))
atlas.save(PRE/'Prop_Atlas.jpg',quality=92)
stages=[];atlas=Image.new('RGB',(1440,300*9),'#f3e6ca');draw=ImageDraw.Draw(atlas)
for i,p in enumerate(sorted(B.glob('E*.svg'))):
 rt=ET.parse(p).getroot();code=p.name[:3];groups=[x.get('id') for x in rt if x.get('id')];layerdir=B/'layers'/code;layerdir.mkdir(parents=True,exist_ok=True)
 for group in rt:
  if not group.get('id'):continue
  root=ET.Element(rt.tag,rt.attrib);root.append(group);ET.ElementTree(root).write(layerdir/(group.get('id')+'.svg'),encoding='unicode')
 im=Image.open(BytesIO(cairosvg.svg2png(bytestring=p.read_bytes()))).convert('RGB');overlay=E.svg({'cast-scale-fixtures':actor('mitu',1,770,ground=1000,scale=1.03,poses=POSES['rest'],ident='stage-m')+actor('amena',1,1440,ground=1000,scale=1.03,poses=POSES['rest'],ident='stage-a')});lay=Image.open(BytesIO(cairosvg.svg2png(bytestring=overlay.encode()))).convert('RGBA');im.paste(lay,(0,0),lay);im.save(PRE/(p.stem+'.jpg'),quality=88);im.thumbnail((480,270));xx=i%3*480;yy=i//3*300;atlas.paste(im,(xx,yy));draw.text((xx+10,yy+276),p.stem,fill='#332f30')
 names=sorted({x.get('data-object') for x in rt.iter() if x.get('data-object')})
 anchors={'canvas':[1920,1080],'suggestedStandingGroundY':1000,'note':'Screen-space starting guides only, not solved perspective or physical contacts. Inspect per shot.'}
 if code in ['E04','E14','E17','E23','E27']:anchors.update(portraitBox=[1118,288,176,222],heroShelf=[1088,571],chairSeatCenter=[1255,879],suggestedPortraitFaceExclusion=[1138,310,1275,442])
 if code in ['E19','E20','E24']:anchors.update(portraitBox=[1185,313,206,265],heroShelf=[1118,641],chairSeatCenter=[966,861.3],suggestedPortraitFaceExclusion=[1205,333,1371,558])
 if code=='E26':anchors['containsFixedSleepingChild']=True
 stages.append({'id':code,'type':'background','path':str(p.relative_to(R)),'layers':str(layerdir.relative_to(R)),'preview':str((PRE/(p.stem+'.jpg')).relative_to(R)),'namedObjects':names,'anchors':anchors,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'status':'film-used design reference; research and continuity not fully certified'})
atlas.save(PRE/'Stage_Atlas_With_Cast.jpg',quality=91)
(B/'manifest.json').write_text(json.dumps({'version':1,'stages':stages,'rebuildSource':'src/environments.py','originalArt':'Code/SVG only; no reference photos embedded','familyCount':15,'environmentResearchQuotaComplete':False},indent=2)+'\n')
print('Exported',len(meta),'props;',len(stages),'stages; SVG layers and cast/prop atlases.')
