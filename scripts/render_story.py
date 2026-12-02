"""Render a NEW story plan using only the reusable library, not the archived film.
--at emits a still; --render requires original narration or explicit --silent-demo.
"""
from pathlib import Path
from io import BytesIO
import argparse,json,sys,math,subprocess,wave,hashlib
import numpy as np
from PIL import Image
import cairosvg,imageio_ffmpeg
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'src'))
import dialogue_runtime as D
import environments as V
import stage_primitives as E
import story_props as P
T,A,M=D.T,D.A,D.M

def remove_objects(root,names):
 for parent in list(root.iter()):
  for child in list(parent):
   if child.get('data-object') in names:parent.remove(child)

def load_plan(path):
 plan=json.loads(path.read_text());assert plan['fps']==24 and plan['size']==[1920,1080]
 assert plan['scenes'][0]['fromFrame']==0
 assert all(a['untilFrame']==b['fromFrame'] for a,b in zip(plan['scenes'],plan['scenes'][1:]))
 audio=(path.parent/plan['audio']).resolve() if plan.get('audio') else None;pcm=None;sr=24000
 if audio:
  with wave.open(str(audio),'rb') as w:
   assert w.getsampwidth()==2 and w.getnchannels()==1,'Use PCM16 mono WAV; do not silently resample/time-stretch narration'
   sr=w.getframerate();pcm=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768
  assert abs(len(pcm)/sr-plan['scenes'][-1]['untilFrame']/24)<=1/24,'Timeline must cover original narration exactly'
 D.configure(plan.get('dialogues',[]),pcm,sr,allow_heuristic=plan.get('allowApproximateWordMouths',False))
 return plan,audio

