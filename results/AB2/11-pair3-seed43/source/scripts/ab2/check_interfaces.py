"""Independent action arithmetic, PETS recurrence, and all source-slice gates."""
import ast
import hashlib
import json
import os
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import torch
from scipy import stats
from runtime import ROOT, MEAN, SCALE, LOW, HIGH, inverse, normalize, effective, bounded_cem, new_env, load_model, transform

OUT=Path(os.environ['IEC_AB2_RUN_DIR'])
report={'threads':torch.get_num_threads(),'interop_threads':torch.get_num_interop_threads()}
rng=np.random.RandomState(417)
u=rng.normal(size=(300,5,10)).astype(np.float32)
t=torch.from_numpy(u.reshape(-1,2))
mu=torch.from_numpy(MEAN);sigma=torch.from_numpy(SCALE)
raw=((t.double()*sigma).float().double()+mu).float()
eff=(((raw.clamp(-1,1).double()-mu).float().double())/sigma).float()
assert np.array_equal(raw.numpy().reshape(u.shape),inverse(u))
assert np.array_equal(eff.numpy().reshape(u.shape),effective(u))
report.update(source_inverse_matches_independent_torch=True, effective_matches_independent_torch=True,
              normalized_lower=LOW.tolist(), normalized_upper=HIGH.tolist())
endpoints=np.stack([LOW,HIGH]).astype(np.float32)
report['normalized_endpoint_physical_rounding']=inverse(endpoints).tolist()
assert np.allclose(inverse(endpoints),[[-1,-1],[1,1]],atol=1e-6,rtol=0)
# Five consecutive distinct actions, same contiguous source packing and unpacking.
sequence=np.arange(50,dtype=np.float32).reshape(25,2)
assert np.array_equal(sequence.reshape(5,10).reshape(25,2),sequence)
report['action_block_order_verified']=True

# Execute exact source NumPy obtain_solution, avoiding TensorFlow-only imports.
source=ROOT/'references/AB1/pets_cem.py'
tree=ast.parse(source.read_text())
cls=next(n for n in tree.body if isinstance(n,ast.ClassDef))
method=next(n for n in cls.body if isinstance(n,ast.FunctionDef) and n.name=='obtain_solution')
ns={'np':np,'stats':stats}
exec(compile(ast.Module(body=[method],type_ignores=[]),str(source),'exec'),ns)
lower,upper=np.tile(LOW,25),np.tile(HIGH,25)
target=np.linspace(-.5,.5,50)
record1=[];record2=[]
def cost1(x):record1.append(x.copy());return ((x-target)**2).sum(axis=1)
def cost2(x):record2.append(x.copy());return ((x-target)**2).sum(axis=1)
obj=SimpleNamespace(tf_compatible=False,lb=lower,ub=upper,max_iters=30,epsilon=-1,
                    popsize=300,sol_dim=50,cost_function=cost1,num_elites=30,alpha=.25)
np.random.seed(42)
ref=ns['obtain_solution'](obj,np.zeros(50),np.ones(50))
our=bounded_cem(cost2,np.random.RandomState(42),lower,upper)
assert np.array_equal(ref,our)
assert len(record1)==len(record2)==30
assert all(np.array_equal(a,b) for a,b in zip(record1,record2))
assert all(np.all(a>=lower) and np.all(a<=upper) for a in record2)
report['pets_exact_recurrence_agreement']=True
report['pets_original_source_sha256']=hashlib.sha256(source.read_bytes()).hexdigest()
np.savez_compressed(OUT/'arithmetic-fixtures.npz', normalized=u,raw=inverse(u),effective=effective(u),pets_returned=our)

model=load_model()
fidelity=[]
with torch.inference_mode():
    for pair in range(5):
        path=ROOT/f'results/AB2/01-source-pairs/pair-{pair}.npz'
        data=np.load(path)
        env=new_env(data['pos_agent'][0],data['pos_agent'][-1])
        states=[env.agent_position.numpy().copy()];frames=[env.render()]
        for action in data['action'][:-1]:
            env.step(action);states.append(env.agent_position.numpy().copy());frames.append(env.render())
        states,frames=np.asarray(states),np.asarray(frames)
        image_difference=np.abs(frames.astype(np.int16)-data['pixels'].astype(np.int16))
        row={'pair':pair,'state_max_error':float(np.abs(states-data['pos_agent']).max()),
             'pixel_max_error':int(image_difference.max()),'pixel_mae':float(image_difference.mean()),
             'input_sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
        np.savez_compressed(OUT/f'pair-{pair}-replay.npz',states=states,frames=frames)
        fidelity.append(row)
        report['fidelity']=fidelity
        (OUT/'checks.json').write_text(json.dumps(report,indent=2)+'\n')
        assert row['state_max_error']<=1e-5
        assert row['pixel_max_error']<=1
        both=np.concatenate([data['pixels'][[0,-1]],frames[[0,-1]]])
        z=model.encode({'pixels':transform(both)[:,None]})['emb'][:,0].numpy()
        row['source_render_latent_norms']=np.linalg.norm(z[:2]-z[2:],axis=1).tolist()
        print('Fidelity',row,flush=True)
report['all_checks_passed']=True
(OUT/'checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
