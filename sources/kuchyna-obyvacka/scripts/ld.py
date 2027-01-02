"""Blender -b models/rebuilt/L3-A-den.blend -P scripts/ld.py -- out sofa ..."""
from pathlib import Path
import bpy as b, sys, os, random
p=Path(__file__).parent
unified=(p/'unified.py').read_text()
exec(unified.split('cameras=dict')[0])
assert v.startswith(('L3-A-','L6-A-'))
v=v.replace('-A-','-D-')
# Remove A's shelf and books, cabinet, pedestal and duplicate baseboards.
for o in list(s.objects):
 if o.type!='MESH': continue
 x,y,z=o.location
 if o.name.startswith('Block') and ((x<-4.57 and y<-6.05 and z<2.10) or (abs(x-center)<.93 and y<-5.80 and z<.6) or (x<-5.31 and z<.08)):o.hide_render=True
 if o.name=='white.056':o.hide_render=True
# TV, fixed oak lining on masonry only, 3 flush faces
box(-5.08,-6.402,0,1.59,.028,2.65,'Honey oak')
box(center-.90,-5.815,.17,1.8,.30,.23,'Honey oak')
for j in range(3):box(center-.898+j*.6,-5.799,.174,.596,.018,.208)
box(center-.055,-6.06,.40,.11,.06,.265,'black')
# 250 mm deep library along long wall. Opening under first two bays accommodates sofa arm.
rnd=random.Random(12)
def shelf(u,z,w,h,depth=.25,x=0,m='white.001'):
 return box(-5.33+x,-2.105-u,z,depth,w,h,m)
cuts=[.090,.650,1.230,1.870,2.465,3.200,3.795,4.280]
heights=[.07,.406,.740,1.11,1.48,1.85,2.22,2.628]
for j,u in enumerate(cuts):
 z=.740 if j<2 else 0
 shelf(u,z,.018,2.65-z)
bindings=[m.name for m in b.data.materials if m.name.startswith('Binding')]
for j,(lo,hi) in enumerate(zip(cuts,cuts[1:])):
 a=lo+.018;w=hi-a
 start=2 if j<2 else 0
 shelf(a,heights[start],w,2.65-heights[start],.008)
 if j>=2:shelf(a,0,w,.07,.19)
 for i,z in enumerate(heights):
  if i<start:continue
  shelf(a,z,w,.022)
  if i==7:continue
  u=a+.015
  limit=w*rnd.uniform(.48,.98)
  if (i+j)%3==0:u+=w-limit-.015
  end=min(hi-.008,u+limit)
  if (i*3+j)%9 in (0,4):
   for q in range(3):
    shelf(a+w/2-.121,z+.022+q*.036,.242,.035,.16,.042,rnd.choice(bindings))
   continue
  while u<end-.052:
   wid=rnd.uniform(.021,.048);h=rnd.uniform(.19,min(.343,heights[i+1]-z-.045))
   x=rnd.uniform(.013,.029)
   shelf(u,z+.022,wid,h,.21,x,rnd.choice(bindings))
   if rnd.random()<.48:shelf(u+.003,z+.022+h*.78,wid-.006,.004,.002,x+.21,'Brass')
   u+=wid+.002
exec('cameras=dict'+unified.split('cameras=dict',1)[1])
