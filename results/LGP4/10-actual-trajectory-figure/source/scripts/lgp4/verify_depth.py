"""Independent source-native and stored-bank audit of depth diagnostics."""
import ast,json,os
from pathlib import Path
from types import SimpleNamespace
import numpy as np
ROOT=Path(__file__).resolve().parents[2];OUT=Path(os.environ['IEC_LGP4_RUN_DIR']);source=next((ROOT/'results/LGP4').glob('*/depth-diagnostics.json'));report=json.loads(source.read_text());checks=[];count=0
mod=ast.parse((ROOT/'references/DAC1/runtime/stable_worldmodel/envs/pusht/env.py').read_text());cls=next(n for n in mod.body if isinstance(n,ast.ClassDef) and n.name=='PushT');fn=next(n for n in cls.body if isinstance(n,ast.FunctionDef) and n.name=='eval_state');ns={'np':np};exec(compile(ast.Module(body=[fn],type_ignores=[]),'source_native','exec'),ns);dummy=SimpleNamespace(shapes=['T'],variation_space={'block':{'shape':SimpleNamespace(value=0)}},shape_symmetry_angles={})
for context in report['contexts']:
 d=source.parent/f'pair-{context["pair"]}';rep=np.load(d/'replays.npz');diag=np.load(d/'diagnostics.npz');frozen=json.loads((d/'selected-records-before-replay.json').read_text())
 for i,row in enumerate(context['rows']):
  b=np.load(ROOT/row['source']/'search.npz');label=row['label']
  if '-depth' in label:
   n=row['depth']*300;a=b['actions'].reshape(-1,5,10)[:n];s=b['scores'].ravel()[:n];mean=b['actions'][15,0] if row['depth']==15 else b['mean'];ms=b['scores'][15,0] if row['depth']==15 else b['mean_score']
  else:
   st=int(label[-1]);lo,hi=(0,4500) if st==0 else (4500,8999);a=b['actions'][lo:hi];s=b['scores'][lo:hi];mean=b['means'][st];ms=b['mean_scores'][st]
  j=int(np.argmin(s));best=mean if ms<=s[j] else a[j];assert np.array_equal(best,diag['plans'][i]);assert row['predicted_ngc']==min(float(ms),float(s[j]))==frozen['predicted'][i]
  flags=np.array([ns['eval_state'](dummy,rep['goal_state'],s)[0] for s in rep['states'][i]]);count+=len(flags);assert np.array_equal(flags,diag['native_margin'][i]<1);assert row['native_hit']==bool(flags.any());assert row['terminal']==diag['native_margin'][i,-1] and row['minimum']==diag['native_margin'][i].min()
  checks.append(dict(pair=context['pair'],label=label,passed=True))
assert len(checks)==24 and report['total_forward_physical_steps']==600
out=dict(all_checks_passed=True,selected_candidates_from_frozen_banks_exact=True,source_native_states_checked=count,diagnostic_replays=len(checks),new_controller_runs=0,checks=checks)
(OUT/'depth-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
