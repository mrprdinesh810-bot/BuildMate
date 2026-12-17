from bridge import *
import tempfile
with tempfile.TemporaryDirectory() as t:
    p=Path(t)/'trial';p.write_bytes(b'test')
    r=dict(sha256=hashlib.sha256(b'test').hexdigest(),kind='real',passed=True,evidence='test log')
    def check(x):return verify(p,{'launch':'real'},{'launch':x})['status']
    assert check(r)=='CHECKS_PASSED'
    for x in [None,{},dict(r,passed=False),dict(r,passed='true'),dict(r,kind='mock'),dict(r,kind='unit'),dict(r,evidence=' '),dict(r,sha256='old')]:assert check(x)=='HOLD'
    assert verify(p,{'review':'human'},{'review':r})['status']=='HOLD'
    p.write_bytes(b'new');assert check(r)=='HOLD'
    try:verify(p,{},{});raise AssertionError()
    except ValueError:pass
    for stage in ['../secret','x']:
        try:prompt(stage);raise AssertionError()
        except ValueError:pass
    try:prompt(limit=10);raise AssertionError()
    except ValueError:pass
    for f in (ROOT/'references').glob('*.md'):
        assert messages('வணக்கம்',f.stem)[1]['content']=='வணக்கம்'
    print('Evidence, artifact change, route, Tamil and budget checks passed')
