p=open('v2.py').read()
i=p.index('table=box');j=p.index('for x in [1.76');l=p.index('for i in range(59)')
p=p[:i]+'''
sage=mat('Sage weave',(.185,.259,.203))
sand=mat('Linen',(.54,.44,.33))
for x,y,W,D in [(1.70,2.60,1.75,.52),(2.93,3.12,.52,.86)]:
 box(x+.025,y+.025,0,W-.05,D-.05,.09,g)
 box(x,y,.09,W,D,.287,o,.012)
 box(x,y,.378,W,D,.082,sage,.034)
box(1.70,2.6,.46,1.68,.07,.45,sage,.032)
box(3.38,2.60,.46,.07,1.38,.45,sage,.032)
table=box(.57,3.08,.71,2.4,.9,.05,o,.009);table.name='Table 2400 x 900'
for x in [1.13,2.41]:
 box(x-.17,3.25,.006,.34,.56,.024,k,.008)
 rod((x,-3.53,.03),(x,-3.53,.71),.079,k)
def chair(x,y):
 box(x-.23,y-.22,.41,.46,.44,.08,f,.038)
 ob=box(x-.226,y+.156,.46,.452,.082,.39,f,.04);ob.rotation_euler.x=.12
 for dx in [-.15,.15]:
  for dy in [-.15,.15]:rod((x+1.23*dx,-y+dy*1.22,.01),(x+dx,-y+dy,.42),.016,o)
for x in [.94,1.68,2.42]:chair(x,4.22)
for x,y in [(.94,3.79),(1.68,3.79),(2.42,3.79),(2.00,3.27),(2.61,3.27),(2.79,3.55)]:
 rod((x,-y,.761),(x,-y,.764),.144,sand)
 rod((x,-y,.764),(x,-y,.777),.115,w)
 rod((x,-y,.777),(x,-y,.779),.087,mat('cream'+str(x)+str(y),(.67,.64,.59)))
for x in [1.28,1.44]:
 rod((x,-3.48,.76),(x,-3.48,.782),.073,o)
 rod((x,-3.48,.782),(x,-3.48,.885),.039,sage)
''' +p[j:l].replace('1.76,2.74','1.28,2.26').replace('3.77','3.53')+p[l:]
p=p.replace('samples=26','samples=16').replace('resolution_percentage=100','resolution_percentage=88').replace('Achatova-v2.blend','L-bench.blend')
p=p[:p.index('views=[')]+"""views=[('Bench',(-.72,4.48,1.72),(1.99,3.32,1.03),24),('Side',(-1.26,3.31,1.39),(2.84,3.41,1.03),25)]
"""+p[p.index('for name,pos,target,lens'):]
p=p.replace('for name,*_ in views:',"""for name,*_ in views:""")
open('L.py','w').write(p)