def frame(plan,t,cache):
 scene=next(s for s in plan['scenes'] if s['fromFrame']/24<=t<s['untilFrame']/24);u=t-scene['fromFrame']/24
 key=json.dumps([scene['stage'],scene.get('removeBackgroundObjects',[])])
 if key not in cache:
  import xml.etree.ElementTree as ET
  root=ET.fromstring(E.svg(V.BUILD[scene['stage']]()));remove_objects(root,set(scene.get('removeBackgroundObjects',[])))
  cache[key]=Image.open(BytesIO(cairosvg.svg2png(bytestring=ET.tostring(root)))).convert('RGB')
 im=cache[key].copy();frag='';cast=[];camera=scene.get('camera',[960,540,1]);assert camera[2]>=1
 for i,c in enumerate(scene['cast']):
  n=c['character'];x=c['x'];g=c.get('ground',1000);k=c.get('scale',1.05);po=A.POSES[c.get('pose','rest')];feet=None
  if c.get('poseKeys'):po=A.posekeys(u,c['poseKeys'])
  if c.get('walk'):
   walk=c['walk'];root=lambda z:A.mix(walk['x0'],walk['x1'],A.ramp(z,walk['start'],walk['end']));x=root(u);feet=A.footcycle(n,u,root,k,(walk['start'],walk['end']))
  if c.get('contacts'):po=T.target_pose(n,[(p['wrist'],*p['world']) for p in c['contacts']],x,g,k,po)
  breath=c.get('breathing',.65)*math.sin(t*(1.19+i*.021)+i*1.27)
  # Cancel torso breathing at wrists so a shared world-space contact remains stable.
  po=[((el[0],el[1]-breath*.55),(wr[0],wr[1]-breath),kind,angle) for el,wr,kind,angle in po]
  s,m=D.render_actor(n,t,x,g,k,po,emotion_name=c.get('emotion','thinking'),look=c.get('look',0),nod=c.get('nod',0),dy=breath,feet=feet,seed=i+1,seated=c.get('seated',False))
  frag+=s;cast.append(m)
 for prop in scene.get('props',[]):
  fn=getattr(E,prop['function'],None) or getattr(V,prop['function'],None) or getattr(P,prop['function'],None)
  assert fn and prop['function'] in ['cup','kettle','chair','stool','bowl','doll','bag','glasses','food','sewing_workstation']
  frag+=fn(prop['x'],prop['y'],prop.get('scale',1),**prop.get('kwargs',{}))
 if scene.get('steam'):
  for steam in scene['steam']:
   for i in range(2):
    q=(t*.3+i*.5)%1;frag+=E.path(f'M{steam[0]+4*math.sin(t+i)} {steam[1]-35-q*24}q-7-13 0-22','none','#f4e9cf',2).replace('/>',f' opacity="{.16*math.sin(q*math.pi)}"/>')
 bubble,check=D.bubble(t,cast,camera,scene.get('extraFaces',[]))
 if check:assert check['speaker_visible'],check
 cue=D.active(t);talkers=[c['name'] for c in cast if c['talking']]
 assert talkers==([cue['speaker']] if cue else []),(t,talkers,cue and cue['speaker'])
 svg=T.svg_layer(frag+bubble);layer=Image.open(BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert('RGBA');im.paste(layer,(0,0),layer)
 cx,cy,z=camera
 if z!=1:
  cw,ch=1920/z,1080/z;cx=max(cw/2,min(1920-cw/2,cx));cy=max(ch/2,min(1080-ch/2,cy));im=im.transform((1920,1080),Image.Transform.AFFINE,(1/z,0,cx-cw/2,0,1/z,cy-ch/2),resample=Image.Resampling.BICUBIC)
 return im,svg,check

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--plan',type=Path,default=R/'examples/new-story-template/scene-plan.json');p.add_argument('--at',type=float,default=1.5);p.add_argument('--output',type=Path,default=R/'local/new-story-preview.png');p.add_argument('--render',action='store_true');p.add_argument('--silent-demo',action='store_true');args=p.parse_args();plan,audio=load_plan(args.plan);args.output.parent.mkdir(parents=True,exist_ok=True);cache={}
 if not args.render:
  im,svg,check=frame(plan,args.at,cache)
  if args.output.suffix=='.svg':
   # An editable single SVG includes real vector stage layers plus the performance overlay.
   import xml.etree.ElementTree as ET
   scene=next(s for s in plan['scenes'] if s['fromFrame']/24<=args.at<s['untilFrame']/24)
   root=ET.fromstring(E.svg(V.BUILD[scene['stage']]()));remove_objects(root,set(scene.get('removeBackgroundObjects',[])));overlay=ET.fromstring(svg)
   for child in overlay:root.append(child)
   ET.ElementTree(root).write(args.output,encoding='unicode')
  else:im.save(args.output)
  print('Still rendered',args.output,check);return
 assert audio or args.silent_demo,'Full video requires supplied narration. Use --silent-demo only for the clearly labelled synthetic timing example.'
 n=plan['scenes'][-1]['untilFrame'];ff=imageio_ffmpeg.get_ffmpeg_exe();silent=args.output.with_name(args.output.stem+'-video-only.mp4')
 with open(args.output.with_suffix('.encode.log'),'w') as log:
  proc=subprocess.Popen([ff,'-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-an','-c:v','libx264','-threads','2','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',str(silent)],stdin=subprocess.PIPE,stdout=log,stderr=log)
  try:
   for i in range(n):
    im,_,_=frame(plan,i/24,cache);proc.stdin.write(im.tobytes())
  finally:proc.stdin.close()
  assert proc.wait()==0
 if audio:
  subprocess.run([ff,'-v','error','-y','-i',str(silent),'-i',str(audio),'-map','0:v','-map','1:a','-c:v','copy','-af','volume=-1.364151dB','-c:a','aac','-b:a','192k','-t',str(n/24),'-movflags','+faststart',str(args.output)],check=True)
 else:silent.replace(args.output)
 result={'file':args.output.name,'frames':n,'fps':24,'sourceAudio':str(audio) if audio else None,'silentSyntheticDemo':audio is None,'sourcePlanSha256':hashlib.sha256(args.plan.read_bytes()).hexdigest(),'listeningReviewed':False,'artisticReviewComplete':False,'finalDeliveryReady':False}
 args.output.with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
