"""Reusable story props, extracted from the film; positions are bottom/contact anchors."""
import math
import stage_primitives as E
INK='#332f30'
class T: INK=INK
def doll(x,y,k=.8):
 return E.group(E.ell(0,-39,17,19,'#d4a079')+E.path('M-15-22Q0-31 15-22L24 17H-24Z','#bb656e')+E.path('M-13-18L-33-1M13-18L33-1','none',T.INK,7)+E.path('M-10 17L-10 32M10 17L10 32','none',T.INK,8)+E.ell(-6,-41,2,2,T.INK)+E.ell(6,-41,2,2,T.INK)+E.path('M-5-32Q0-28 5-32','none',T.INK,2),x,y,k)

def food(x,y,k=1):
 return E.group(E.path('M-72-26L58-26L75 10H-85Z','#d4ba83')+E.ell(-8,-24,66,17,'#e6d9b9')+''.join(E.ell(-48+j*27,-26,14,8,'#bf8a43',T.INK,1.5) for j in range(4)),x,y,k)

def bag(x,y,k=.8):
 return E.group(E.path('M-30-42Q-35-91 0-90Q34-91 30-42','none','#746744',5)+E.path('M-47-44H47L55 35Q0 51-55 35Z','#c4ac70'),x,y,k)

def glasses(x,y,k=1,open_temple=0):
 s=E.rect(-44,-13,37,27,'none',6,T.INK,3)+E.rect(7,-13,37,27,'none',6,T.INK,3)+E.path('M-7-2Q0-8 7-2','none',T.INK,3)+E.path('M-44-5L-55-22','none',T.INK,3)+E.path(f'M44-5L{55+open_temple*10} {-22+open_temple*20}','none',T.INK,3)
 return E.group(s,x,y,k)

def chocolate(x,y,k=1,angle=0):
 s=E.rect(-20,-11,40,22,'#8d413d',3,T.INK,2)+E.rect(-12,-9,24,18,'#d2ad64',1,T.INK,1.4)+E.path('M-6-7V7M3-7V7','none','#9d763d',1.4)
 return f'<g transform="translate({x} {y}) rotate({angle}) scale({k})">{s}</g>'



def sewing_workstation(x,y,k=1):
 from environments import p,r,e,l,poly,flower,I
 s=E.table(1182,970,540,270,'#996535')
 s+=r(1005,665,345,28,'#293e36',7)+p('M1040 659V577Q1040 544 1081 544H1222Q1263 544 1263 584V659H1219V606H1100V659Z','#30483e')
 s+=e(1274,580,47,47,'#324b3f')+e(1274,580,31,31,'#b9b78d')
 for a in range(0,360,60):s+=l(1274,580,1274+31*math.cos(a*math.pi/180),580+31*math.sin(a*math.pi/180),I,3)
 s+=e(1274,580,10,10,'#617b63')+l(1062,611,1062,666,'#d5ceb4',4)+r(1048,662,42,6,'#bec4ae',2)+r(1195,523,18,23,'#a68d63',3)
 s+=p('M1068 575Q1130 560 1204 575','none','#c2a25b',3)+flower(1131,581,.45,'#c5a35b')
 s+=p('M1047 683Q1022 739 1065 797L1165 786L1160 690Z','#4c9b9c')+l(1063,699,1075,777,'#91c3af',3)
 s+=poly([(1085,851),(1262,851),(1288,911),(1061,911)],'#405e4b')+l(1125,838,1125,910,I,4)+l(1200,838,1200,910,I,4)
 s+=E.stool(1370,1000,.82)+r(940,676,57,14,'#d3b065',2)+e(964,664,13,7,'none',I,3)+e(982,660,13,7,'none',I,3)+l(974,656,1004,627,I,4)
 s+=p('M1283 620Q1381 723 1265 878','none','#665b3c',4)+p('M1032 702L1017 950H1345L1323 704','none','#4a5d48',7)
 return E.group(E.group(s,-1182,-970),x,y,k)
