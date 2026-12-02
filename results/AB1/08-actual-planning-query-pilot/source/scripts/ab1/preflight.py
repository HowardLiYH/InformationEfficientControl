import hashlib,importlib.metadata,json,os,platform,time
from pathlib import Path
import numpy as np,torch
from model_runtime import setup,load_model,transform,ROOT
torch.set_num_threads(1);torch.set_num_interop_threads(1);torch.manual_seed(42)
setup()
from stable_worldmodel.envs.two_room.env import TwoRoomEnv
out=Path(os.environ['IEC_AB1_RUN_DIR']);source=ROOT/'results/AB1/05-mapped-source-input-extraction/inputs.npz'
data=np.load(source);start=data['pos_agent'][0];goal=data['pos_agent'][-1]
env=TwoRoomEnv();env.reset(seed=42);env._set_state(start);env._set_goal_state(goal)
initial=env.render();errors=[];frames=[initial];states=[env.agent_position.numpy().copy()]
for action in data['action'][:-1]:
    env.step(action);frames.append(env.render());states.append(env.agent_position.numpy().copy())
states=np.stack(states);frames=np.stack(frames)
diff=frames.astype(np.float64)-data['pixels'].astype(np.float64)
result={'python':platform.python_version(),'platform':platform.platform(),'torch_threads':torch.get_num_threads(),'interop_threads':torch.get_num_interop_threads(),'source_input_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'source_replay_max_position_error':float(np.max(np.abs(states-data['pos_agent']))),'source_replay_pixel_mae':float(np.abs(diff).mean()),'source_replay_pixel_max':float(np.abs(diff).max()),'source_replay_pixels_identical':bool(np.array_equal(frames,data['pixels'])),'initial_position':start.tolist(),'goal_position':goal.tolist(),'goal_offset':25}
result['versions']={n:importlib.metadata.version(n) for n in ['torch','torchvision','numpy','transformers','stable-pretraining','gymnasium','einops','h5py']}
np.savez_compressed(out/'source_replay.npz',frames=frames,states=states)
(out/'preflight.json').write_text(json.dumps(result,indent=2)+'\n')
print('INPUT_FIDELITY',json.dumps(result),flush=True)
# Prospective fidelity gate: numerical state roundoff only; no JPEG substitute.
assert result['source_replay_max_position_error']<=1e-5,'Source simulator trajectory mismatch'
assert result['source_replay_pixel_max']<=1,'Beyond one output-quantization level; stop'
t=time.process_time();model=load_model();result['load_cpu_seconds']=time.process_time()-t
pixels=transform(data['pixels'][[0,-1]])
with torch.inference_mode():
    t=time.process_time();z=model.encode({'pixels':pixels[:,None]})['emb'][:,0];result['two_frame_encode_cpu']=time.process_time()-t
    separate=torch.cat([model.encode({'pixels':pixels[i:i+1,None]})['emb'][:,0] for i in range(2)])
    result['batch_single_latent_max_difference']=float(torch.max(torch.abs(z-separate)))
    assert torch.allclose(z,separate,atol=1e-4,rtol=1e-5)
    rendered=model.encode({'pixels':transform(frames[[0,-1]])[:,None]})['emb'][:,0]
    result['source_vs_cpu_render_latent_norms']=torch.linalg.vector_norm(z-rendered,dim=-1).tolist()
    result['source_vs_cpu_render_latent_max_difference']=float(torch.max(torch.abs(z-rendered)))
    assert torch.isfinite(rendered).all()
    a=torch.zeros(1,300,5,10)
    info={'pixels':pixels[0:1,None,None].expand(1,300,1,3,224,224),'emb':z[0:1,None,None].expand(1,300,1,192)}
    t=time.process_time();pred=model.rollout(info,a)['predicted_emb'];result['one_300_candidate_rollout_cpu']=time.process_time()-t
    result['predicted_shape']=list(pred.shape);result['parameters']=sum(p.numel() for p in model.parameters())
np.savez_compressed(out/'latent_preflight.npz',z=z.numpy(),separate=separate.numpy(),zero_action_pred=pred[0,0].numpy())
(out/'preflight.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
