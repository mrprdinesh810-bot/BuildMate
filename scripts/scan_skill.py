"""Validate a fresh local NVIDIA SkillSpector JSON report. Never activate."""
import hashlib, json, sys
from pathlib import Path

def check(data):
    a=data.get('analysis_completeness') or {}
    return (data.get('execution_successful') is True and a.get('is_complete') is True
            and a.get('coverage_percent')==100 and a.get('total_components',0)>0
            and a.get('scanned_components')==a.get('total_components')
            and a.get('partially_inspected_files')==a.get('entirely_uninspected_files')==0
            and data.get('issues')==[] and data.get('suppressed_count')==0
            and data.get('risk_assessment',{}).get('recommendation')=='SAFE')

def digest(target):
    if target.is_symlink() or not target.is_dir():raise ValueError()
    h=hashlib.sha256()
    def walk(folder):
        for p in sorted(folder.iterdir()):
            if p.is_symlink():raise ValueError()
            if p.is_dir():walk(p)
            elif p.is_file():
                h.update(p.relative_to(target).as_posix().encode()+b'\0')
                h.update(str(p.stat().st_mode).encode()+b'\0')
                with p.open('rb') as stream:
                    h.update(hashlib.file_digest(stream,'sha256').digest())
            else:raise ValueError()
    walk(target)
    return h.hexdigest()

def main():
    if len(sys.argv)==3 and sys.argv[1]=='--digest':
        print(digest(Path(sys.argv[2])))
        return
    if len(sys.argv)!=4:sys.exit('BLOCK: supply report, candidate and trusted pre-scan digest')
    if digest(Path(sys.argv[2]))!=sys.argv[3]:sys.exit('BLOCK: content changed')
    report, target=map(Path,sys.argv[1:3])
    if report.is_symlink() or not report.is_file() or not (target/'SKILL.md').is_file():
        raise ValueError('Invalid input')
    if report.resolve().is_relative_to(target.resolve()):
        raise ValueError('Use a trusted report outside the candidate')
    data=json.loads(report.read_text(encoding='utf8'))
    if Path(data['skill']['source']).resolve()!=target.resolve() or not check(data):
        sys.exit('BLOCK: inspect source, coverage and findings locally')
    print('Static checks passed. Manual review and approval required.')
if __name__=='__main__':
    try: main()
    except Exception as e: sys.exit('BLOCK: '+type(e).__name__)
