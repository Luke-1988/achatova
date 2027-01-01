a=open('near.py').read();l=open('fixed.py').read()
a=a.replace('[1,2,3,4]','[5,1,4]').replace(' if n<4:',l[l.index(' if n==5:'):l.index('  cab(130,342')]+'''
  old=set(s.objects);cab(130,0,60,55,0,135,G)
  for o in set(s.objects)-old:
   x,y,z=o.location;o.location=(3.20-x,3.97-y,z);o.rotation_euler.z=math.pi
  for x,c in [(10,A),(299,B)]:
   table(x,6,84,c,0)
   k=96 if x==10 else 213
   box(k,6,0,84,66,33,W);box(k,6,33,84,66,10,c,4);box(k,6,42,84,14,39,c,5)
   box(k+4,72,3,76,2,26,O)
 elif n<4:''')
a=a.replace(' for detail in [False]:',''' box(0,397,15,393,5,251,W);box(24,393,0,80,4,207,W);box(94,388,97,5,5,4,D)
 for detail in ([False,True] if n==5 else [True]):''').replace('o.hide_render=detail','o.hide_render=False')
a=a[:a.index('  s.render.resolution_x=960')]+'''
  if detail:
   cam.location=(3.80,1.66,1.58)
   cam.rotation_euler=(Vector((1.3,.77,1.04))-cam.location).to_track_quat('-Z','Y').to_euler()
  s.render.resolution_x=960;s.render.resolution_y=720;s.render.filepath=os.path.abspath('pair%d%d.png'%(n,detail));b.ops.render.render(write_still=True)
'''
open('pview.py','w').write(a)
