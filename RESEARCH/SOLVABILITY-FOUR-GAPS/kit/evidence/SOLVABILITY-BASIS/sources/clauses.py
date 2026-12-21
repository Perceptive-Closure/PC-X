"""Fine source locators. Read each block in its cited version and inherited scope."""
import re,csv,sys,io
from pathlib import Path as P
out=P(__file__).resolve().parent
d=out.parents[1]/'T31-T40'
cs={r['claim']:r for r in csv.DictReader((out/'later.csv').open(encoding='utf8'))}
targets={
31:{7:'v0',61:'v1'},32:{5:'v0',66:'info',85:'v0'},33:{5:'v0',15:'v1'},34:{3:'v0',6:'v1',28:'B'},35:{5:'v0',8:'transfer',27:'N1'},36:{5:'v0',31:'P4',43:'P5'},37:{3:'v0',7:'v1'},38:{5:'v0',28:'dose',41:'measurement'},39:{5:'v0',15:'v1'},40:{5:'v0',55:'R2',79:'R1',95:'F',103:'G',122:'R3',142:'v0'}}
extra={'ROUND-PROOF':'R4','ROUND-CAPS':'R4.6','UTILITY-PROOF':'U1.1','ANCHOR-PROOF':'R2','RESET-PROOF':'R','RECEIPT-PROOF':'R1'}
b=io.StringIO()
w=csv.writer(b)
w.writerow(['locator','range_end','claim_group','source_opening','group_premises','step_or_boundary','governing_qualifications','proof_scope'])
n=0
for i,t in targets.items():
 root=d/f'theorems/T{i}'
 for p in [root/'prove/PROOF.md',*[root/(name+'.md') for name in extra if (root/(name+'.md')).exists()]]:
  lines=p.read_text(encoding='utf8').splitlines()
  cuts=[j for j,l in enumerate(lines,1) if re.match(r'^(?:## |### |\*\*[\w]|[A-K]\d+\.)',l)] or [1]
  for j,end in zip(cuts,cuts[1:]+[len(lines)+1]):
   key=extra.get(p.stem) or t[max([a for a in t if a<=j],default=min(t))]
   if i==35 and 'I1.' in lines[j-1]:key='v0'
   if i==35 and re.match(r'^\*\*I[23]',lines[j-1]):key='transfer'
   if i==35 and j>=27 and 'N1.' not in lines[j-1]:key='transfer'
   if i==34 and 'A1 ' in lines[j-1]:key='v0'
   if i==34 and re.match(r'^\*\*A[234]',lines[j-1]):key='v1'
   r=cs[f'T{i}.'+key]
   scope='Scope map only, compare H7/H8 separately' if i==40 and p.stem=='PROOF' and j>=142 else 'See claim and amendments. Section group, not an additional theorem.'
   w.writerow([p.relative_to(d).as_posix()+'#L'+str(j),end-1,r['claim'],lines[j-1][:135],r['dependencies'],r['step'],r['qualifications'],scope])
   n+=1
path=out/'clause-index.csv'
if '--check' in sys.argv:assert path.read_bytes()==b.getvalue().encode()
else:path.write_bytes(b.getvalue().encode())
print('Located',n,'blocks')
