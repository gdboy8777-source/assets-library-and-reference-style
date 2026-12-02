"""Render the standalone 60-second baseline acting example."""
import sys,os,math,subprocess,wave,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from animation import *
import numpy as np
import imageio_ffmpeg
FFMPEG=imageio_ffmpeg.get_ffmpeg_exe()
O=ROOT/'reference/showreels';O.mkdir(parents=True,exist_ok=True)
W,H,FPS,DURATION=1920,1080,24,60
# The stage is intentionally plain: expressions and weight shifts are the subject.
BASE=Image.new('RGB',(W,H),B.CREAM)
d=ImageDraw.Draw(BASE);d.rectangle((0,0,W,126),fill=B.BAND)
d.text((56,31),'চরিত্র ও অ্যানিমেশন লাইব্রেরি',font=B.B(35,True),fill=B.CREAM)
d.text((1330,49),'CHARACTER ACTING REEL / 60s',font=B.L(22),fill='#dfd2bc')
d.rectangle((0,890,W,1080),fill='#e8decc');d.line((55,890,1865,890),fill='#c4b396',width=3)
# Low-contrast simple architectural frame, with no texture or generated imagery.
for x in (110,1715):
 d.rounded_rectangle((x,355,x+96,620),46,outline='#ded3c0',width=3)
 d.line((x+48,365,x+48,610),fill='#ded3c0',width=3)
 d.line((x+8,478,x+88,478),fill='#ded3c0',width=3)
FONT_SMALL=B.B(22);FONT_LABEL=B.B(28,True)

def frame(t):
 idx=min(5,int(t//10));local=t-idx*10
 im=BASE.copy();d=ImageDraw.Draw(im)
 if t>=58.2:
  title='একই কাস্ট · আলাদা ব্যক্তিত্ব';sub='১০টি ডিজাইন · facial acting + physical movement · SVG animation test'
  f='';meta=[]
  u=t-58.2
  for j,n in enumerate(ORDER):
   po=blendpose(POSES['rest'],POSES['wave'],ramp(u,0,.55))
   k,w,kind,ang=po[1];po[1]=(k,(w[0]+5*math.sin(u*10+j),w[1]),kind,ang+12*math.sin(u*10+j))
   xx=132+j*184
   f+=actor(n,u,xx,scale=.84,poses=po,emotion='smile',nod=2*math.sin(u*3+j),ident=str(j))
   d.ellipse((xx-52,877,xx+52,898),fill='#d8c9af')
   d.text((xx-46,939),C[n]['nm'],font=B.B(19,True),fill=INK)
 else:
  title,sub,_=SCENES[idx]
  f,meta=action_scene(idx,local)
  for lab,x in meta:
   shadowwidth=77 if idx!=0 else 84
   if idx==4 and lab=='পিউ':shadowwidth-=16*pulse(local,6,6.35,6.8)
   d.ellipse((x-shadowwidth,878,x+shadowwidth,900),fill='#d8c9af')
  for lab,x in meta:
   # First scene's nameplate stays centred, not glued to the moving character.
   tw=d.textlength(lab,font=FONT_LABEL);d.text((x-tw/2,936),lab,font=FONT_LABEL,fill=INK)
 d.text((57,166),title,font=B.B(38,True),fill=INK)
 d.text((58,224),sub,font=B.B(24),fill=B.GREY)
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><g stroke="{INK}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">{f}</g></svg>'
 layer=Image.open(BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert('RGBA');im.paste(layer,(0,0),layer)
 d=ImageDraw.Draw(im)
 d.text((58,1008),'Flat SVG · smooth limb bends · no dialogue',font=B.L(20),fill='#776c60')
 d.text((1640,1008),f'{int(t):02d} / 60 sec',font=B.L(20),fill='#776c60')
 for j in range(6):
  xx=58+j*303;d.rounded_rectangle((xx,1050,xx+286,1057),3,fill='#cbbda8')
  p=clamp((t-j*10)/10)
  if p>0:d.rounded_rectangle((xx,1050,xx+max(3,286*p),1057),3,fill='#2e6f5e')
 return im,svg

def score():
 sr=44100;a=np.zeros((sr*60,2),dtype=np.float32)
 def tone(at,dur,freq,amp,pan=0):
  st=int(at*sr);N=min(int(dur*sr),len(a)-st)
  if N<=0:return
  t=np.arange(N)/sr
  env=(1-np.exp(-t*80))*np.exp(-t*3.8)
  sig=(np.sin(2*np.pi*freq*t)+.25*np.sin(2*np.pi*freq*2*t)+.09*np.sin(2*np.pi*freq*3*t))*env*amp
  a[st:st+N,0]+=sig*(1-pan*.35);a[st:st+N,1]+=sig*(1+pan*.35)
 notes=[62,65,69,67,65,72,69,67]
 for k in range(120):
  midi=notes[k%8];tone(k*.5,1.2,440*2**((midi-69)/12),.035,math.sin(k*.7))
 for at in (15.2,36.2,46.8,58.2):tone(at,.7,880,.045)
 # Footstep taps are subtle and never compete with facial acting.
 for at in [0.55,1,1.43,1.86,2.29,2.72,50.55,51,51.43,51.86,52.29]:tone(at,.18,115,.05)
 fade=np.minimum(1,np.arange(len(a))/(sr*.5))*np.minimum(1,(len(a)-np.arange(len(a)))/(sr*1.1));a*=fade[:,None]
 a=np.clip(a,-.9,.9)
 with wave.open(str(O/'original_soft_score.wav'),'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((a*32767).astype('<i2').tobytes())

def main():
 score()
 video=O/'Character_Acting_Showreel_V4_60s_1080p.mp4'
 cmd=[FFMPEG,'-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',str(O/'original_soft_score.wav'),'-map','0:v:0','-map','1:a:0','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-t','60','-movflags','+faststart',str(video)]
 log=open(O/'encoder.log','w');proc=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=log,stderr=log)
 shots=[.8,2.4,4,5.2,8.5,11.5,13.8,15,17.5,21,24,27,31.5,34,35.3,38.3,41.8,44,46.35,46.9,49,51,54.5,56.5,59]
 nearest={round(t*FPS):t for t in shots}
 st=time.time()
 for i in range(FPS*60):
  t=i/FPS;im,svg=frame(t)
  if i in nearest:
   im.save(O/f'frame-{i:04d}.jpg',quality=94)
   (O/f'pose-{i:04d}.svg').write_text(svg)
  proc.stdin.write(im.tobytes())
  if i%120==0:print(f'{i}/{FPS*60} frames; {time.time()-st:.1f}s',flush=True)
 proc.stdin.close();ret=proc.wait();log.close()
 if ret:raise RuntimeError((O/'encoder.log').read_text()[-3000:])
 images=sorted(O.glob('frame-*.jpg'));contact=Image.new('RGB',(1920,1080*math.ceil(len(images)/4)//4),B.CREAM)
 # 25 frames, 4 columns, fixed 480x270 thumbnails.
 contact=Image.new('RGB',(1920,math.ceil(len(images)/4)*300),B.CREAM);dd=ImageDraw.Draw(contact)
 for j,f in enumerate(images):
  sp=Image.open(f);sp.thumbnail((480,270));xx=(j%4)*480;yy=(j//4)*300;contact.paste(sp,(xx,yy));dd.text((xx+10,yy+274),f'{int(f.stem.split("-")[1])/FPS:.2f}s',font=B.L(17),fill=INK)
 contact.save(O/'Showreel_Contact_Sheet.jpg',quality=93)
 print('DONE',video,video.stat().st_size,'bytes',flush=True)

if __name__=='__main__':main()
