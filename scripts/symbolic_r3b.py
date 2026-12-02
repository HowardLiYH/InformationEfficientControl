#!/usr/bin/env python3
"""Exact symbolic attempts at the two-state single-actuator cost geometry."""
import os,json
from pathlib import Path
if 'IEC_R3B_RUN_DIR' not in os.environ:raise SystemExit('Use run_r3b.py')
import sympy as s
out=Path(os.environ['IEC_R3B_RUN_DIR'])
a,c,t,d=s.symbols('a c tau delta',real=True)
omega=(a*a+c*c-a*t+d)/c
D=(1-d)*((1+d)**2-t*t)
N=s.expand((1+d)*(2+t*t-2*d+omega**2)-2*t*t)
f=N/D
# Gradient and Hessian computed from numerator/denominator polynomials, avoiding expanded fractions.
nt=s.expand(s.diff(N,t)*D-N*s.diff(D,t));nd=s.expand(s.diff(N,d)*D-N*s.diff(D,d))
htt=s.expand(s.diff(nt,t)*D-2*nt*s.diff(D,t))
htd=s.expand(s.diff(nt,d)*D-2*nt*s.diff(D,d))
hdd=s.expand(s.diff(nd,d)*D-2*nd*s.diff(D,d))
print('factoring bordered Hessian numerator',flush=True)
curvature=s.factor(htt*nd**2-2*htd*nt*nd+hdd*nt**2)
(out/'bordered_hessian.txt').write_text(str(curvature)+'\n')
print(str(curvature)[:1600],flush=True)
# The sign relevant to tangent curvature is this numerator divided by D^7, D>0.
(out/'symbols.json').write_text(json.dumps({'variables':'A=[[a,c],[(a*(tau-a)-delta)/c,tau-a]], c nonzero; Q=M=I','cost_numerator':str(s.factor(N)),'cost_denominator':str(D),'interpretation':'Exact factorization only; sign and global quasiconvexity still require analysis.'},indent=2)+'\n')
