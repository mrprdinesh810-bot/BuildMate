import os,sys,pathlib
root=pathlib.Path(sys.argv[1]).resolve(strict=True)
for folder,dirs,files in os.walk(root):
 if '.git' in dirs:dirs.remove('.git')
 for n in sorted(files+dirs):
  p=pathlib.Path(folder)/n
  if p.is_symlink():print('skip link',repr(str(p.relative_to(root))))
  elif p.is_file():print(repr(str(p.relative_to(root))),p.stat().st_size)
