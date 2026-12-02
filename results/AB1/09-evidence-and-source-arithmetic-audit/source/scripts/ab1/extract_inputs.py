"""Original-episode slice and whole-dataset action scaler, no pixel recompression."""
import hashlib,json,os
from pathlib import Path
import h5py,hdf5plugin,numpy as np
from remote_h5 import open_split
root=Path(__file__).resolve().parents[2];out=Path(os.environ['IEC_AB1_RUN_DIR'])
m=json.loads((root/'results/AB1/access/tworoom-split_manifest.json').read_text())
m['eval_source_episodes']=m['test_source_episodes']  # mirror names held-out IDs "test"
assert sorted(m['train_source_episodes']+m['eval_source_episodes'])==list(range(10000))
count=0;total=np.zeros(2);square=np.zeros(2);raw={};evidence={};actions=[]
for split in ['train','eval']:
    remote=open_split(split)
    with h5py.File(remote,'r') as f:
        a=np.asarray(f['action'][:]);finite=np.isfinite(a).all(axis=1);valid=a[finite].astype(np.float64)
        actions.append(valid);count+=len(valid);total+=valid.sum(axis=0);square+=(valid**2).sum(axis=0)
        evidence[split]={'action_rows':len(a),'finite_rows':len(valid),'action_sha256':hashlib.sha256(a.tobytes()).hexdigest(),'dataset_shapes':{k:list(f[k].shape) for k in f.keys()}}
        print('action statistics read',split,len(valid),flush=True)
        if 26 in m[split+'_source_episodes']:
            local=m[split+'_source_episodes'].index(26);offset=int(f['ep_offset'][local]);length=int(f['ep_len'][local]);assert length>75
            selected=slice(offset+50,offset+76)
            for key in ['pixels','action','pos_agent','pos_target','proprio','observation','step_idx','ep_idx']:
                raw[key]=np.asarray(f[key][selected]);print('slice',key,raw[key].shape,flush=True)
            evidence['selected']={'source_episode':26,'local_episode':local,'split':split,'offset':offset,'length':length,'start_step':50,'goal_step':75,'row_start':offset+50,'row_goal':offset+75}
        evidence[split]['range_requests']=remote.requests
mean=total/count;var=square/count-mean**2
from sklearn.preprocessing import StandardScaler
check=StandardScaler().fit(np.concatenate(actions))
assert np.allclose(mean,check.mean_,rtol=1e-12,atol=1e-12)
assert np.allclose(var,check.var_,rtol=1e-10,atol=1e-12)
raw.update(action_mean=mean,action_scale=np.sqrt(var))
np.savez_compressed(out/'inputs.npz',**raw)
evidence['action_scaler']={'finite_count':count,'mean':mean.tolist(),'scale':np.sqrt(var).tolist(),'var':var.tolist(),'fit_domain':'all source episodes reconstructed from disjoint train/eval split; NaN action rows excluded as upstream'}
evidence['inputs_sha256']=hashlib.sha256((out/'inputs.npz').read_bytes()).hexdigest()
(out/'inputs.json').write_text(json.dumps(evidence,indent=2)+'\n')
print(json.dumps(evidence['selected']));print(json.dumps(evidence['action_scaler']))
