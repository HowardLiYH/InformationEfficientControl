#!/usr/bin/env python3
"""Fixed, small mathematical fixtures. Run ONLY through run_r2a.py."""
import json
import os
from pathlib import Path
import platform
import sys
import traceback

if 'IEC_R2A_RUN_DIR' not in os.environ:
    raise SystemExit('Use scripts/run_r2a.py to reserve and account scientific CPU.')

import cvxpy
import numpy as np
import pytest
import scipy
import threadpoolctl
from information_efficient_control.certificates import (
    norm_bound, right_inverse_audit, solve_exact_lmi, solve_noisy_lmi, noisy_data_matrix, pi_audit,
)

out = Path(os.environ['IEC_R2A_RUN_DIR'])
rows = []


def record(name, description, function):
    row = {'name': name, 'reference': description}
    try:
        row['result'] = function()
    except Exception as exc:
        row['result'] = {'classification': 'indeterminate', 'exception': type(exc).__name__,
                         'message': str(exc), 'traceback': traceback.format_exc()}
    rows.append(row)
    (out/'fixtures.json').write_text(json.dumps(rows,indent=2,allow_nan=False)+'\n')


with threadpoolctl.threadpool_limits(limits=1):
    runtime = {'python': platform.python_version(), 'platform': platform.platform(),
               'numpy': np.__version__, 'scipy': scipy.__version__, 'cvxpy': cvxpy.__version__,
               'installed_solvers': cvxpy.installed_solvers(),
               'threadpools': threadpoolctl.threadpool_info(),
               'thread_environment': {k: os.environ[k] for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS',
                    'MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS')},
               'workers': 1, 'sampling': 'No compatible-plant sampling used as evidence.',
               'thread_observation_limit': 'threadpoolctl may not expose Apple Accelerate; environment limits are additionally set before imports. Clarabel explicitly max_threads=1.'}
    (out/'runtime.json').write_text(json.dumps(runtime,indent=2)+'\n')
    if any(p.get('num_threads',1) > 1 for p in runtime['threadpools']):
        raise RuntimeError('Observed numerical thread pool exceeds authorization.')
    record('exact_scalar_right_inverse', 'Infinite line a-b=1/2; K=-1,F=1/2.',
           lambda: right_inverse_audit([[1]],[[.5]],[[-1]],[[1]]))
    xm=np.array([[1,.5],[0,1.]])
    xp=np.array([[.5,-.25],[1,1.]])
    u=np.array([[-1.,-1.]])
    record('published_example19_right_inverse', 'Data Informativity Example 19: rho=sqrt(3)/2.',
           lambda: right_inverse_audit(xm,xp,u,[[1,-.5],[0,1]]))
    record('published_example19_lmi', 'Established Thm17 recovers a rank-deficient informative certificate.',
           lambda: solve_exact_lmi(xm,xp,u))
    record('moore_penrose_unstable', 'Moore-Penrose right inverse F=516/305 > 1.',
           lambda: right_inverse_audit([[1,1.2]],[[1.2,2.44]],[[0,1]],np.linalg.pinv([[1,1.2]])))
    record('alternative_right_inverse_stable', 'G=[61/25,-6/5],F=0,K=-6/5.',
           lambda: right_inverse_audit([[1,1.2]],[[1.2,2.44]],[[0,1]],[[2.44],[-1.2]]))
    for name, value in [('unstable',1.2),('boundary',1.)]:
        record('exact_'+name, 'Contains uncontrollable plant a='+str(value)+',b=0; no strict certificate.',
               lambda value=value: solve_exact_lmi([[1]],[[value]],[[0]]))
    record('exact_zero_data', 'Unrestricted class includes a=2,b=0; no stabilizer.',
           lambda: solve_exact_lmi([[0]],[[0]],[[0]]))
    for name, eta in [('stable',.2),('zero_noise',0.),('boundary',.5),('unstable',.6)]:
        record('noisy_scalar_'+name, 'a in [0.5-eta,0.5+eta], b arbitrary; only K=0, stable iff eta<0.5. eta='+str(eta),
               lambda eta=eta: solve_noisy_lmi([[1]],[[.5]],[[0]],np.diag([eta**2,-1.]),fixed_zero_gain=True))
    xm=np.array([[1.,0,1],[0,1,0]])
    xp=np.array([[0.,1,0],[1,0,0]])
    u=np.array([[1.,0,0]])
    def matrix_case(tolerance=1e-9,solver='CLARABEL',max_iterations=200,radius=.02,singular=False,coordinate=None):
        transform=np.eye(2) if coordinate is None else coordinate
        ph11=np.diag([radius**2,0 if singular else radius**2])
        phi=np.zeros((5,5)); phi[:2,:2]=transform@ph11@transform.T; phi[2:,2:]=-np.eye(3)
        metadata={'coordinate_transform':transform.tolist(),
                  'nominal_data_condition':float(np.linalg.cond(np.vstack((transform@xm,u)))),
                  'input_Pi_checks':{'Phi':pi_audit(phi,2),
                      'N':pi_audit(noisy_data_matrix(transform@xm,transform@xp,u,phi),2)}}
        try:
            result=solve_noisy_lmi(transform@xm,transform@xp,u,phi,solver=solver,tolerance=tolerance,max_iterations=max_iterations)
        except ValueError as exc:
            result={'classification':'indeterminate','raw_status':None,'solver_invoked':False,
                    'exception':type(exc).__name__,'message':str(exc)}
        result.update(metadata)
        result['analytic_K_zero_bound']=norm_bound(xm,xp,u,radius,np.diag([2.,1.]),np.zeros((1,2)))
        if 'K' in result:
            inv=np.linalg.inv(transform)
            # Back-transform dual P and gain before applying the independent physical-coordinate bound.
            result['recovered_gain_bound']=norm_bound(xm,xp,u,radius,
                inv@np.array(result['P'])@inv.T,np.array(result['K'])@transform)
        return result
    for name,kwargs in [
        ('matrix_clarabel_1e8',{'tolerance':1e-8}),
        ('matrix_clarabel_1e10',{'tolerance':1e-10}),
        ('matrix_scs_1e6',{'tolerance':1e-6,'solver':'SCS','max_iterations':3000}),
        ('matrix_scs_one_iteration',{'tolerance':1e-6,'solver':'SCS','max_iterations':1}),
        ('matrix_singular_radius',{'singular':True}),
        ('matrix_infeasible_large_radius',{'radius':3.}),
        ('matrix_ill_conditioned_units',{'coordinate':np.diag([1.,1e-5])}),
        ('matrix_restored_units',{}),
    ]:
        record(name, 'Fixed two-state trajectory; analytic norm bound. One-iteration solve is an intentional solver-status diagnostic. Large radius includes A=I,B=0.',
               lambda kwargs=kwargs: matrix_case(**kwargs))
    code=pytest.main(['-q',str(Path(__file__).resolve().parents[1]/'tests')])
    (out/'test_exit.json').write_text(json.dumps({'pytest_exit_code':int(code),'fixture_count':len(rows)},indent=2)+'\n')
    print(json.dumps({'fixture_count':len(rows),'classifications':[
        {'name':r['name'],'status':r['result'].get('raw_status'),'classification':r['result'].get('classification'),
         'exception':r['result'].get('exception')} for r in rows]},indent=2))
    raise SystemExit(code)
