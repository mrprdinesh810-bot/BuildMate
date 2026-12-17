"""Portable, offline routing. No inference or execution. Host supplies trusted state."""
from bridge import prompt
import json,sys

def workers(probe,task,example='',failure='',*,isolated=False):
    if isolated is not True:
        raise ValueError('No tools, private data or side effects allowed in worker')
    if not isinstance(task,str) or not task.strip():raise ValueError('Missing task')
    style='compact' if probe in ('unknown','truncated','failed') else 'example' if probe=='format' else 'standard' if probe=='passed' else None
    if not style:raise ValueError('Unknown probe result')
    directive={'compact':'Return only a short Python function with the exact name. One return. No commentary.',
               'example':'Match the example. Return one complete function without commentary.',
               'standard':'Return one complete implementation. Check boundary cases.'}[style]
    if style=='example' and not example:raise ValueError('Supply a format example')
    return {'style':style,'messages':[{'role':'user','content':'\n'.join(s for s in
        [task,example,('Previous failure: '+failure) if failure else '',directive] if s)}]}

def route(state):
    if not isinstance(state,dict):raise ValueError('Expected state')
    for name in ('runs','fixes'):
        n=state.get(name,0)
        if type(n)!=int or n<0:raise ValueError('Invalid counters')
        if n>=3:return {'status':'stop','reason':'retry limit'}
    if state.get('action') or state.get('untrusted'):
        return {'status':'stop','reason':'separate permission or security review required'}
    key=state['stage']
    if key not in 'idea questions choice prepare setup plan build test deliver fix resume change'.split():
        raise ValueError('Invalid stage')
    if state.get('failed'):key='fix'
    return {'status':'guide',**prompt(key)}

def contract(spec):
    levels=('experiment','prototype','MVP','complete','professional','commercial')
    if spec['target'] not in levels:raise ValueError('Unknown target')
    out={};ids=set()
    for r in spec['requirements']:
        name=r['id']
        if not isinstance(name,str) or not name.strip() or name in ids or not isinstance(r['outcome'],str) or not r['outcome'].strip():
            raise ValueError('Invalid requirement')
        ids.add(name)
        checks=r['checks']
        if not isinstance(checks,dict) or not checks:raise ValueError('Missing checks')
        for key,value in checks.items():
            if not key.strip() or key in out or value not in ('code','device','human','simulation'):
                raise ValueError('Invalid check')
            out[key]=value
    if not out:raise ValueError('Empty requirements')
    if spec['target'] in levels[-2:] and ('human' not in out.values() or not set(out.values()) & {'code','device'}):
        raise ValueError('Require technical checks and human review')
    return out

if __name__=='__main__':
    from bridge import strict
    obj=json.load(sys.stdin,object_pairs_hook=strict)
    print(json.dumps({'route':route,'contract':contract,'worker':lambda x:workers(**x)}[sys.argv[1]](obj)))
