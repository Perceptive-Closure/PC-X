"""Single-use opening, separate predictions, physical replay and post-opening audit."""
from datetime import datetime, timezone
from pathlib import Path
from hashlib import sha256
import json, subprocess, sys, tempfile

ROOT=Path(__file__).resolve().parent
RESULT=ROOT/'results'


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat(timespec='microseconds')


def log(event, **details):
    with (RESULT/'history.jsonl').open('a',encoding='utf8',newline='\n') as f:
        f.write(json.dumps(dict(utc=now(),event=event,**details),sort_keys=True)+'\n')


def put(path,data):
    with path.open('xb') as f:
        f.write(data)


def run(folder, *args):
    r=subprocess.run([sys.executable,'-B','-X','utf8',*args],cwd=ROOT/folder,capture_output=True)
    if r.returncode:
        raise RuntimeError((args, r.stdout[-600:],r.stderr[-1400:]))
    return r.stdout


def manifest():
    entries=['QUESTION.md','CUSTODY.md','EXTRA-CONTROL.md','extra.json','draw.py','execute.py',
             'primary/TRACE-CONTRACT.md','primary/PROTOCOL.md']
    for role in ('primary','independent'):
        entries.extend(f.relative_to(ROOT).as_posix() for f in sorted((ROOT/role).rglob('*.py')))
    for role, name, pin in [
            ('primary','PROGRAM-LOCK.json','3a41c3d011113122ae76fb577bcf78e947e88993419b63a9f767fe0febec92fe'),
            ('independent','LOCK.json','6b985361bc5b61eeea96a1312487c615a6a9ac54b4e6ef898535b83ab610416f')]:
        lock=ROOT/role/name
        if digest(lock)!=pin:
            raise RuntimeError('Worker lock replaced')
        entries.append(role+'/'+name)
        source=json.loads(lock.read_bytes())
        for p,h in {**source['files'],**source.get('public',{})}.items():
            if digest(ROOT/role/p)!=h:
                raise RuntimeError('Changed '+p)
            entries.append(role+'/'+p)
    return {path:digest(ROOT/path) for path in entries}


def validate():
    data=json.loads((RESULT/'LOCK.json').read_bytes())
    for name,expected in data['files'].items():
        if digest(ROOT/name)!=expected:
            raise RuntimeError('Lock mismatch '+name)


def freeze():
    RESULT.mkdir(exist_ok=True)
    for path in ['primary/x28.py','independent/forecast.py','independent/replay.py']:
        if not (ROOT/path).is_file():
            raise RuntimeError('Executable missing '+path)
    if any(RESULT.iterdir()):
        raise RuntimeError('Requires unopened directory')
    data={'utc':now(),'files':manifest(),'python':sys.version}
    put(RESULT/'LOCK.json',(json.dumps(data,indent=2,sort_keys=True)+'\n').encode())
    log('implementation-lock',sha256=digest(RESULT/'LOCK.json'))
    validate()


def forecast(cases, directory, tracking):
    for role,program in [('primary',['x28.py','forecast']),('independent',['forecast.py'])]:
        path=directory/(role+'.json')
        run(role,*program,cases,path)
        if tracking:
            log('forecast',role=role,sha256=digest(path),cohort=directory.name)
    expected=len(json.loads(cases.read_bytes()))*48
    for role in ['primary','independent']:
        data=json.loads((directory/(role+'.json')).read_bytes())
        ids={(r['id'],r['arm'],r['model']) for r in data}
        if len(data)!=expected or len(ids)!=expected:
            raise ValueError('Incomplete forecast: '+role)


def physical(cases, directory, tracking):
    actual=directory/'native.json'
    if tracking:
        validate()
        log('begin-native',cohort=directory.name)
    msg=run('primary','x28.py','native',cases,actual)
    print(msg.decode('utf8')[-680:],flush=True)
    if tracking:
        log('native',cohort=directory.name,sha256=digest(actual),trace=digest(directory/'native.trace.jsonl'))


def compare(cases,directory,tracking):
    checked=directory/'checked.json'
    msg=run('independent','replay.py',cases,directory/'independent.json',directory/'primary.json',
            directory/'native.json',directory/'native.trace.jsonl',checked)
    print(msg.decode('utf8')[-650:],flush=True)
    if tracking:
        log('independent-review',cohort=directory.name,sha256=digest(checked))
    actual=json.loads((directory/'native.json').read_bytes())
    for name in ('primary','independent'):
        predicted=json.loads((directory/(name+'.json')).read_bytes())
        if len(predicted)!=len(actual) or any(a!=b for a,b in zip(predicted,actual)):
            raise ValueError('Forecast mismatch '+name)


def open_once():
    validate()
    log('draw-start')
    put(RESULT/'cases.json',run('.','draw.py','open'))
    log('drawn',commitment=(RESULT/'seed.sha256').read_text().strip(),sha256=digest(RESULT/'cases.json'))
    for cohort,cases in [('enrolled',RESULT/'cases.json'),('extra',ROOT/'extra.json')]:
        d=RESULT/cohort
        d.mkdir()
        forecast(cases,d,True)
        physical(cases,d,True)
        compare(cases,d,True)
    log('closed')


def replay(native):
    validate()
    if json.loads(run('.','draw.py'))!=json.loads((RESULT/'cases.json').read_bytes()):
        raise ValueError('Case hash mismatch')
    for cohort,cases in [('enrolled',RESULT/'cases.json'),('extra',ROOT/'extra.json')]:
        with tempfile.TemporaryDirectory(prefix='x28-recheck-') as tmp:
            d=Path(tmp)
            forecast(cases,d,False)
            for name in ('primary.json','independent.json'):
                if json.loads((d/name).read_bytes())!=json.loads((RESULT/cohort/name).read_bytes()):
                    raise ValueError('Prediction changed: '+name)
            if native:
                physical(cases,d,False)
            else:
                for name in ('native.json','native.trace.jsonl'):
                    put(d/name,(RESULT/cohort/name).read_bytes())
            compare(cases,d,False)
            print(cohort, 'rechecked')


if __name__=='__main__':
    actions={'freeze':freeze,'open-once':open_once,'audit':lambda:replay(False),'rerun':lambda:replay(True)}
    actions[sys.argv[1]]()
