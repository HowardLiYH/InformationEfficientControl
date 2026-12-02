"""Import unchanged selected upstream modules without unrelated environments/trainers."""
import ast,importlib,importlib.util,json,sys,types
from pathlib import Path
import torch
ROOT=Path(__file__).resolve().parents[2]

def setup():
    for suffix in ['', '.wm','.wm.lewm','.planning','.planning.solver','.envs','.envs.two_room']:
        name='stable_worldmodel'+suffix
        m=types.ModuleType(name);m.__path__=[str(ROOT/'cache/AB1/swm'/name.replace('.','/'))];sys.modules[name]=m
    import stable_worldmodel
    stable_worldmodel.utils=importlib.import_module('stable_worldmodel.utils')

def load_model():
    # Execute the exact installed vit_hf function AST, avoiding optional training imports.
    from transformers import ViTConfig,ViTModel
    from loguru import logger
    p=ROOT/'cache/AB1/deps/stable_pretraining/backbone/utils.py'
    function=next(n for n in ast.parse(p.read_text()).body if isinstance(n,ast.FunctionDef) and n.name=='vit_hf')
    ns={'nn':torch.nn,'_TRANSFORMERS_AVAILABLE':True,'ViTConfig':ViTConfig,'ViTModel':ViTModel,'logging':logger}
    exec(compile(ast.Module(body=[function],type_ignores=[]),str(p),'exec'),ns)
    from stable_worldmodel.wm.lewm.lewm import LeWM
    from stable_worldmodel.wm.lewm import module
    from functools import partial
    cfg=json.loads((ROOT/'cache/AB1/tworoom-official/config.json').read_text())
    def kwargs(d):return {k:v for k,v in d.items() if not k.startswith('_')}
    encoder=ns['vit_hf'](**kwargs(cfg['encoder']))
    parts={}
    for name in ['predictor','action_encoder','projector','pred_proj']:
        c=cfg[name];kw=kwargs(c)
        if 'norm_fn' in kw:kw['norm_fn']=partial(torch.nn.BatchNorm1d)
        cls=getattr(module,c['_target_'].split('.')[-1]);parts[name]=cls(**kw)
    model=LeWM(encoder=encoder,**parts)
    state=torch.load(ROOT/'cache/AB1/tworoom-official/weights.pt',map_location='cpu',weights_only=True)
    model.load_state_dict(state,strict=True)
    return model.eval().requires_grad_(False)

def transform(images):
    from torchvision.transforms import v2
    fn=v2.Compose([v2.ToImage(),v2.ToDtype(torch.float32,scale=True),v2.Normalize(mean=[.485,.456,.406],std=[.229,.224,.225]),v2.Resize(224)])
    return fn(torch.as_tensor(images).permute(0,3,1,2))
