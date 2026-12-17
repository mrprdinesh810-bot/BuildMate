import sys,re,pathlib
p=pathlib.Path(sys.argv[1])/'SKILL.md'
if p.is_symlink():sys.exit('Refusing link')
s=p.read_text()
a=s.split('---',2)
if len(a)!=3 or a[0].strip() or not a[2].strip() or not all(re.search('(?m)^'+k+': +\\S',a[1]) for k in ['name','description']):sys.exit('Invalid header or body')
print('Basic structure passed. Content review still required.')
