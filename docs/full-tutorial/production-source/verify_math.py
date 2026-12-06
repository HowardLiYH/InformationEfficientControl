"""Small independent arithmetic checks; reads saved tables, runs no research code."""
from pathlib import Path
import math,csv,json,hashlib,ast,itertools
ROOT=Path(__file__).resolve().parent; (ROOT/'audit').mkdir(exist_ok=True);SRC=Path(__file__).resolve().parents[3];D=SRC/'research/FinalStudy';checks=[]
def check(name,condition,detail=None):
 assert condition,(name,detail)
 checks.append(dict(name=name,passed=True,detail=detail))
def close(a,b,tol=1e-10):return abs(a-b)<tol
check('four-coordinate position discrepancy',math.sqrt(3**2+4**2)==5)
wrap=lambda a,b:abs((a-b+math.pi)%(2*math.pi)-math.pi)
check('wrapped 179 versus minus 179 degrees',close(wrap(math.radians(179),math.radians(-179)),math.radians(2)))
check('native example margin',max(5/20,math.radians(10)/(math.pi/9))==.5)
check('native boundary remains strict',not (max(5/20,1)<1))
check('task clocks',200-50==150 and 200-50-25==125)
check('latent norm versus square',math.hypot(3,4)==5 and 3**2+4**2==25)
check('graph attachment example',min(1+6+2,2+4+1)==7)
check('native action dimensions',5*10==25*2)
mean=sum([-1,0,2])/3;ss=sum((x-mean)**2 for x in [-1,0,2]);sd=math.sqrt(ss/2)
check('elite mean',close(mean,1/3));check('elite squared deviations',close(ss,14/3));check('sample standard deviation',close(sd,math.sqrt(7/3)))
check('CEM query scores and latent transitions',30*300+1==9001 and 9001*5==45005)
check('Bernoulli expectation',close(1*.3+0*.7,.3))
check('prefix absorption decomposition',1+(1-1)*.2==1 and 0+(1-0)*.2==.2)
check('illustrative finite-pool regret',close(max(.2,.8)-.2,.6))
check('identical paired differences',all(x-x==0 for x in [0,1]))
coin=list(itertools.product([0,1],repeat=2));check('maximum selection optimism toy',sum(max(v) for v in coin)/4==.75)
check('zero-hit exact interval formula',close((1-(1-.025**(1/16)))**16,.025))
check('zero-hit endpoint rounding',round(1-.025**(1/16),4)==.2059)
check('difference interval',close(.4-.5,-.1) and close(.8-.2,.6))
check('family error budget',close(.05/(2*20),.00125))
check('two-epsilon illustration',close(2*.05,.1))
ctx=list(csv.DictReader((D/'contexts.csv').open()));active=[r for r in ctx if r['role']=='evaluation' and r['status']=='active'];absorbed=[r for r in ctx if r['role']=='evaluation' and r['status']=='absorbed']
check('evaluation denominators',len(active)==20 and len(absorbed)==4)
check('prefix and choice counts',sum(int(r['unique']) for r in active)==69 and sum(r['selected']=='U' for r in active)==16)
check('fresh total hits',sum(int(r['chosen_hits']) for r in active)==55 and sum(int(r['reference_hits']) for r in active)==34)
changed={r['source']:int(r['chosen_hits'])-int(r['reference_hits']) for r in active if r['selected']!='U'}
check('four source net differences',changed=={'10422':10,'12224':7,'12529':-1,'13660':5})
check('active-cohort effect',close(sum(changed.values())/(20*16),.065625))
check('scheduled-cohort effect',close(21/384,.0546875))
summary=json.loads((D/'summary.json').read_text())
check('assessment effect agrees with locked summary',close(summary['roles']['evaluation']['delta'],21/320))
def exact(k,n,alpha):
 def inv(lower):
  lo,hi=0.,1.
  for _ in range(75):
   p=(lo+hi)/2
   indices=range(k,n+1) if lower else range(k+1)
   tail=sum(math.comb(n,j)*p**j*(1-p)**(n-j) for j in indices)
   if (tail<alpha/2) if lower else (tail>alpha/2):lo=p
   else:hi=p
  return (lo+hi)/2
 return (inv(True) if k else 0.,inv(False) if k<n else 1.)
bounds=[]
for r in active:
 if r['selected']=='U':bounds.append((0.,0.));continue
 a,b=exact(int(r['chosen_hits']),16,.05/40);c,d=exact(int(r['reference_hits']),16,.05/40)
 bounds.append((a-d,b-c))
ci=[sum(x[j] for x in bounds)/20 for j in range(2)]
check('finite-cohort interval independently inverted',all(close(a,b) for a,b in zip(ci,summary['roles']['evaluation']['fresh_ci'])),ci)
check('interval crosses zero',ci[0]<0<ci[1])
timing=[r for r in csv.DictReader((D/'fresh_hit_timing.csv').open()) if r['role']=='evaluation']
check('prefix versus suffix hits',tuple(sum(int(r[k]) for r in timing) for k in ['chosen_during_prefix','chosen_after_replan','reference_during_prefix','reference_after_replan'])==(32,23,16,18))
check('broad reference counts',(summary['arms']['U']['hits'],summary['arms']['G']['hits'],summary['arms']['G']['sources'])==(48,77,120))
check('broad point effect',close(summary['arms']['G']['delta'],29/240))
check('control counts',all(summary['arms'][k]['hits']==v for k,v in {'E':3,'J':4,'H50':8,'H75':4,'H75-transition':9,'r5-full':9,'r5-capped':5}.items()))
check('linear projection counterexample',0+1==1 and 0-1==-1)
engine=(SRC/'scripts/continuation_study/engine.py').read_text();runtime=(SRC/'scripts/dac1/pusht_runtime.py').read_text();ngc=(SRC/'scripts/dac1/verify.py').read_text()
check('code: unbiased elite standard deviation','next_std=elite.std(1)' in engine)
check('code: guided mean and unit spread','std=torch.ones_like(mean)' in engine and 'mean=mu[:,:blocks].detach().clone()' in engine)
check('code: returned candidate retention',"s['final']['score']<=s['top'][0]['score']" in engine)
check('code: matching action transformations','effective(a)' in runtime and 'np.clip(inverse(a),-1,1)' in runtime)
check('code: native joint strict threshold','(pos<20)&(angle<np.pi/9)' in ngc)
check('code: NGC local radii and four attachments','zi[14]' in ngc and 'zi[:4]' in ngc and 'gi[:4]' in ngc)
script=ROOT/'source/iec.py';ast.parse(script.read_text())
hashes=[dict(path=str(p.relative_to(SRC)),sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in [script,D/'methods.tex',D/'paper.tex',D/'contexts.csv',D/'summary.json',D/'fresh_hit_timing.csv',SRC/'scripts/continuation_study/engine.py',SRC/'scripts/dac1/pusht_runtime.py']]
report=dict(source_commit='f15020048f5c7cea8de3d09df001a6875c7d7e4f',checks=checks,files=hashes,new_experiments=False,scope='Tutorial arithmetic, locked table values and source contract checks; not a new experimental replication or novelty review.')
(ROOT/'audit/mathematics-verification.json').write_text(json.dumps(report,indent=2)+'\n')
print('PASS',len(checks),'mathematics, saved-result and source-contract checks')
