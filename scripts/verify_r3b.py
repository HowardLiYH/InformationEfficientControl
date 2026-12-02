#!/usr/bin/env python3
"""Final mathematical regression checks, executed only through the CPU wrapper."""
import os,json
from pathlib import Path
if 'IEC_R3B_RUN_DIR' not in os.environ:raise SystemExit('Use run_r3b.py')
from threadpoolctl import threadpool_limits,threadpool_info
import pytest
out=Path(os.environ['IEC_R3B_RUN_DIR'])
with threadpool_limits(limits=1):
    (out/'runtime.json').write_text(json.dumps({'workers':1,'threadpools':threadpool_info(),'thread_environment':{x:os.environ[x] for x in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS']}},indent=2)+'\n')
    code=pytest.main(['-q','tests/test_r3b_finite_radius.py','--junitxml='+str(out/'tests.xml')])
    (out/'verification.json').write_text(json.dumps({'pytest_exit_code':int(code),'scope':'Cost identities, full-ball Jury extrema, singular polar construction, 30 full-ball-feasible gain fixtures with 1080 audited DARE calls including interior actuators, Riccati fourth-order remainder and failed convexity premise. Floating tests supplement written universal proofs.'},indent=2)+'\n')
raise SystemExit(code)
