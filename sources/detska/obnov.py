from pathlib import Path
import hashlib, csv
root = Path(__file__).resolve().parent
def check(data):
    return len(data)==int(row['bytes']) and hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==row['git_blob_sha1']
errors=[]
with (root/'migracia.tsv').open(encoding='utf8') as stream:
    for row in csv.DictReader(stream,delimiter='\t'):
        p=root/row['path']
        if not p.exists() and p.suffix=='.zip':
            data=b''.join(q.read_bytes() for q in sorted(root.glob(p.name+'.[0-9][0-9][0-9]')))
            if check(data):
                with p.open('xb') as out:
                    out.write(data)
        if not p.is_file() or not check(p.read_bytes()):
            errors.append(row['path'])
if errors:
    raise SystemExit('Odlišné alebo chýbajúce súbory: '+str(errors))
print('Všetky súbory sa zhodujú so stavom pri migrácii.')
