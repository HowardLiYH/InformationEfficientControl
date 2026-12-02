#!/usr/bin/env python3
"""Fixed R2B mathematical checks; execute only via the CPU-accounting wrapper."""
import json
import os
from pathlib import Path
import platform
import traceback

if 'IEC_R2B_RUN_DIR' not in os.environ:
    raise SystemExit('Use scripts/run_r2b.py to reserve and account scientific CPU.')
import cvxpy
import numpy as np
import pytest
import scipy
import threadpoolctl
from information_efficient_control.performance import (
    cost_evaluation,known_plant_lqr,output_factors,solve_exact_performance,
    solve_noisy_h2,h2_block,uniform_storage_bound,
)
from information_efficient_control.certificates import noisy_data_matrix,mineig

out=Path(os.environ['IEC_R2B_RUN_DIR']); rows=[]


def record(name,reference,function):
    row={'name':name,'analytic_reference':reference}
    try: row['result']=function()
    except Exception as exc:
        row['result']={'classification':'indeterminate','exception':type(exc).__name__,
                       'message':str(exc),'traceback':traceback.format_exc()}
    rows.append(row)
    (out/'fixtures.json').write_text(json.dumps(rows,indent=2,allow_nan=False)+'\n')


with threadpoolctl.threadpool_limits(limits=1):
    runtime={'python':platform.python_version(),'platform':platform.platform(),
        'numpy':np.__version__,'scipy':scipy.__version__,'cvxpy':cvxpy.__version__,
        'threadpools':threadpoolctl.threadpool_info(),'workers':1,
        'thread_environment':{k:os.environ[k] for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS',
          'MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS')},
        'scope':'Established certificates and deterministic analytic fixtures only; no learner training.',
        'thread_observation_limit':'Apple Accelerate may not be enumerated; environment limits and Clarabel max_threads=1 are configured.'}
    (out/'runtime.json').write_text(json.dumps(runtime,indent=2)+'\n')
    if any(p.get('num_threads',1)>1 for p in runtime['threadpools']):
        raise RuntimeError('Observed thread pool exceeds authorization.')
    def stable_reference():
        return {'K_zero_cost':cost_evaluation([[.9]],[[0]],[[1]],[[1]],[1]),
                'optimal':known_plant_lqr([[.9]],[[1]],[[1]],[[1]],[1]),
                'absolute_threshold':6.,'relative_threshold':.1}
    record('known_plant_stable_but_not_near_optimal','K=0 cost=100/19; DARE root (0.81+sqrt(0.81^2+4))/2.',stable_reference)
    for name,gamma,x0 in [('rank_def_satisfactory',3.,[1]),('rank_def_insufficient',2.5,[1]),
                          ('rank_def_boundary',8/3,[1]),('zero_initial',1.,[0])]:
        record('exact_'+name,'a-b=1/2; only common K=-1; J(x0)=8*x0^2/3.',
            lambda gamma=gamma,x0=x0:solve_exact_performance([[1]],[[.5]],[[-1]],[[1]],[[1]],x0,gamma))
    for name,gamma in [('too_costly',5.),('satisfactory',6.)]:
        record('exact_stable_'+name,'a=.9,b unrestricted; only common K=0; J=100/19.',
            lambda gamma=gamma:solve_exact_performance([[1]],[[.9]],[[0]],[[1]],[[1]],[1],gamma))
    for name,gamma in [('satisfactory',10.),('insufficient',9.)]:
        record('exact_matrix_'+name,'Published Example19 data, educational cost extension S=[[100,4],[4,49]]/11, x0=e1, J=100/11.',
            lambda gamma=gamma:solve_exact_performance([[1,.5],[0,1]],[[.5,-.25],[1,1]],[[-1,-1]],np.eye(2),[[1]],[1,0],gamma))
    for name,gamma in [('satisfactory',1.6),('below_optimum',1.4)]:
        record('exact_identified_'+name,'Contiguous data for a=.9,b=1; known-plant DARE optimum about 1.484.',
            lambda gamma=gamma:solve_exact_performance([[1,.9]],[[.9,1.81]],[[0,1]],[[1]],[[1]],[1],gamma))
    c,d=output_factors([[1]],[[1]])
    for name,budget,eta in [('satisfactory',2.,.2),('insufficient',1.9,.2),
                            ('boundary',100/51,.2),('no_slater_scope',2.,0.)]:
        record('noisy_scalar_'+name,'a in [.5-eta,.5+eta], b unrestricted; K=0, worst cost 1/(1-(.5+eta)^2). eta='+str(eta),
            lambda budget=budget,eta=eta:solve_noisy_h2([[1]],[[.5]],[[0]],np.diag([eta**2,-1]),c,d,budget,fixed_zero_gain=True))
    xm=np.array([[1.,0,1],[0,1,0]]);xp=np.array([[0.,1,0],[1,0,0]]);u=np.array([[1.,0,0]])
    def noisy_matrix(budget=4.,solver='CLARABEL',tolerance=1e-9,max_iterations=200):
        cm,dm=output_factors(np.eye(2),[[1]])
        phi=np.diag([.02**2,.02**2,-1,-1,-1])
        result=solve_noisy_h2(xm,xp,u,phi,cm,dm,budget,solver=solver,tolerance=tolerance,max_iterations=max_iterations)
        result['known_nominal_optimum']=known_plant_lqr([[0,1],[0,0]],[[0],[1]],np.eye(2),[[1]],[1,0])
        if 'K' in result:
            k=np.array(result['K']);s=np.array(result['S_storage'])
            result['nominal_cost']=cost_evaluation(np.array([[0,1],[0,0]])+np.array([[0],[1]])@k,k,np.eye(2),[[1]])
            result['independent_uniform_storage_check']=uniform_storage_bound(xm,xp,u,.02,s,k,np.eye(2),np.array([[1.]]))
        return result
    for name,kw in [('clarabel_1e8',{'tolerance':1e-8}),('clarabel_1e10',{'tolerance':1e-10}),
                    ('scs_1e6',{'solver':'SCS','tolerance':1e-6,'max_iterations':4000}),
                    ('scs_one_iteration',{'solver':'SCS','tolerance':1e-6,'max_iterations':1}),
                    ('below_nominal_optimum',{'budget':2.9})]:
        record('noisy_matrix_'+name,'Same fixed nilpotent two-state trajectory, radius .02; nominal optimal squared H2 cost=3. One-iteration SCS is a status-handling diagnostic.',
               lambda kw=kw:noisy_matrix(**kw))
    def scalar_witness():
        y=np.array([[50/99]]);l=np.array([[0.]])
        n=noisy_data_matrix([[1]],[[.5]],[[0]],np.diag([.04,-1]))
        c,d=output_factors([[1]],[[1]])
        block=h2_block(y,l,.001,3.5,n,c,d)
        return {'S':99/50,'Y':50/99,'L':0,'Z':199/100,'alpha':7/2,'beta':1/1000,
                'LMI_min_eigenvalue':mineig(block),'worst_exact_cost':100/51,
                'uniform_storage_margin':(99/50)*(1-.7**2)-1,
                'cost_budget':2.,'universal_basis':'Exact interval endpoint calculation, not plant sampling.'}
    record('analytic_noisy_scalar_witness','Rational storage and multiplier witness for the whole compatible strip.',scalar_witness)
    record('analytic_noisy_matrix_witness','S=diag(1.1,2.5),K=0; uniform residual lower bound .055, trace S=3.6<4.',
           lambda:uniform_storage_bound(xm,xp,u,.02,np.diag([1.1,2.5]),np.zeros((1,2)),np.eye(2),np.array([[1.]])))
    def regret_example():
        variance=1/300
        policies={}
        for name,k in [('absolute_minimax',-.5),('regret_minimax',-.25)]:
            costs=[1+k*k+(a+k)**2+variance for a in [0.,1.]]
            optima=[1+a*a/2+variance for a in [0.,1.]]
            gaps=[j-v for j,v in zip(costs,optima)]
            policies[name]={'K':k,'plant_costs':costs,'plant_optima':optima,
               'worst_absolute':max(costs),'worst_excess':max(gaps),
               'decoupled_upper_minus_lower':max(costs)-min(optima),
               'absolute_threshold_pass':max(costs)<1.55,'relative_threshold_pass':max(gaps)<=.15,
               'constraints_proven_for_entire_gain_class':'For a in {0,1}, k in [-1,0], |w|<=.1: x1 in [-1.1,1.1] subset [-2,2]; u0 in [-1,0].'}
        return {'H':1,'x0':1.,'Q':1.,'R':1.,'Qf':1.,'w_uniform_support':[-.1,.1],
            'variance':variance,'complete_prior':[{'A':0,'B':1},{'A':1,'B':1}],
            'prior_status':'Compact educational prior, not an asserted physical application or unrestricted data-consistent class.',
            'policies':policies,'verification':'Exact quadratics on the complete two-plant set; no sampling approximation.'}
    record('absolute_vs_relative_finite_horizon','Analytic minimizers -1/2 for max cost and -1/4 for max excess; distinct tests.',regret_example)
    code=pytest.main(['-q',str(Path(__file__).resolve().parents[1]/'tests/test_r2b_performance.py')])
    (out/'test_exit.json').write_text(json.dumps({'pytest_exit_code':int(code),'fixture_count':len(rows)},indent=2)+'\n')
    print(json.dumps({'fixture_count':len(rows),'outcomes':[{'name':r['name'],
      'status':r['result'].get('raw_status'),'classification':r['result'].get('classification'),
      'exception':r['result'].get('exception')} for r in rows]},indent=2))
    raise SystemExit(code)
