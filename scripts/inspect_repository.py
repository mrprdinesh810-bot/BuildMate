"""Read-only inventory. Use --all for review. Never read candidate code."""
from pathlib import Path
import argparse, os, collections
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('path',type=Path)
p.add_argument('--all',action='store_true',help='show every entry and size')
a=p.parse_args()
if a.path.is_symlink() or not a.path.is_dir():p.error('need a real directory')
root=a.path.resolve(strict=True)
counts=collections.Counter()
blocked=0
def fail(error):
    raise error
for directory,folders,files in os.walk(root,onerror=fail,followlinks=False):
    folders.sort()
    for name in sorted(folders+files):
        item=Path(directory)/name
        if item.is_symlink() or not (item.is_dir() or item.is_file()):
            blocked+=1
            if a.all or blocked<=3:print('BLOCK',repr(str(item.relative_to(root))))
        elif item.is_file():
            counts[item.suffix.lower()[:16] or '(none)']+=1
            if a.all:print(repr(str(item.relative_to(root))),item.stat().st_size)
print('Files:',sum(counts.values()),'Top types:',counts.most_common(5),'Blocked:',blocked)
if blocked:raise SystemExit(2)
