"""Offline checks using synthetic evidence. Does not access user projects."""
import json,unittest
from adapt import route,workers,contract
from bridge import ROOT,check,prompt,strict
from host import next_stage

class Tests(unittest.TestCase):
    def test_gates(self):
        for s in ('idea','choice','plan','test','deliver'):
            self.assertEqual(next_stage(s,passed=True)['status'],'wait')
        self.assertEqual(next_stage('choice',accepted=True)['stage'],'prepare')
        self.assertEqual(next_stage('test',accepted=True,passed=True,more_steps=True)['stage'],'build')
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
if __name__=='__main__':unittest.main(verbosity=2)
