"""Offline, isolated earlier packages from the original Git objects."""
import io,tarfile,tempfile,sys,os,subprocess,hashlib,re,json,time
from pathlib import Path as P
root=P(__file__).resolve().parents[1]
repo=root.parents[1]
pins=json.loads((repo/'THEORY-RECONSTRUCTION/SOURCE-PINS.json').read_text())['experiments']
def run():
 for k,oid in pins.items():
  if k=='X14' or ('--two' in sys.argv and k!='X02'):continue
  path='EXPERIMENTS/EXP-'+k
  files=subprocess.check_output(['git','-c','core.autocrlf=false','archive',oid,path],cwd=repo)
  with tempfile.TemporaryDirectory(prefix='fg-') as tmp:
   with tarfile.open(fileobj=io.BytesIO(files)) as t:t.extractall(tmp,filter='data')
   d=P(tmp)/path
   if '--scan' in sys.argv:
    for p in sorted(d.rglob('*.py')):
     for i,l in enumerate(p.read_text('utf-8-sig').splitlines()):
      if re.search(r'(^\s*(import|from) (socket|requests|urllib|http)|subprocess\.|os\.(popen|system)|\.unlink\(|shutil\.rmtree)',l):
       print(k,p.name,i+1,l.strip()[:94])
    continue
   if '--repair' in sys.argv and k not in ('X02','X04','X05','X06','X11'):continue
   (d/'scratch').mkdir(exist_ok=True)
   (P(tmp)/'scratch').mkdir(exist_ok=True)
   def materialize(x,dest):
    blob=subprocess.check_output(['git','-c','core.autocrlf='+('true' if k=='X02' else 'false'),'archive',pins[x],'EXPERIMENTS/EXP-'+x],cwd=repo)
    with tarfile.open(fileobj=io.BytesIO(blob)) as t:t.extractall(dest,filter='data')
   if k=='X02':materialize('X01',P(tmp)/'scratch'/'x01')
   if k=='X06':
    for x in list(pins)[:5]:materialize(x,d/'scratch'/'deps'/x)
   extra={}
   if k in ('X04','X05'):
    extra['GIT_DIR']=subprocess.check_output(['git','rev-parse','--absolute-git-dir'],cwd=repo).decode().strip()
    extra['GIT_WORK_TREE']=str(tmp)
   out=P(os.getenv('FG_LOGS',str(root/'logs')))/(k+'-final.txt')
   commands=[['-m','unittest','discover','-s','tests','-v']]
   commands+=dict(X02=[['run.py','--check','--details','../../scratch/detail.json']],X01=[['-m','src.run','--check']],X03=[['run.py','--check']],X04=[['run.py','--check']],X05=[['run.py','--check','--out','../../scratch/FG']],X08=[['src/x08.py','exact','--output','redo.json']],X09=[['src/x09.py','exact','--output','redo.json']],X10=[['src/x10.py','replay']],X11=[['src/x11.py','replay','--out-dir','scratch/replay']],X13=[['src/x13.py','replay']]).get(k,[])
   with out.open('w',encoding='utf8') as f:
    print(oid,hashlib.sha256(files).hexdigest(),file=f)
    for cmd in commands:
     print(cmd,file=f,flush=True)
     try:r=subprocess.run([sys.executable,'-B','-X','utf8',*cmd],cwd=d,env=dict(os.environ,PYTHONNOUSERSITE='1',PYTHONDONTWRITEBYTECODE='1',**extra),capture_output=True,timeout=135)
     except subprocess.TimeoutExpired:print(k,'timeout',cmd);print('TIME LIMIT',file=f);continue
     print((r.stdout+r.stderr).decode('utf8',errors='replace'),file=f)
     print(k,cmd,r.returncode,flush=True);print('exit',r.returncode,file=f,flush=True)
if __name__=='__main__':run()
