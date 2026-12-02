"""Official artifact/tensor/interface inspection on an already-seen context only."""
import ast,hashlib,importlib,importlib.util,json,os,pickletools,sys,time,zipfile
from pathlib import Path
import numpy as np
import torch
from pusht_runtime import ROOT,load_model,encode,MEAN,SCALE
from pusht_model import transform
OUT=Path(os.environ['IEC_LGP2_RUN_DIR']);SRC=ROOT/'references/LGP2/prism';CACHE=ROOT/'cache/LGP2/prism'
def load_source(name):
    spec=importlib.util.spec_from_file_location(name,SRC/(name+'.py'));m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m);return m
head_module=load_source('prior_head');load_source('jepa');load_source('module')
checkpoint=torch.load(CACHE/'prior_head_pusht.pt',map_location='cpu',weights_only=True)
meta={k:v for k,v in checkpoint.items() if k!='state_dict'}
(OUT/'prior-metadata.json').write_text(json.dumps(meta,indent=2)+'\n');cfg=checkpoint['config'];print('PRIOR METADATA',json.dumps(meta),flush=True)
allowed=[];global_names=[]
with zipfile.ZipFile(CACHE/'lewm_object.ckpt') as z:
    pk=z.read(next(x for x in z.namelist() if x.endswith('/data.pkl')))
    for op,arg,_ in pickletools.genops(pk):
        if op.name!='GLOBAL':continue
        module,name=arg.split(' ');assert module in ('jepa','module','__builtin__','collections') or module.startswith(('torch','transformers.models.vit','transformers.activations'))
        item=getattr(importlib.import_module('builtins' if module=='__builtin__' else module),name);allowed.append(item);global_names.append(arg)
with torch.serialization.safe_globals(allowed):foreign=torch.load(CACHE/'lewm_object.ckpt',map_location='cpu',weights_only=True)
serialized_training=foreign.training;foreign.eval().requires_grad_(False)
model=load_model();a=model.state_dict();b=foreign.state_dict();assert set(a)==set(b)
mismatch=[k for k in a if not torch.equal(a[k],b[k])];assert not mismatch,mismatch
head=head_module.PriorHead(**cfg).eval().requires_grad_(False);head.load_state_dict(checkpoint['state_dict'],strict=True)
assert cfg['H']==5 and cfg['A_block']==5 and cfg['A_raw']==2 and cfg['sigma_floor']==.05
old=np.load(ROOT/'results/LGP1/05-prospective-source-inputs/pair-21.npz');images=old['pixels'];assert images.shape==(2,224,224,3)
normal=torch.from_numpy(images).permute(0,3,1,2).float()/255
normal=(normal-torch.tensor([.485,.456,.406])[None,:,None,None])/torch.tensor([.229,.224,.225])[None,:,None,None]
existing=transform(images);preprocess_error=float(abs(normal-existing).max())
# torchvision scales uint8 by multiplying 1/255, while the published prior
# explicitly divides by255. Check both implementations, preserving the distinction.
old_reference=torch.from_numpy(images).permute(0,3,1,2).float()*(1/255)
old_reference=(old_reference-torch.tensor([.485,.456,.406])[None,:,None,None])/torch.tensor([.229,.224,.225])[None,:,None,None]
assert torch.equal(existing,old_reference)
policy=ast.parse((SRC/'prism_head_policy.py').read_text());policy_cls=next(n for n in policy.body if isinstance(n,ast.ClassDef));normalize_fn=next(n for n in policy_cls.body if isinstance(n,ast.FunctionDef) and n.name=='_normalize_pixels')
from types import SimpleNamespace
ns={'np':np,'torch':torch};exec(compile(ast.fix_missing_locations(ast.Module(body=[normalize_fn],type_ignores=[])),'source_normalization','exec'),ns)
dummy=SimpleNamespace(device='cpu',_im_mean=torch.tensor([.485,.456,.406])[None,None,:,None,None],_im_std=torch.tensor([.229,.224,.225])[None,None,:,None,None])
source_normal=ns['_normalize_pixels'](dummy,images[None])[0]
assert torch.equal(source_normal,normal)
with torch.inference_mode():
    z=model.projector(model.encoder(normal,interpolate_pos_encoding=True).last_hidden_state[:,0]).numpy();direct=foreign.projector(foreign.encoder(normal,interpolate_pos_encoding=True).last_hidden_state[:,0]).numpy()
    err=float(np.max(abs(z-direct)));print('ENCODER_DIFFERENCE',err,'PREPROCESS_DIFFERENCE',preprocess_error,'SERIALIZED_TRAINING',serialized_training,flush=True);assert err<1e-5
    began=time.process_time();mu,sg=head(torch.from_numpy(z[:1]),torch.from_numpy(z[1:]));elapsed=time.process_time()-began
assert mu.shape==(1,5,5,2) and sg.shape==mu.shape and torch.isfinite(mu).all() and torch.isfinite(sg).all() and (sg>=.05).all()
prior_mean=np.asarray(checkpoint['scaler_mean']);prior_scale=np.asarray(checkpoint['scaler_scale']);mean_diff=float(abs(prior_mean-MEAN).max());scale_diff=float(abs(prior_scale-SCALE).max())
assert np.allclose(prior_mean,MEAN,rtol=0,atol=1e-8) and np.allclose(prior_scale,SCALE,rtol=0,atol=1e-8),(prior_mean,MEAN,prior_scale,SCALE)
np.savez_compressed(OUT/'old-context-prior.npz',z=z,mu=mu.numpy(),sigma=sg.numpy(),prior_scaler_mean=prior_mean,prior_scaler_scale=prior_scale,current_scaler_mean=MEAN,current_scaler_scale=SCALE)
metadata=np.load(ROOT/'results/DAC1/02-prospective-source-inputs/metadata.npz')
report=dict(all_checks_passed=True,state_tensor_count=len(a),encoder_tensor_count=sum(k.startswith('encoder.') for k in a),projector_tensor_count=sum(k.startswith('projector.') for k in a),all_state_tensors_bitwise_identical=True,encoder_max_abs_difference=err,source_prior_preprocessing_bitwise_verified=True,current_world_model_preprocessing_unchanged=True,prior_vs_world_model_normalization_max_difference=preprocess_error,preprocess_difference_explanation='source divides by255;torchvision multiplies by1/255;prior uses source arithmetic separately',scaler_mean_max_difference=mean_diff,scaler_scale_max_difference=scale_diff,prior_config=cfg,parameter_count=sum(v.numel() for v in head.parameters()),prior_inference_cpu=elapsed,prior_output_shape=list(mu.shape),sigma_range=[float(sg.min()),float(sg.max())],checkpoint_globals=global_names,prior_metadata_keys=list(meta),dataset_metadata_keys=list(metadata.files),source_recipe_train_episode_range=[0,16817],source_recipe_validation_episode_range=[16817,18685],training_goals='episode-end images per paper/model card/source;25-action windows;variable goal offset at least25',artifact_training_membership_manifest=False,artifact_goal_mode_field_present='goal_mode' in meta,training_recipe_caveat='artifact history has6 epochs and early-stop args; released source has15-epoch loop; seed/membership/goal_mode absent from artifact',new_evaluation_context_used=False,world_model_replaced=False)
report['serialized_model_training_flag']=serialized_training;report['reference_model_explicit_eval']=True
(OUT/'compatibility.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
