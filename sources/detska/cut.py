for n,f in [(1,'new'),(5,'new'),(6,'alt')]:
 a=open(f+'.py').read()
 a=a[:a.index('for n in [')]+'for n in ['+str(n)+']:'+a[a.index('\n b.ops.object.select_all'):]
 a=a[:a.index('   box(x,0,0,104')]+'''   box(x,0,0,104,4,125)
'''+a[a.index('   a=x+(101'):]
 a=a.replace('samples=6','samples=3').replace(f+'%d','cut%d').replace('(3.2,-10,14)','(1.96,-6,23)').replace('6.35','5.45').replace('0,180,G','0,90,G').replace('0,142','0,142')
 open('c%d.py'%n,'w').write(a)
