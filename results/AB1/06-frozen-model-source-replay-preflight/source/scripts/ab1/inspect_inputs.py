import json,os
from pathlib import Path
import hdf5plugin
import h5py
from remote_h5 import open_split
root=Path(__file__).resolve().parents[2];out=Path(os.environ['IEC_AB1_RUN_DIR'])
manifest=json.loads((root/'results/AB1/access/tworoom-split_manifest.json').read_text())
print('MANIFEST',str(manifest)[:1500],flush=True)
result={}
for split in ['train','eval']:
    remote=open_split(split)
    with h5py.File(remote,'r') as f:
        rows={}
        def visit(name,obj):
            if isinstance(obj,h5py.Dataset):rows[name]={'shape':obj.shape,'dtype':str(obj.dtype),'chunks':obj.chunks,'compression':obj.compression}
        f.visititems(visit)
        result[split]={'attrs':{k:str(v) for k,v in f.attrs.items()},'datasets':rows}
        print(split,json.dumps(result[split]),flush=True)
    result[split]['requests']=remote.requests
(out/'input_structure.json').write_text(json.dumps(result,indent=2)+'\n')
