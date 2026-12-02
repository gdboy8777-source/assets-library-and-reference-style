"""V4 performance support without a film dependency; imports install the audited blink patch."""
from pathlib import Path
from copy import deepcopy
import math,re,inspect
import numpy as np
import animation as A
import models as M
import stage_primitives as E
ROOT=Path(__file__).resolve().parents[1];INK='#332f30';ease=A.ease
fs=(ROOT/'src/audited_face_v4.py').read_text();fs=fs[fs.index('def face('):]
fs=fs.replace("closed=e in ('joy','laugh','relief','sobbing')","closed=e in ('joy','laugh','relief','sobbing') or c.get('blink',False)")
fs=fs.replace('# Skin-colour eyelid surround',"dx+=c.get('look',0);dy+=c.get('look_y',0)\n  # Skin-colour eyelid surround")
fs=fs.replace("or c.get('blink',False)","or float(c.get('blink',0))>.96")
fs=fs.replace('aperture_top=top+3',"op=1-float(c.get('blink',0));aperture_top=185+(top+3-185)*op;bot=185+(bot-185)*op")
fs=fs.replace("ly=187 if closed else top+2", "ly=187 if closed else 185+(top+2-185)*(1-float(c.get('blink',0)))")
exec(fs,A.__dict__);M.face=A.face
def blinklevel(t,seed=0):
 # Deterministic irregular 3.1–6.2 s intervals, 170–210 ms lids, occasional double blink.
 rng=np.random.default_rng(409+seed);at=.85+seed*.37;centres=[]
 while at<125:
  centres.append(at)
  if rng.random()<.13:centres.append(at+.32)
  at+=float(rng.uniform(3.1,6.2))
 z=0.
 for c in centres:
  dt=t-c
  if -.085<=dt<=.105:
   z=max(z,ease((dt+.085)/.085) if dt<0 else 1-ease(dt/.105))
 return z

def world(local,x,g,k,n='mitu',lean=0,dy=0):
 a=local
 if M.C[n].get('child'):a=(33+.85*a[0],76.2+.7*a[1]);G=474.5
 else:G=569
 a=A.rot(a,lean,(220,390 if M.C[n].get('child') else 430))
 return x+(a[0]-220)*k,g+(a[1]+dy-G)*k

def contact_shadow(n,x,g,k,feet=None):
 # Two local contact shapes, no broad floating oval. Coordinates follow each sole,
 # with lower opacity/width during swing; root/head breathing never moves the ground.
 f='';feet=feet or [(199,561),(241,561)]
 for j,ft in enumerate(feet):
  xx,yy=world(ft,x,g,k,n);lift=max(0,561-ft[1])*k
  sy=g-2.7*k if not M.C[n].get('child') else g-1.8*k
  f+=f'<ellipse cx="{xx:.3f}" cy="{sy:.3f}" rx="{(18 if not M.C[n].get("child") else 14)*k*(1-min(.35,lift/85)):.3f}" ry="{3.1*k:.3f}" fill="#574734" fill-opacity="{.17*(1-min(.8,lift/30)):.3f}" stroke="none"/>'
 return f

def target_pose(n,targets,x,g,k,po=None,dy=0,lean=0):
 po=deepcopy(po or A.POSES['rest'])
 for j,wx,wy in targets:
  w=A.inv_hand(n,wx,wy,x,ground=g,scale=k,lean=lean,bodydy=dy)
  a=(166 if j==0 else 276,280)
  # A gently rounded elbow bowed outward, never an angular elbow construction.
  elbow=((a[0]+w[0])*.5+(-25 if j==0 else 25),(a[1]+w[1])*.5+38)
  po[j]=(elbow,w,'hold',0)
 return po

def phone(x,y,k=1,ang=0):
 return f'<g transform="translate({x} {y}) rotate({ang}) scale({k})">'+E.rect(-12,-28,24,56,'#394c4c',5,INK,2.5)+E.rect(-8,-20,16,35,'#759c94',2,'none')+E.line(-4,-24,4,-24,'#a8b7a8',2)+E.ell(0,22,2,2,'#b7b9a3','none')+'</g>'

def svg_layer(f):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080"><g stroke="{INK}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">{f}</g></svg>'
