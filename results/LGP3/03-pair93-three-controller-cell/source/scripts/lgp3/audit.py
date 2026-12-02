"""Verify tensor ownership correction leaves an old P1 search bitwise unchanged."""
import hashlib,json,os
from pathlib import Path
import numpy as np
import torch
from pusht_runtime import ROOT,load_model,load_graph,Cost,new_env,info_for,search,CEMSolver
from prior import FrozenPrior,GuidedCEM,solver_for
OUT=Path(os.environ['IEC_LGP3_RUN_DIR'])
freeze=json.loads((ROOT/'research/LGP2/DEPLOYMENT_FREEZE.json').read_text())
for path,digest in freeze['files'].items():assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest,path
model=load_model();graph=load_graph();data=np.load(ROOT/'results/LGP2/06-prospective-source-inputs/pair-23.npz');env=new_env(data['state'][0],data['state'][1]);prior=FrozenPrior(model)
mu,sg,metadata=prior.predict(env.render(),data['pixels'][1]);before_mu=mu.clone();before_sg=sg.clone();modes=[]
for method in ('P0','P1','P2'):
    old=solver_for(Cost(model,graph),method);new=solver_for(Cost(model,graph),method)
    old.set_prior(mu,sg);new.set_prior(mu.clone(),sg.clone())
    a=old.init_action_distrib(1);b=new.init_action_distrib(1)
    assert all(torch.equal(x,y) for x,y in zip(a,b));modes.append(method)
assert GuidedCEM.solve is CEMSolver.solve
cost=Cost(model,graph);solver=solver_for(cost,'P1');solver.set_prior(mu.clone(),sg.clone());search(cost,solver,info_for([env.render()],[],data['pixels'][1]),OUT/'old-P1')
assert torch.equal(mu,before_mu) and torch.equal(sg,before_sg)
original=ROOT/'results/LGP2/07-pair23-three-controller-cell/P1/solve-0'
for name,keys in [('search.npz',('actions','scores','mean','mean_score','rng_state')),('shortlist.npz',('plans','predicted','scores','best','source_indices'))]:
    a=np.load(OUT/'old-P1'/name);b=np.load(original/name)
    for k in keys:assert np.array_equal(a[k],b[k]),(name,k)
pr=np.load(original/'prior.npz');assert np.array_equal(mu.numpy(),pr['initial_mean'])
report=dict(all_checks_passed=True,all_three_initializations_equal=modes,old_P1_all9000_samples_scores_final_mean_shortlist_retention_rng_bitwise_equal=True,original_prior_diagnostic_mu_sigma_immutable=True,true_prior_matches_old_initial_mean=True,source_solve_unchanged=True,frozen_LGP2_artifacts_unchanged=True,model_scoring_sequences=9001,context='Previously inspected LGP2 pair23/P1/solve0; no LGP3 future outcomes accessed')
(OUT/'audit.json').write_text(json.dumps(report,indent=2)+'\n');env.close();print(json.dumps(report,indent=2))
