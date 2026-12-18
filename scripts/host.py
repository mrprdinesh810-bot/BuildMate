"""Trusted UI example. No model tools. Caller supplies trusted workflow events only."""
from bridge import prompt,permit

def next_stage(stage, mode='guided', *, delegated=False, accepted=False, passed=False,
               pending='', interruption=None, action=None, runs=0, fixes=0, more_steps=False, decisions=None, scope_confirmed=False, size="medium", risk=False, retained_core=None, audit=None, domain=None, target=None):
    from adapt import workflow, pending as unresolved
    flow=workflow(size,risk)
    if stage not in flow or mode not in ('guided','autonomous'):
        raise ValueError('Unknown state')
    def hold(message):
        return dict(stage=stage,status='wait',message=message)
    if any(type(n)!=int or n<0 or n>=3 for n in (runs,fixes)):
        return hold('Stop. Review the failed incident and await a new decision.')
    if action is not None:
        if not permit(action):return hold('Stopped. Confirm the exact action, destination and cost before '+str(action)+'.')
    if interruption is not None:
        return hold(str(interruption)+'\nResume: '+(pending or 'Continue the current decision?'))
    if pending:return hold(pending)
    gaps=unresolved({} if decisions is None else decisions)
    if gaps and stage!='idea':return hold('Resolve: '+', '.join(gaps))
    if stage in ('choice','change') and scope_confirmed is not True:
        return hold('Confirm the complete requirements or the explicitly delegated scope.')
    if stage in ('test','deliver') and passed is not True:
        return hold('Missing verified evidence. Keep this step open.')
    if accepted is not True and not (mode=='autonomous' and delegated is True):
        return hold(pending or 'Please confirm this step.')
    issues=audit_stage(stage,audit)
    if issues:return hold('Unresolved: '+', '.join(issues))
    if stage=='deliver':
        return dict(stage=stage,status='reviewed',message='No publication authorized.')
    following='build' if stage=='test' and more_steps else flow[flow.index(stage)+1]
    from adapt import route
    guide=route(dict(stage=following,domain=domain,target=target,size=size,risk=risk,retained_core=retained_core))
    return dict(stage=following,status='next',message=guide['instructions'])

EXITS={
 'idea':'goal audience journey','questions':'essentials constraints domain',
 'choice':'stack storage delivery','change':'impact rollback',
 'prepare':'access responsibilities cost','setup':'tools permissions',
 'plan':'coverage risks checkpoints','build':'output regression',
 'test':'evidence regression','deliver':'package evidence'
}
def audit_stage(stage,audit):
    """Host supplies verified flags and frozen IDs. Missing proof blocks progression."""
    if not isinstance(audit,dict):return ['stage audit']
    missing=[k for k in EXITS[stage].split() if audit.get(k) is not True]
    if stage in ('plan','build','test','deliver'):
        required=audit.get('required')
        results=audit.get('results')
        if not isinstance(required,list) or not required or not isinstance(results,dict):
            return missing+['requirement mapping']
        for key in required:
            if not isinstance(key,str) or not key.strip():missing.append('invalid ID')
            elif results.get(key) is not True:missing.append(key)
        if audit.get('human_due') is not False and audit.get('human_verified') is not True:
            missing.append('human checkpoint')
    return missing
