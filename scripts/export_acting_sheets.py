"""Export current-wardrobe physical poses for all ten baseline designs."""
import sys,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from animation import *
from reportlab.pdfgen import canvas
O=ROOT/'reference/character-sheets'
S=ROOT/'assets/characters/baseline-v4/acting-poses';S.mkdir(exist_ok=True)
BEATS=[('rest','neutral',0,0),('open','curious',-3,-5),('think','thinking',2,7),('startle','shocked',-5,-5),('cross','annoyed',3,5),('heart','affection',-2,-6),('apology','guilty',3,8),('wave','joy',-2,-5)]
records=[];pages=[]
for n in ORDER:
 im=Image.new('RGB',(1920,1180),B.CREAM);d=ImageDraw.Draw(im)
 d.rectangle((0,0,1920,95),fill=B.BAND)
 d.text((38,20),C[n]['nm']+' — physical acting baseline',font=B.B(32,True),fill=B.CREAM)
 for j,(p,e,lean,nod) in enumerate(BEATS):
  x=24+(j%4)*474;y=120+(j//4)*507
  d.rounded_rectangle((x,y,x+450,y+485),16,fill=B.CREAM2,outline='#ddd0bb',width=2)
  frag=actor(n,1,220,ground=620,scale=1,poses=POSES[p],emotion=e,lean=lean,nod=nod,ident='pose')
  svg=doc(frag,440,640)
  f=S/f'{n}-{p}-{e}.svg';f.write_text(svg)
  sp=Image.open(BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert('RGBA');sp.thumbnail((400,405))
  im.paste(sp,(x+(450-sp.width)//2,y+12),sp)
  d.text((x+20,y+435),p+' · '+e,font=B.L(21),fill=INK)
  records.append({'character':n,'pose':p,'expression':e,'lean_degrees':lean,'head_degrees':nod,'file':f.relative_to(ROOT).as_posix()})
 d.text((38,1155),'Current V4 wardrobe · smooth spline limbs · pose examples, not lip-sync',font=B.L(16),fill=B.GREY)
 f=O/f'Acting-{n}.jpg';im.save(f,quality=94);pages.append(f)
c=canvas.Canvas(str(O/'Physical_Acting_Baseline_V4.pdf'),pagesize=(960,590))
c.setTitle('Current V4 Physical Acting Baseline')
for f in pages:c.drawImage(str(f),0,0,960,590);c.showPage()
c.save()
(S/'manifest.json').write_text(json.dumps(records,ensure_ascii=False,indent=2))
(ROOT/'examples/pose_presets.json').write_text(json.dumps(POSES,indent=2))
print('Exported',len(records),'SVG acting poses and',len(pages),'PDF pages')
