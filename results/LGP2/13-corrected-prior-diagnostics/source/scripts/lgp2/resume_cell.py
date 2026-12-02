"""Resume pair24 via frozen cell code, preserving interrupted run08 unchanged.

Only orchestration changes: skip completed P0, restore completed P1 query0,
then execute the original body starting at query1. No algorithm changes.
"""
import hashlib
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(os.environ['IEC_LGP2_RUN_DIR'])
source = (ROOT / 'scripts/lgp2/cell.py').read_text()
freeze = json.loads((ROOT / 'research/LGP2/DEPLOYMENT_FREEZE.json').read_text())
assert hashlib.sha256(source.encode()).hexdigest() == freeze['files']['scripts/lgp2/cell.py']

restore = '''
    if method=='P1':
        from pusht_runtime import input_hash
        old=ROOT/'results/LGP2/08-pair24-three-controller-cell/P1/solve-0'
        q=json.loads((old/'diagnostics.json').read_text())
        assert args.pair==24 and q['replan']==0 and q['executed_steps']==25 and not q['success']
        assert input_hash(info_for(frames,actions,goal_image))==q['search']['input_sha256']
        saved=np.load(old/'replays.npz');short=np.load(old/'shortlist.npz');saved_prior=np.load(old/'prior.npz')
        index=json.loads((old/'deployed-index.json').read_text())['index'];assert index==q['deployed_index']==int(short['best'])
        assert np.array_equal(states[0],saved['states'][index,0])
        assert np.array_equal(prior.encode(frames[0]).numpy(),saved_prior['current_latent'])
        assert np.array_equal(prior.encode(goal_image).numpy(),saved_prior['goal_latent'])
        for step,u in enumerate(commands(short['plans'][index])[0]):
            _,_,done,_,_=env.step(u);assert not done
            actions.append(u.copy());frames.append(env.render());states.append(env._get_obs())
            assert np.array_equal(states[-1],saved['states'][index,step+1])
        assert np.array_equal(frames[-1],saved['pixels'][index])
        assert len(actions)==25 and len(frames)==len(states)==26
        prior.goal=torch.from_numpy(saved_prior['goal_latent']).clone()
        rng=np.load(old/'search.npz')['rng_state'];solver.torch_gen.set_state(torch.from_numpy(rng))
        assert np.array_equal(solver.torch_gen.get_state().numpy(),rng)
        destination=base/'solve-0';destination.mkdir()
        hashes={}
        for f in sorted(old.iterdir()):
            assert f.is_file();os.link(f,destination/f.name)
            digest=hashlib.sha256(f.read_bytes()).hexdigest()
            assert hashlib.sha256((destination/f.name).read_bytes()).hexdigest()==digest
            hashes[f.name]=digest
        solves.append(q)
        # Episode-level timing includes the inherited complete query; all lost
        # interrupted computation and reconstruction remain in the phase ledger.
        began-=q['cpu_seconds']
        audit=dict(all_checks_passed=True,pair=24,method='P1',restored_actions=25,
            original_complete_query=str(old.relative_to(ROOT)),inherited_query_cpu_seconds=q['cpu_seconds'],
            initial_information_hash_exact=True,all_saved_physical_states_exact=True,
            terminal_pixels_exact=True,initial_and_goal_prior_encodings_exact=True,
            solver_rng_restored_exactly=True,prior_goal_cache_restored=True,
            source_files_sha256=hashes,history_frames=int(info_for(frames,actions,goal_image)['pixels'].shape[1]),
            next_replan=1,completed_P0_not_reexecuted=True,
            claim='Executed-action reconstruction from reset preserves contact history; frozen subsequent algorithm. Interrupted incomplete query CPU remains charged.')
        (OUT/'resume-verification.json').write_text(json.dumps(audit,indent=2)+'\\n')
        print('RESUME VERIFIED pair24 P1 at25 actions',flush=True)
    for replan in range(len(solves),8):
'''

replacements = [
    ('for method in METHODS:', "assert args.pair==24\nfor method in ('P1','P2'):"),
    ('    for replan in range(8):\n', restore),
]
for before, after in replacements:
    assert source.count(before) == 1
    source = source.replace(before, after, 1)
(OUT / 'executed_resume_cell.py').write_text(source)
(OUT / 'resume-transformation.json').write_text(json.dumps(dict(
    frozen_cell_sha256=freeze['files']['scripts/lgp2/cell.py'],
    executed_source_sha256=hashlib.sha256(source.encode()).hexdigest(),
    changes=[dict(before=a, after=b) for a, b in replacements],
    original_run='08-pair24-three-controller-cell',
    omitted_completed_controller='P0',
    scientific_algorithm_unchanged=True), indent=2)+'\n')
exec(compile(source, str(OUT / 'executed_resume_cell.py'), 'exec'), {'__name__': '__main__'})
