"""Reassemble historical exports, verifying every output before saving it."""
import argparse, base64, hashlib, json, re, zlib
from pathlib import Path
src=Path(__file__).resolve().parents[1]
repo=src.parents[1]
archive=src/'archive'
parser=argparse.ArgumentParser()
parser.add_argument('out',type=Path)
parser.add_argument('--only',help='Name of one export as listed in archive/sha256.json')
args=parser.parse_args()
args.out.mkdir(parents=True,exist_ok=True)
def insert(m):
    mode=m[1].decode()
    raw=m[2].decode()
    if raw.startswith('kuchyna-obyvacka/renders/'):
        raw='obyvacka/renders/'+raw.split('/')[-1]
    path=(repo/raw).resolve()
    if not path.is_relative_to(repo):raise ValueError(path)
    data=path.read_bytes()
    if mode=='base64':return base64.b64encode(data)
    if mode=='a85':return base64.a85encode(data)+b'~>'
    if mode.startswith('z'):return zlib.compress(data,int(mode[1:]))[2:-4]
    raise ValueError(mode)
records=json.loads((archive/'sha256.json').read_text())
for name in [args.only] if args.only else records:
    expected=records[name]
    template=(archive/(name+'.template')).read_bytes()
    data=re.sub(rb'@@SOURCE\[([^|]+)\|([^\]]+)\]@@',insert,template)
    if hashlib.sha256(data).hexdigest()!=expected:raise ValueError('Checksum mismatch: '+name)
    path=args.out/name
    if not path.exists():path.write_bytes(data)
    elif path.read_bytes()!=data:raise FileExistsError(path)
    print(name,expected)
