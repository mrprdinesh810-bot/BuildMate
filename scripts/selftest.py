"""Offline checks using synthetic evidence. Does not access user projects."""
import json,unittest
from adapt import route,workers,contract
from bridge import ROOT,check,prompt,strict
from host import next_stage,EXITS

def ready(stage):
    return dict.fromkeys(EXITS[stage].split(),True)|dict(required=['A'],results={'A':True},human_due=False)

class Tests(unittest.TestCase):
    def test_gates(self):
        for s in ('idea','choice','plan','test','deliver'):
            self.assertEqual(next_stage(s,passed=True)['status'],'wait')
        self.assertEqual(next_stage('choice',accepted=True,scope_confirmed=True,audit=ready('choice'))['stage'],'prepare')
        self.assertEqual(next_stage('test',accepted=True,passed=True,more_steps=True,audit=ready('test'))['stage'],'build')
    def test_budget(self):
        for op in ('spend','delete','publish','share-private'):
            self.assertEqual(next_stage('build','autonomous',delegated=True,action=op)['status'],'wait')
    def test_resume(self):
        result=next_stage('choice',pending='Which language?',interruption='A browser can run JavaScript.')
        self.assertTrue(result['message'].endswith('Which language?'))
        self.assertEqual(result['stage'],'choice')
    def test_limits(self):
        for k in ('runs','fixes'):
            self.assertEqual(route({'stage':'test',k:3})['status'],'stop')
            self.assertEqual(next_stage('build',accepted=True,**{k:3})['status'],'wait')
        self.assertEqual(route({'stage':'test','failed':True,'runs':2})['route'],'fix')
    def test_workers(self):
        with self.assertRaises(ValueError):workers('unknown','test')
        for key,want in [('unknown','compact'),('truncated','compact'),('failed','compact'),('format','example'),('passed','standard')]:
            self.assertEqual(workers(key,'test','example',isolated=True)['style'],want)
    def test_scope(self):
        spec=json.loads((ROOT/'assets'/'Acceptance.json').read_text())
        self.assertEqual(len(contract(spec)),3)
        spec['requirements'][0]['checks'].pop('F01-polish')
        with self.assertRaises(ValueError):contract(spec)
        with self.assertRaises(ValueError):json.loads('{"x":1,"x":2}',object_pairs_hook=strict)
    def test_evidence(self):
        h='8'*64;r={'kind':'device','sha256':h,'passed':True,'log':'demo.log'}
        self.assertFalse(check({'x':'device'},{'x':r},h))
        for delta in [{'kind':'simulation'},{'sha256':'0'*64},{'passed':False},{'log':''}]:
            self.assertTrue(check({'x':'device'},{'x':{**r,**delta}},h))
        self.assertTrue(check({'x':'device'},{},h))
    def test_route(self):
        for x in (ROOT/'references').glob('*.md'):
            self.assertEqual(prompt(x.stem)['route'],x.stem)
        with self.assertRaises(ValueError):prompt('../SKILL')
        self.assertEqual(route({'stage':'build','untrusted':True})['status'],'stop')
    def test_questions(self):
        for m in ('guided','autonomous'):
            for x in ('pending','recommended','blocked','unknown'):
                self.assertEqual(next_stage('build',m,accepted=True,delegated=True,decisions={'storage':x})['status'],'wait')
        self.assertEqual(next_stage('choice',accepted=True)['status'],'wait')
        self.assertEqual(route(dict(stage='build',decisions={'budget':'pending'}))['status'],'wait')
    def test_section(self):
        p=prompt('quality','data')
        self.assertIn('real duplicates',p['instructions'])
        self.assertNotIn('frame pacing',p['instructions'])
        with self.assertRaises(ValueError):prompt('quality','nonsense')
        self.assertEqual(prompt('security')['section'],'full')
    def test_reuse(self):
        a=prompt('build')
        self.assertTrue(prompt('test',retained_core='wrong')['core_sent'])
        self.assertFalse(prompt('test',retained_core=a['core_sha256'])['core_sent'])
    def test_size(self):
        from adapt import workflow
        self.assertEqual(workflow('small')[0],'change')
        self.assertEqual(workflow('small',True)[0],'idea')
        self.assertEqual(next_stage('change',size='small',accepted=True,scope_confirmed=True,audit=ready('change'))['stage'],'plan')
    def test_no_repeat(self):
        self.assertEqual(route(dict(stage='test',failed=True,new_evidence=False))['status'],'stop')
    def test_language(self):
        self.assertNotIn('Python',str(workers('unknown','Write SQL',isolated=True)))
    def test_metrics(self):
        from bridge import usage
        row={'tokens':None}
        usage(row,prompt('test'))
        self.assertIsNone(row['tokens'])
        usage(row,prompt('plan'),input_tokens=20,cached_input_tokens=10,output_tokens=5)
        self.assertEqual(row['tokens'],25)
    def test_domain(self):
        self.assertEqual(route(dict(stage='quality',domain='finance'))['section'],'data')
        self.assertEqual(route(dict(stage='plan',target='commercial'))['section'],'details')
        self.assertEqual(route(dict(stage='film'))['section'],'details')
    def test_stage_exits(self):
        for stage,keys in EXITS.items():
            opts=dict(accepted=True,passed=True,scope_confirmed=True,size='micro' if stage=='change' else 'medium')
            for k in keys.split():
                a=ready(stage)
                del a[k]
                self.assertEqual(next_stage(stage,audit=a,**opts)['status'],'wait')
            self.assertIn(next_stage(stage,audit=ready(stage),**opts)['status'],('next','reviewed'))
    def test_smart_sort(self):
        self.assertEqual(route(dict(stage='questions',domain='desktop'))['section'],'desktop')
        self.assertEqual(route(dict(stage='test',risk=True))['section'],'critical')
        for key in ('performance','recovery'):
            self.assertEqual(route(dict(stage='quality',domain=key))['section'],key)
    def test_missing_mapping(self):
        a=ready('plan')
        a['required'].append('undo')
        self.assertEqual(next_stage('plan',accepted=True,audit=a)['status'],'wait')
    def test_manual(self):
        a=ready('test')
        a['human_due']=True
        self.assertEqual(next_stage('test','autonomous',delegated=True,passed=True,audit=a)['status'],'wait')
    def test_failed_delivery(self):
        a=ready('deliver')
        a['results']['A']=False
        self.assertEqual(next_stage('deliver',accepted=True,passed=True,audit=a)['status'],'wait')
    def test_core_recovery(self):
        self.assertTrue(prompt('test',retained_core='v1.7')['core_sent'])
if __name__=='__main__':unittest.main(verbosity=2)
