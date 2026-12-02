#!/usr/bin/env python3
"""Accounted verification of R3A mathematical fixtures, including reference failure."""
import json, os, sys, unittest
from pathlib import Path
if 'IEC_R3A_RUN_DIR' not in os.environ: raise SystemExit('Use scripts/run_r3a.py.')
from threadpoolctl import threadpool_limits, threadpool_info
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tests'))
import test_r3a_geometry as checks
out=Path(os.environ['IEC_R3A_RUN_DIR'])
with threadpool_limits(limits=1):
    (out/'runtime.json').write_text(json.dumps({'workers':1,'threadpools':threadpool_info(),
        'thread_environment':{k:os.environ[k] for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS']},
        'thread_observation_limit':'Empty threadpoolctl inventory does not verify internal Apple Accelerate thread counts; all six runtime limits configured to one.'},indent=2)+'\n')
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(checks))
    (out/'diagnostics.json').write_text(json.dumps(checks.DIAGNOSTICS,indent=2,allow_nan=False)+'\n')
    (out/'verification.json').write_text(json.dumps({'tests_run':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'success':result.wasSuccessful()},indent=2)+'\n')
    sys.exit(0 if result.wasSuccessful() else 1)
