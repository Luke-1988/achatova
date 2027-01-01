p=open('dims.py').read()
def edit(a,b):
 global p
 assert a in p
 p=p.replace(a,b)
edit("Kitchen & dining   /   Dimension check","Alternative   /   Bench at the peninsula")
edit("All dimensions in mm   •   Window at top, terrace at bottom","Study only   •   Peninsula and hob shifted 200 mm towards the window")
edit('600,1400','600,1200');edit('1310','1110');edit('1610','1410');edit('2000,W','1800,W');edit('2300,str','2100,str');edit("2700,1840","2700,1640");edit("2760,1880","2760,1680");edit("2800,2080","2800,1880")
edit("dim(1950,2730,3450,2730,'1,500',0,70)","""rect(1950,2400,1500,545,'#a4b8b2')
rect(1950,2400,1500,68,'#55736e')
label(2700,2670,'1,500 bench  /  2 seats',23,c,True)
dim(2460,600,2460,1800,'1,200',-155,220)""")
edit("for j in [-1,1]","for j in [1]");edit('3770','3360');edit("3320","2910");edit("4220","3810");edit("2600,2910,'720'","2400,2910,'510'");edit("3810,4930,'710'","3810,4930,'1,120'")
edit("Model dimensions only. Verify the 115 mm offset and door swing on site.","Six everyday seats. Check bench access, table supports and hob clearances on site.")
edit("Clearances.png","Bench-study.png")
exec(p)
