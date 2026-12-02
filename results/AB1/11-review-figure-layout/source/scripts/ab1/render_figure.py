"""Render the saved five-candidate evidence; no model or simulator execution."""
import json,os
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
out=Path(os.environ['IEC_AB1_RUN_DIR'])
pilot=ROOT/'results/AB1/08-actual-planning-query-pilot'
d=np.load(pilot/'diagnostics.npz')
inputs=np.load(ROOT/'results/AB1/05-mapped-source-input-extraction/inputs.npz')
records=json.loads((pilot/'diagnostics.json').read_text())
source=(ROOT/'scripts/ab1/audit_results.py').read_text()
# Reuse only the plotting section, preserved in this run's source snapshot.
exec(compile(source[source.index('import matplotlib\n'):], 'audit_results.py:plotting', 'exec'))
