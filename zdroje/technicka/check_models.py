import bpy,os
for v in 'ACD':
 bpy.ops.wm.open_mainfile(filepath=os.path.abspath('Achatova-'+v+'.blend'))
 s=bpy.context.scene
 cams=[bpy.data.objects[n] for n in ('Dvere','Stred','Bojler')]
 assert [i for i in 'ACD' if not bpy.data.collections[i].hide_render]==[v]
 signature=[(tuple(o.location),tuple(o.rotation_euler),o.data.lens,o.data.shift_y) for o in cams]
 if v=='A':base=signature
 assert signature==base and not bpy.data.libraries
 print(v,signature)
