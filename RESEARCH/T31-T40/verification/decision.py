"""Record an explicit parent decision after adjudication, without changing worker submissions."""
from pathlib import Path
import json,sys
from queue import ROOT,digest,write,record

def decision(label,jobs,objections):
    directory='theorems/'+label if label.startswith('T') else 'experiments/EXP-'+label
    refs=(['DISPOSITION.md'] if label.startswith('T') else ['REPRODUCE.md','LIMITATIONS.md'])
    targets={directory+'/'+p:digest(ROOT/directory/p) for p in refs}
    selected=[j for j in jobs if j['job_id'].endswith('_'+label.lower())]
    assert len(selected)==(4 if label.startswith('T') else 2)
    for j in selected:
        assert j['status']=='returned'
        assert (ROOT/j['result_path']).is_file()
        for f,h in {**j['artifacts'],**j.get('reviewed_files',{})}.items():
            assert digest(ROOT/f)==h,f
    for j in selected:
        j.update(status='adjudicated',decision_record=targets,unresolved_objections=objections,
                 next_action='Reopen on a changed premise, target digest or new counterexample.')
        record(j,'parent decision',' • '.join(f'{p} {h}' for p,h in targets.items())+
               (' • '+', '.join(objections) if objections else ''))
    write(jobs)

if __name__=='__main__':
    jobs=json.loads((ROOT/'QUEUE.json').read_bytes())
    decision(sys.argv[1],jobs,sys.argv[2:])
