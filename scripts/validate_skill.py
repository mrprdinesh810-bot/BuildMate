"""Check basic structure without executing skill content. Optional BuildMate integrity checks."""
import argparse,re
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('path',type=Path)
p.add_argument('--buildmate',action='store_true')
a=p.parse_args()
def read(rel):
    path=a.path/rel
    if a.path.is_symlink() or path.parent.is_symlink() or path.is_symlink() or not path.is_file() or path.stat().st_size>512000:
        p.error('Missing, oversized or linked file: '+rel)
    s=path.read_text(encoding='utf8').strip()
    if not s:p.error('Empty '+rel)
    return s
s=read('SKILL.md')
m=re.fullmatch(r'---\n(.+?)\n---\n(.+)',s,re.S)
if not m:p.error('Need frontmatter and body')
for key in ('name','description'):
    if len(re.findall('(?m)^'+key+r':[ \t]*\S',m[1]))!=1:p.error('Check '+key)
if a.buildmate:
    topics = 'idea questions choice research prepare setup compatibility vault skills security skillspector-setup modes resume save plan build film portable quality fix test deliver change'.split()
    for topic in topics:
        if not re.search(r'(?<![\w-])'+topic+r'(?![\w-])',m[2]):p.error('Unrouted '+topic)
        body=read('references/'+topic+'.md')
        for link in re.findall(r'(?<![\w-])([a-z][a-z-]+)\.md\b',body):
            if link not in topics and link!='security-report':p.error('Unknown guide '+link)
    for required in ('Guided','SkillSpector','three failed','manual tests'):
        if required not in m[2]:p.error('Review missing control: '+required)
    for name in 'PROJECT TECHNICAL PLAN PROGRESS HANDOFF security-report'.split():read('assets/'+name+'.md')
    for tool in 'attempt_limit check_environment inspect_repository scan_skill search_skills check_film bridge adapt host selftest validate_skill'.split():read('scripts/'+tool+'.py')
print('Structure OK. Behavior and security require separate tests.')
