"""Generate both comparison pages from templates, without inline binary data."""
from pathlib import Path
import json
for template,out,compare in [('index.tpl','Porovnanie.html',False),('photo/index.tpl','Technicka-rendery.html',True)]:
 refs={}
 for v in 'ACD':
  for i in '123':
   refs[('old' if compare else '')+v+i]=f'views/{v}{i}.png'
   if compare:refs[v+i]=f'photo/views/{v}{i}.jpg'
 assert all(Path(x).exists() for x in refs.values())
 s=Path(template).read_text(encoding='utf-8')
 Path(out).write_text(s.replace('DATA',json.dumps(refs)),encoding='utf-8')
