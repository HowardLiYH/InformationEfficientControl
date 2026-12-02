"""AB2 evaluator and attributed PETS bounded-CEM adaptation; no training."""
import json
import shutil
import time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import torch
from scipy import stats
from sklearn.preprocessing import StandardScaler
from model_runtime import ROOT, setup, load_model, transform

torch.set_num_threads(1)
torch.set_num_interop_threads(1)
torch.manual_seed(42)
setup()
from gymnasium.spaces import Box
from stable_worldmodel.envs.two_room.env import TwoRoomEnv
from stable_worldmodel.planning.solver.cem import CEMSolver
from stable_worldmodel.planning.evaluator import ShootingCostEvaluator
from stable_worldmodel.planning.objective import GoalMSE

_data = np.load(ROOT/'results/AB1/05-mapped-source-input-extraction/inputs.npz')
MEAN, SCALE = _data['action_mean'], _data['action_scale']
SCALER = StandardScaler()
SCALER.mean_, SCALER.scale_, SCALER.var_ = MEAN, SCALE, SCALE**2
SCALER.n_features_in_ = 2
LOW, HIGH = (-1-MEAN)/SCALE, (1-MEAN)/SCALE


def inverse(actions):
    a = np.asarray(actions, dtype=np.float32)
    return SCALER.inverse_transform(a.reshape(-1, 2).copy()).reshape(a.shape)


def normalize(actions):
    a = np.asarray(actions, dtype=np.float32)
    return SCALER.transform(a.reshape(-1, 2).copy()).reshape(a.shape)


def effective(actions):
    return normalize(np.clip(inverse(actions), -1, 1))


def saturation(actions):
    raw = inverse(actions)
    excess = np.maximum(np.abs(raw)-1, 0)
    dims = tuple(range(1, raw.ndim))
    return {'count': (excess > 0).sum(axis=dims),
            'count_above_1e6_tolerance': (excess > 1e-6).sum(axis=dims),
            'max_excess': excess.max(axis=dims),
            'mean_excess': excess.mean(axis=dims)}


def info_for(image, goal):
    return {'pixels': transform(image[None])[:, None],
            'goal': transform(goal[None])[:, None], 'action': torch.zeros(1, 1, 10)}


def expand(info, n):
    return {k: v[:, None].expand(1, n, *v.shape[1:]).clone() for k,v in info.items()}


def new_env(start, goal):
    env = TwoRoomEnv()
    env.reset(seed=42)
    env._set_state(start.copy())
    env._set_goal_state(goal.copy())
    return env


class AuditedCost(ShootingCostEvaluator):
    def __init__(self, model, mode):
        super().__init__(model, GoalMSE())
        self.mode, self.directory, self.iteration = mode, None, 0
        self.first = None
        self.sample_min = float('inf')

    def begin(self, directory):
        self.directory = Path(directory)
        self.directory.mkdir(exist_ok=False)
        self.iteration, self.first, self.sample_min = 0, None, float('inf')

    def get_cost(self, info, actions):
        proposed = actions.detach().cpu().numpy().copy()
        supplied = actions if self.mode == 'B0' else torch.from_numpy(effective(proposed))
        score = super().get_cost(info, supplied)
        if self.directory is not None:
            terminal = info['predicted_emb'][0, :, -1].detach().cpu().numpy()
            if self.iteration == 0:
                self.first = (proposed[0, :3].copy(), terminal[:3].copy(), score[0, :3].numpy().copy())
            sat = saturation(proposed[0])
            np.savez_compressed(self.directory/f'iteration-{self.iteration:02d}.npz',
                                actions=proposed[0], scores=score[0].numpy(), **sat)
            self.sample_min = min(self.sample_min, float(score.min()))
            self.iteration += 1
        return score


def bounded_cem(cost, rng, lower, upper, init_mean=None, init_var=None):
    """PETS NumPy obtain_solution recurrence, epsilon=-1, dedicated MT19937 RNG.

    See references/AB1/pets_cem.py lines119–137. The model adapter handles
    float32 input; sampling/elite updates retain NumPy source precision.
    """
    mean = np.zeros_like(lower) if init_mean is None else init_mean.copy()
    var = np.ones_like(lower) if init_var is None else init_var.copy()
    X = stats.truncnorm(-2, 2, loc=np.zeros_like(mean), scale=np.ones_like(mean))
    for _ in range(30):
        lb_dist, ub_dist = mean-lower, upper-mean
        constrained_var = np.minimum(np.minimum((lb_dist/2)**2, (ub_dist/2)**2), var)
        samples = X.rvs(size=[300, len(mean)], random_state=rng)*np.sqrt(constrained_var)+mean
        values = cost(samples)
        elites = samples[np.argsort(values)][:30]
        new_mean, new_var = np.mean(elites, axis=0), np.var(elites, axis=0)
        mean, var = .25*mean+.75*new_mean, .25*var+.75*new_var
    return mean


def make_solver(cost, seed):
    solver = CEMSolver(cost, batch_size=1, num_samples=300, var_scale=1., n_steps=30, topk=30, device='cpu', seed=seed)
    solver.configure(action_space=Box(-1., 1., shape=(1, 2), dtype=np.float32), n_envs=1,
                     config=SimpleNamespace(horizon=5, action_block=5))
    return solver


