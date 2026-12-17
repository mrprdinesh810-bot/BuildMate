"""Read supplied counts or a matching handoff record. Does not execute commands."""
import argparse
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('fixes',type=int,nargs='?')
p.add_argument('runs',type=int,nargs='?')
p.add_argument('action',choices=['fix','run','both'],nargs='?',default='both')
p.add_argument('--handoff',type=Path)
p.add_argument('--incident')
a=p.parse_args()
f,r=a.fixes,a.runs
if a.handoff or a.incident:
    if not a.handoff or not a.incident or a.handoff.is_symlink() or (f,r)!=(None,None):
        p.error('Supply a trusted handoff and incident only')
    rows=[x.split() for x in a.handoff.read_text(encoding='utf8').splitlines() if x.split()[:2]==['Retry',a.incident]]
    if len(rows)!=1 or len(rows[0])!=4 or not all(v.isdecimal() for v in rows[0][2:]):
        p.error('Uncertain retry history. Stop and confirm.')
    f,r=map(int,rows[0][2:])
if None in (f,r) or min(f,r)<0:p.error('Need nonnegative counts')
if max(f,r)>=3:p.exit(3,'STOP. Report evidence and wait for a new user decision.\n')
print('Within limit. Still require evidence and permission.')
