"""Reproduce observed expression without executing generated text."""
cases=[(0,3,1),(2,3,0),(0,1,0),(3,5,4)]
for label,f in [('Qwen output',lambda i,n:i%n),('Reference',lambda i,n:(i+1)%n)]:
    failures=[(i,n,w,f(i,n)) for i,n,w in cases if f(i,n)!=w]
    print(label,'HOLD' if failures else 'CHECKS_PASSED',failures)
    assert len(failures)==(3 if label=='Qwen output' else 0)