@torch.inference_mode()
def solve(model, mode, seed, image, goal, directory, solver=None, rng=None):
    assert shutil.disk_usage(ROOT).free >= 5*1024**3, 'Storage reserve'
    cost = solver.cost if solver is not None else AuditedCost(model, mode)
    cost.begin(directory)
    info = info_for(image, goal)
    start_cpu, start_wall = time.process_time(), time.monotonic()
    if mode == 'B2':
        expanded = expand(info, 300)
        def evaluate(samples):
            actions = torch.from_numpy(samples.astype(np.float32).reshape(1, 300, 5, 10))
            return cost.get_cost(expanded, actions)[0].numpy()
        answer = bounded_cem(evaluate, rng, np.tile(LOW, 25), np.tile(HIGH, 25)).astype(np.float32).reshape(5, 10)
    else:
        answer = solver(info)['actions'][0].numpy()
    cpu, wall = time.process_time()-start_cpu, time.monotonic()-start_wall
    assert cost.iteration == 30
    cost.directory = None
    ctx = expand(info, 1)
    score = float(cost.get_cost(ctx, torch.from_numpy(answer[None, None]))[0,0])
    prediction = ctx['predicted_emb'][0,0,-1].numpy().copy()
    result = {'mode':mode, 'seed':seed, 'solve_cpu_seconds':cpu, 'solve_wall_seconds':wall,
              'predicted_score':score, 'sampled_minimum_score':cost.sample_min,
              'signed_return_minus_sample_min':score-cost.sample_min,
              'optimization_residual':max(0.,score-cost.sample_min), 'samples':9000,
              'saturation':{k:float(v[0]) for k,v in saturation(answer[None]).items()}}
    directory = Path(directory)
    np.savez_compressed(directory/'returned.npz', actions=answer, raw_commands=inverse(answer),
                        effective_model_actions=effective(answer), predicted_terminal=prediction, predicted_score=score,
                        first_actions=cost.first[0], first_predicted=cost.first[1], first_scores=cost.first[2],
                        observation=image, goal_image=goal)
    (directory/'solve.json').write_text(json.dumps(result,indent=2)+'\n')
    return answer, result, cost.first


@torch.inference_mode()
def diagnostic(model, start, goal, image, goal_image, plans, directory, labels):
    directory = Path(directory)
    directory.mkdir(exist_ok=False)
    n = len(plans)
    raw = inverse(plans).reshape(n,25,2)
    states, frames, success = [], [], []
    for actions in raw:
        env = new_env(start,goal)
        trajectory = [env.agent_position.numpy().copy()]
        flags = []
        for action in actions:
            _,_,done,_,_ = env.step(action)
            trajectory.append(env.agent_position.numpy().copy())
            flags.append(bool(done))
        states.append(trajectory);frames.append(env.render());success.append(flags)
    states, frames, success = np.asarray(states), np.asarray(frames), np.asarray(success)
    actual = model.encode({'pixels':transform(frames)[:,None]})['emb'][:,0].numpy()
    goal_latent = model.encode({'pixels':transform(goal_image[None])[:,None]})['emb'][0,0].numpy()
    actual_scores = ((actual-goal_latent)**2).sum(axis=1)
    predictions, scores = {}, {}
    for key,mode in [('raw','B0'),('effective','B1')]:
        evaluator = AuditedCost(model,mode)
        ctx = expand(info_for(image,goal_image),n)
        scores[key] = evaluator.get_cost(ctx,torch.from_numpy(plans[None].astype(np.float32)))[0].numpy()
        predictions[key] = ctx['predicted_emb'][0,:,-1].numpy().copy()
    distances = np.linalg.norm(states[:,-1]-goal,axis=1)
    np.savez_compressed(directory/'data.npz', plans=plans, raw_commands=raw, effective_actions=np.clip(raw,-1,1),
                        states=states, terminal_frames=frames, success_flags=success, actual_latents=actual,
                        goal_latent=goal_latent, actual_scores=actual_scores, distances=distances,
                        raw_predictions=predictions['raw'], effective_predictions=predictions['effective'],
                        raw_scores=scores['raw'], effective_scores=scores['effective'], initial_image=image, goal_image=goal_image)
    rows=[]
    sat=saturation(plans)
    for i,label in enumerate(labels):
        rows.append({'label':label,'distance_px':float(distances[i]),'terminal_success':bool(success[i,-1]),
                     'any_step_success':bool(success[i].any()),'first_success_step':int(np.argmax(success[i])+1) if success[i].any() else None,
                     'actual_score':float(actual_scores[i]), 'raw_score':float(scores['raw'][i]),'effective_score':float(scores['effective'][i]),
                     'raw_latent_error':float(np.linalg.norm(predictions['raw'][i]-actual[i])),
                     'effective_latent_error':float(np.linalg.norm(predictions['effective'][i]-actual[i])),
                     'saturation':{k:float(v[i]) for k,v in sat.items()}})
    (directory/'rows.json').write_text(json.dumps(rows,indent=2)+'\n')
    return rows
