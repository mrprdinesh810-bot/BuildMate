"""Trusted UI example. No model tools. Caller supplies trusted workflow events only."""
from bridge import prompt,permit

def next_stage(stage, mode='guided', *, delegated=False, accepted=False, passed=False,
               pending='', interruption=None, action=None, runs=0, fixes=0, more_steps=False):
    flow='idea questions choice prepare setup plan build test deliver'.split()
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
    if stage in ('test','deliver') and passed is not True:
        return hold('Missing verified evidence. Keep this step open.')
    if accepted is not True and not (mode=='autonomous' and delegated is True):
        return hold(pending or 'Please confirm this step.')
    if stage=='deliver':
        return dict(stage=stage,status='reviewed',message='No publication authorized.')
    following='build' if stage=='test' and more_steps else flow[flow.index(stage)+1]
    return dict(stage=following,status='next',message=prompt(following)['instructions'])
