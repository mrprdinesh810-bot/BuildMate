"""Check executable presence and optionally compare an observed dotted version."""
import argparse,shutil
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('names',nargs='*')
p.add_argument('--compare',nargs=2,metavar=('OBSERVED','MINIMUM'))
a=p.parse_args()
if not a.names and not a.compare:p.error('Choose tool names or --compare')
missing=False
for name in a.names:
    ok=bool(shutil.which(name))
    print(name,'available' if ok else 'missing')
    missing |= not ok
if a.compare:
    if any(not n.isdecimal() for v in a.compare for n in v.split('.')):p.error('Use dotted numeric versions')
    versions=[list(map(int,v.split('.'))) for v in a.compare]
    width=max(map(len,versions))
    got,need=[v+[0]*(width-len(v)) for v in versions]
    print('minimum met' if got>=need else 'below minimum')
    missing |= got<need
raise SystemExit(int(missing))
