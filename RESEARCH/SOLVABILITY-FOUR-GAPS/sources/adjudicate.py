"""Join historical rows to the four role reports and preserve adverse readings."""
import csv
from pathlib import Path as P
R=P(__file__).resolve().parents[1]
B=R.parent/'SOLVABILITY-BASIS/results'
def rows(f):
 with (R/f).open(encoding='utf-8-sig',newline='') as a:return list(csv.DictReader(a,delimiter='|' if str(f).endswith('psv') else ','))
def write(f,data):
 with (R/f).open('w',encoding='utf8',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
ranges=[
(14,'G1 definitions and supported intervention semantics. Retain public policy convention.'),
(23,'G1 freeze and identification tests. No counterfactual inference from unrestricted traces.'),
(26,'G1 earlier transport and quotient claims. Use amended versions only.'),
(45,'G1/G2 erasure and mask tests with carrier, proper-tree and observation restrictions.'),
(54,'G1 repaired finite carrier and strategy transport with public conditions.'),
(62,'Historical application or field data only. No new measurement or mathematical premise.'),
(68,'G1 intervention and public transport. Use the amended common-map version.'),
(89,'G1/G2 information, joint support and routing stress. Use stated finite assumptions only.'),
(99,'G3 acquisition comparison only. Statistical validity is a separate obligation.'),
(110,'G1/G2 uniform action versus separate choices. Keep dynamic state.'),
(134,'G1/G3 representation, computational cost and evidence stress. No free circuit, calibration or confidence.'),
(144,'G2 common choices, conditional support, joint prices and acquisition timing. Preserve coupling.'),
(147,'G2/G3 common-policy and finite checking examples. Carry all worlds.'),
(151,'G2/G3 probability and simultaneous coverage require the designated laws.'),
(156,'G2 strategic timing and refusal under specified order and opponents only.'),
(163,'G2/G3 simultaneous operational checks. Keep distinct invoice and error measures.'),
(171,'G2/G3 law-specific extension only. Hard safety and expectations differ.'),
(175,'G2 persistent adversary memory and the generalization scope clarification.'),
(183,'G2/G3 unified examples. Do not transfer constants or convert law-specific guarantees to hard control.'),
(187,'G1/G2 public histories, permissions and effects before restriction.'),
(193,'G2/G3 acquisition order, prelude, setup and scoring tests only.'),
(196,'G2 harm, monitoring and suffix compatibility at handoff.'),
(200,'G3 recurrence and progress. E5 uses only the hard finite reset subcase.'),
(205,'G2 protected parties, common policy and actual prefix exposure.'),
(207,'G2 monotonicity stress. No unrestricted positive hitting reduction.'),
(215,'G4 timing comparison. External receipt prices proved separately in G4.md.')]
notes={'U006':'Use V6. Discard identity-refinement wording.',
'U024':'Withhold unqualified original. Use U053, U054 and U066–068.',
'U025':'Condition on valid public transport.',
'U026':'Use U046-R for four representatives. See N23 for extras.',
'U046':'U046-R repairs fresh shorthand. Archived P01 stands.',
'U096':'V96 uses infimum for free probes and unboundedly many opponents. Attainment needs proof.',
'U178':'Use sections/unified.tex for matched parameters. See VERIFY and U191.',
'U191':'Use T34 UTILITY-PROOF with matched-endpoint constraints.',
'U197':'Informed response after action and pulse rank argument in VERIFY. Separate from E5.',
'U210':'Stored answers per v1.1. V210 illustrates coordinate prices 2/2, 3/4, 3/4.',
'FBunit':'Binary tuple construction only. Discard one-hot extension.',
'FBcolor':'One empty menu at null finite demand. Require every menu selectable.',
'FAU':'One weight per support and original supremum rule.',
'N04':'Unattained infimum at cap. No objection when attained.',
'N14':'Use three oriented pairs and one late receipt per VERIFY.',
'N23':'Keep spare opposite donors. U046-R excludes them.',
'N24':'Also erase the dependent domain to hide incidence.'}
u=rows('sources/recovery.csv')
for i,x in enumerate(u,1):x['campaign']=next(t for n,t in ranges if i<=n)
for x in rows(B/'decisions.psv'):
 k=x['ID']
 u.append(dict(id='F'+k,source=k,status=x['decision'],premises=x['domain'],claim=x['scope or reason'],locator='SOLVABILITY-BASIS/results/decisions.psv '+k,dependencies=' | '.join(x[v] for v in ['proof','attack','verification','priority']),argument=x['proof'],stress=x['attack'],boundary=x['scope or reason'],precedent=x['priority'],scope=x['verification'],test='Recheck domain and adverse examples',use='Basis comparison',campaign=('G1 translation' if k.startswith('D') else 'G3 access' if k.startswith('A') else 'G4 receipts' if k.startswith('B') else 'G2 composition')+' under the stated assumptions only.'))
for x in rows(B/'failures.csv'):
 u.append(dict(id=x['id'],source=x['target'],status='failure register',premises='See native record',claim=x['target'],locator='SOLVABILITY-BASIS/results/failures.csv '+x['id'],dependencies=x['source'],argument=x['disposition'],stress=x['adverse witness'],boundary=x['disposition'],precedent='see PRIOR',scope='listed witness only',test=x['target'],use='regression',campaign='Retain adverse test. '+x['disposition']))
assert len(u)==len({x['id'] for x in u})==271
byid={x['id']:x for x in u}
for group in ('PC','T','L','B'):
 ids=[t['id'] for t in rows('locks/inherit-'+group+'.csv')]
 for key,folder,tail in [('PROVE','proof',''),('ATTACK','attack',''),('comparison','attack','-lines'),('VERIFY','verify',''),('PRIOR','prior','')]:
  data=rows(folder+'/'+group+tail+'.csv')
  assert [v['id'] for v in data]==ids
  for v in data:byid[v['id']][key]=v['report']
for x in u:
 x['parent_ruling']=notes.get(x['id'],'Keep source status subject to VERIFY and the narrower of the stated scope and comparison. No blanket import.')
 x['priority_ruling']='No priority awarded. '+x['PRIOR']
write('sources/MATRIX.csv',u)
print('Joined and checked',len(u),'records')
