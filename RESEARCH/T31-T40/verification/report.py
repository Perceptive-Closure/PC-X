"""Cross-check report, queue, claim register and local navigational links at close."""
import csv
import json
import re
from pathlib import Path
from replay import ROOT, audit, require


def read(p):
    return (ROOT/p).read_text('utf8')


def main():
    audit(True)
    labels = [f'T{i}' for i in range(31,41)] + [f'X{i}' for i in range(18,29)]
    table = read('FINAL-REPORT.md').split('## Decisions')[-1].strip().splitlines()
    data = [row for row in table if row.startswith('|')][2:]
    require(len(data)==len(labels),'final row count')
    for tag, line in zip(labels,data):
        require(line.startswith('| ['+tag+'](') and line.count('|')==7,tag+' final columns')
        require(all(part.strip() for part in line.split('|')[1:-1]),tag+' empty cell')
    claims=list(csv.DictReader(read('CLAIMS.csv').splitlines()))
    names={c['claim'] for c in claims}
    require(len(names)==len(claims),'unique claims')
    require(all(t+'.v0' in names for t in labels[:10]),'question versions')
    for c in claims:
        require(all(c.values()) and (ROOT/c['decision']).is_file(),c['claim'])
    assignments=json.loads(read('QUEUE.json'))
    ledger=read('AGENTS-LEDGER.md')
    files=set()
    for task in assignments:
        key=task['job_id']
        owner=task['owner']
        require(owner in ledger, 'unlisted worker '+owner)
        require(files.isdisjoint(task['artifacts']), 'duplicate artifact owner '+key)
        files.update(task['artifacts'])
        targets=task.get('reviewed_files',{})
        n=key[-2:]
        if key.startswith(('break_','prior_','check_')):
            require('theorems/T'+n+'/prove/PROOF.md' in targets,'missing proof target '+key)
        if key.startswith('check_'):
            require('theorems/T'+n+'/break/ATTACK.md' in targets,'missing attack target '+key)
        if key.startswith('replay_'):
            protocol='experiments/EXP-X'+n+'/primary/PROTOCOL.md'
            require(protocol in targets or protocol in task['dependencies'],'missing protocol '+key)
    links=0
    for p in ROOT.rglob('*.md'):
        for target in re.findall(r'\]\(([^()\s]+)\)',read(p)):
            if target.startswith(('https:','http:','mailto:','#')):
                continue
            require((p.parent/target.split('#')[0]).exists(),(p.relative_to(ROOT),target))
            links+=1
    print('Verified',len(data),'decisions,',len(names),'claims,',len(files),
          'assigned artifacts and',links,'local link destinations.')


if __name__=='__main__':
    main()
