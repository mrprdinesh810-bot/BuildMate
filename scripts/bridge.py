"""Optional offline helper for trusted hosts. Python 3.10+. Never executes user tasks."""
from pathlib import Path
from contextlib import contextmanager
import time,json,sys,hashlib,re
ROOT=Path(__file__).resolve().parents[1]

def prompt(route, section='brief', retained_core=None):
    if not re.fullmatch('[a-z][a-z-]*',route):
        raise ValueError('invalid route')
    path=ROOT/'references'/(route+'.md')
    if path.is_symlink() or path.resolve().parent!=ROOT/'references':
        raise ValueError('invalid guide')
    core=(ROOT/'SKILL.md').read_text(encoding='utf8')
    digest=hashlib.sha256(core.encode()).hexdigest()
    guide=path.read_text(encoding='utf8')
    if route in ('security','skills','skillspector-setup','vault','portable','compatibility'):
        section='full'
    if section!='full':
        pieces=re.split(r'^## ([a-z-]+)$', guide, flags=re.M)
        sections=dict(zip(pieces[1::2],pieces[2::2]))
        guide=pieces[0].rstrip()
        if section!='brief':
            if section not in sections:raise ValueError('unknown section')
            guide+='\n## '+section+sections[section]
    text=('' if retained_core==digest else core+'\n')+guide
    size=len(text.encode())
    return dict(route=route,section=section,instructions=text,bytes=size,
                estimated_tokens=(size+3)//4,core_sha256=digest,core_sent=retained_core!=digest)

def permit(action,approved=False):
    return action in ('spend','delete','publish','share-private') and approved is True

@contextmanager
def records(path,task,stage):
    row=dict(task=task,stage=stage,start=time.time(),tokens=None,calls=None,status='error')
    def write():
        with Path(path).open('a',encoding='utf8') as f:
            print(json.dumps(row),file=f)
    row['status']='started'
    write()
    start=time.monotonic()
    try:
        yield row
    except BaseException:
        row['status']='error'
        raise
    else:
        row['status']='returned'
    finally:
        row['seconds']=round(time.monotonic()-start,5)
        write()

def check(contract,evidence,digest):
    if not isinstance(contract,dict) or not contract or not isinstance(evidence,dict) or not re.fullmatch('[a-f0-9]{64}',digest):
        return ['invalid contract or evidence']
    missing=[]
    for key,kind in contract.items():
        row=evidence.get(key)
        if not (isinstance(key,str) and key.strip() and kind in ('code','device','human','simulation')
            and isinstance(row,dict) and row.get('kind')==kind and row.get('sha256')==digest
            and row.get('passed') is True and isinstance(row.get('log'),str) and row['log'].strip()):
            missing.append(key)
    return missing

def strict(pairs):
    if len(dict(pairs))!=len(pairs):raise ValueError('duplicate field')
    return dict(pairs)

if __name__=='__main__':
    if len(sys.argv) in (3,4) and sys.argv[1]=='prompt':
        print(json.dumps(prompt(*sys.argv[2:]),ensure_ascii=True))
    elif len(sys.argv)==5 and sys.argv[1]=='verify':
        h=hashlib.sha256()
        with open(sys.argv[2],'rb') as f:
            for chunk in iter(lambda:f.read(1048576),b''):h.update(chunk)
        gaps=check(*(json.loads(Path(p).read_text(encoding='utf8'),object_pairs_hook=strict) for p in sys.argv[3:]),h.hexdigest())
        print(json.dumps({'status':'HOLD' if gaps else 'records matched','gaps':gaps}))
        sys.exit(int(bool(gaps)))
    else:sys.exit('prompt ROUTE [SECTION] | verify FILE CONTRACT.json EVIDENCE.json')

def usage(row, response, **values):
    """Optional metrics only. Record counts without prompt text or content."""
    row.update(route=response['route'],section=response['section'],
               instruction_bytes=response['bytes'],estimated_tokens=response['estimated_tokens'])
    for key in ('input_tokens','cached_input_tokens','output_tokens','calls','runs','fixes'):
        v=values.get(key)
        if v is not None and (type(v)!=int or v<0):raise ValueError(key)
        row[key]=v
    if row['input_tokens'] is not None and row['output_tokens'] is not None:
        row['tokens']=row['input_tokens']+row['output_tokens']
