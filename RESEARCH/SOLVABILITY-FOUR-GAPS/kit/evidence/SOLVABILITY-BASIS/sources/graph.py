from pathlib import Path as P
import io,sys,json,csv
r=P(__file__).resolve().parent
def rows(f):return list(csv.DictReader((r/f).open(encoding='utf-8-sig')))
x=rows('stress/audit.csv');y=rows('priorpc/comparisons.csv')
assert len(x)==len(y)==215
src={f:rows(f) for f in ('pc/inventory.csv','atlas/recovery.csv','later.csv')}
assert sum(map(len,src.values()))==len(y)
seen=set();ids=set()
b=io.StringIO(); w=csv.writer(b)
w.writerow(['source_id','reconstruction','attack_record','prior_record','native_requirements','correspondence','upstream_status','hypothesis_to_test','governing_evidence'])
for j,(a,q) in enumerate(zip(x,y),1):
 f=q['input']; i=int(q['input_record'])
 assert (f,i) not in seen
 seen.add((f,i))
 s=src[f][i-1]
 tag=s['id'] if 'id' in s else s['claim'] if 'claim' in s else s['number']+'/'+s['variant']
 assert tag==a['id'] and tag.replace(' ','_')==q['key'] and tag not in ids,(tag,a['id'],q['key'])
 ids.add(tag)
 assert a['challenge'] and a['scope_outcome'] and q['comparison_and_limit']
 if 'id' in s:
  scope=s['dependencies']; role=s['recovery_role']; status=s['status']; loc=s['locator']
 elif 'claim' in s:
  scope=s['dependencies'];role=s['role'];status=s['mathematical'];loc=s['proof']
 else:
  scope=s['argument_and_dependencies'];role={'D':'direct in corresponding finite semantics','X':'extension with stated extra hypotheses','C':'recovered counterexample'}[s['role']]
  status='as scoped in named edition'; loc=s['proof']
 w.writerow([tag,f+' record '+str(i),'stress/audit.csv '+str(j),'priorpc/comparisons.csv '+str(j),scope,role,status,a['test_focus'],loc])
p=r/'dependency-edges.csv'
if '--check' in sys.argv:assert p.read_bytes()==b.getvalue().encode()
else:p.write_bytes(b.getvalue().encode())
print('Joined',len(seen),'source units with distinct reconstruction, adverse and antecedent records')
