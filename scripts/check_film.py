"""Read-only checks for a local constant-rate film with sound."""
import argparse, json, math, re, subprocess
from fractions import Fraction
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('file', type=Path)
p.add_argument('seconds', type=Fraction)
p.add_argument('fps', type=Fraction)
p.add_argument('width', type=int)
p.add_argument('height', type=int)
a = p.parse_args()
if not a.file.is_file() or min(a.seconds,a.fps,a.width,a.height)<=0:
    p.error('Need a local file and positive targets')
path = str(a.file.resolve())

def run(program,*args):
    try:
        result = subprocess.run([program,'-protocol_whitelist','file',*args],
                                text=True,capture_output=True,check=True)
    except FileNotFoundError:
        p.error('Missing '+program)
    except subprocess.CalledProcessError as e:
        p.error(program+' failed '+e.stderr[-320:])
    return result

def check():
    streams = json.loads(run('ffprobe','-v','error','-count_frames','-show_streams',
                             '-of','json',path).stdout)['streams']
    v = next(s for s in streams if s['codec_type']=='video' and not s.get('disposition',{}).get('attached_pic'))
    audio = next(s for s in streams if s['codec_type']=='audio')
    frames = int(v['nb_read_frames'])
    tolerance = max(1/a.fps, Fraction(1,20))
    problems = []
    if (v['width'],v['height'])!=(a.width,a.height): problems.append('dimensions')
    if Fraction(v['avg_frame_rate'])!=a.fps: problems.append('fps')
    if frames!=round(a.seconds*a.fps): problems.append('frame count')
    for s in (v,audio):
        if abs(Fraction(s['duration'])-a.seconds)>tolerance:
            problems.append(s['codec_type']+' duration')
    if abs(Fraction(v['start_time'])-Fraction(audio['start_time']))>tolerance:
        problems.append('stream offset')
    log = run('ffmpeg','-nostdin','-nostats','-xerror','-i',path,
              '-map','0:'+str(v['index']),'-map','0:'+str(audio['index']),
              '-af','silencedetect=n=-50dB:d=0.5,astats=reset=0','-f','null','-').stderr
    peak = float(re.findall(r'Peak level dB: (\S+)',log)[-1])
    quiet = re.findall(r'silence_start: (\S+)',log)
    if not math.isfinite(peak) or peak<=-50: problems.append('silent or inaudible track')
    if peak>=-1: problems.append('sample peak needs headroom')
    print(frames,'frames |',v['duration'],'s | peak',round(peak,2),'dBFS | review quiet spans',len(quiet),quiet[:6])
    if problems: p.error(', '.join(problems))
    print('Technical checks passed. Listening, creative sync and rights require review.')

if __name__=='__main__':
    try: check()
    except (KeyError,ValueError,IndexError,StopIteration,ZeroDivisionError) as e:
        p.error('Missing stream or unsupported metadata '+str(e))
