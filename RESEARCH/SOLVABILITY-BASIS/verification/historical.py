import os, sys, subprocess, pathlib, tempfile
r=pathlib.Path(__file__).resolve().parents[1]
def history():
    t=r.parent/'T31-T40'
    for p,cmd in [(t,'verification/replay.py --finished --lean --historical'),(r,'kit/pcx_cost_check.py')]:
        with tempfile.TemporaryDirectory(dir=r,prefix='tmp') as tmp:
            out=subprocess.run([sys.executable,'-B','-X','utf8',*cmd.split()],cwd=p,env=dict(os.environ,TEMP=tmp,TMP=tmp,TMPDIR=tmp,PYTHONNOUSERSITE='1'),capture_output=True,text=True,encoding='utf8',timeout=1800)
            print(out.stdout, end='',flush=True)
            if out.stderr: print(out.stderr)
            out.check_returncode()
            if p==t: assert out.stdout.splitlines()==(p/'verification/logs/closed-suite.log').read_text().splitlines()
            else: assert all(w in out.stdout for w in ['585','719','37,248','372','All comparisons passed.'])
if __name__=='__main__': history()
