import json,os
from pathlib import Path
import h5py,hdf5plugin
from remote_h5 import open_split
out=Path(os.environ['IEC_AB1_RUN_DIR']);r={}
remote=open_split('train')
with h5py.File(remote,'r') as f:
    keys=list(f.keys());print('KEYS',keys[:35],len(keys),flush=True)
    r['root_keys']=keys
    r['attrs']={k:str(v) for k,v in f.attrs.items()}
    for k in keys[:3]:
        obj=f[k]
        if isinstance(obj,h5py.Dataset):r[k]={'shape':obj.shape,'dtype':str(obj.dtype),'chunks':obj.chunks}
        else:r[k]={'keys':list(obj.keys())[:35]}
    print(json.dumps(r),flush=True)
(out/'selected_structure.json').write_text(json.dumps(r,indent=2)+'\n')
