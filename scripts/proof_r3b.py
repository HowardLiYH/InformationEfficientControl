#!/usr/bin/env python3
"""Exact algebra checks for the analytic C* proof; not a numerical proof of a universal claim."""
import os,json
from pathlib import Path
if 'IEC_R3B_RUN_DIR' not in os.environ:raise SystemExit('Use run_r3b.py')
import sympy as sp
out=Path(os.environ['IEC_R3B_RUN_DIR'])
a,b,c,d,t,gamma=sp.symbols('a b c d t gamma',real=True)
F=sp.Matrix([[a,b],[c,d]]);I=sp.eye(2)
tau=sp.trace(F);delta=F.det();omega=b-c
D=(1-delta)*((1+delta)**2-tau**2)
W=I+((1+delta)*F*F.T-delta*tau*(F+F.T)+delta**2*(1+delta)*I)/D
residual=(W-F*W*F.T-I).applyfunc(sp.factor)
assert residual==sp.zeros(2)
T=1+((1-delta)+omega**2/(1-delta))/((1+delta)-tau**2/(1+delta))
assert sp.factor(sp.trace(W)-T)==0
level=(1-delta)+omega**2/(1-delta)+(gamma-1)*tau**2/(1+delta)-(gamma-1)*(1+delta)
assert sp.factor(T-gamma-level/((1+delta)-tau**2/(1+delta)))==0
u,v,w,z=sp.symbols('u v w z',real=True)
rankone=sp.Matrix([u,v])*sp.Matrix([[w,z]])
assert sp.diff((F+t*rankone).det(),t,2)==0
x,y=sp.symbols('x y',real=True)
hessian=sp.hessian(x*x/y,(x,y))
assert hessian==2/y**3*sp.Matrix([[y*y,-x*y],[-x*y,x*x]])
# An exact failed-convexity example, retaining the actual LQR input penalty.
A=sp.Matrix([[-sp.Rational(91,100),-sp.Rational(219,100)],[sp.Rational(2,100),-sp.Rational(16,100)]])
B=sp.Matrix([-8,sp.Rational(31,10)])
K=sp.Matrix([[-sp.Rational(6,100),-1]])
Ft=A+t*B*K;S=I+t*t*K.T*K
tr=sp.trace(Ft);de=Ft.det()
den=(1-de)*((1+de)**2-tr**2)
num=((1+de)-(1-de)*tr**2)*sp.trace(S)+(1+de)*sp.trace(S*Ft*Ft.T)-2*de*tr*sp.trace(S*Ft)
jt=num/den
curv=sp.factor(sp.diff(jt,t,2).subs(t,0))
assert curv<0
# Verify this derivative independently by differentiating the Stein equation.
def stein(rhs):
    p,q,r=sp.symbols('p q r')
    P=sp.Matrix([[p,q],[q,r]])
    eq=P-A.T*P*A-rhs
    sol=sp.solve([eq[0,0],eq[0,1],eq[1,1]],(p,q,r))
    return P.subs(sol)
P0=stein(I);E=B*K
P1=stein(E.T*P0*A+A.T*P0*E)
P2=stein(2*K.T*K+2*E.T*P0*E+2*E.T*P1*A+2*A.T*P1*E)
assert sp.trace(P2)==curv
jury=[1-A.det(),1-sp.trace(A)+A.det(),1+sp.trace(A)+A.det()]
assert all(x>0 for x in jury)
# Full beta=9 ball: t=1/1000 meets D14 strictly; compare squared rational bounds.
beta=sp.Integer(9);scale=sp.Rational(1,1000)
directions=[K*A.adjugate(),K*(A.adjugate()-I),K*(A.adjugate()+I)]
slack_squared=[sp.factor(m*m-beta**2*scale**2*(r*r.T)[0]) for m,r in zip(jury,directions)]
assert all(s>0 for s in slack_squared)
assert (B.T*B)[0]<beta**2
result={'symbolic_stein_residual':str(residual),'trace_formula_identity':True,
 'sublevel_equivalence_identity':True,'rank_one_determinant_affine':True,
 'perspective_hessian':str(hessian),'convexity_counterexample':{
 'A':str(A),'b':str(B),'v':str(K),'cost':'J(A+t*b*v, I+t^2*v^T*v)',
 'second_derivative_exact':str(curv),'second_derivative_float':float(curv),
 'independent_differentiated_Stein_check':True,'Jury_slacks_A':[str(s) for s in jury],
 'beta':9,'feasible_gain_scale':'1/1000','robust_Jury_squared_slacks':[str(s) for s in slack_squared],
 'meaning':'Disproves convexity even on an open full-ball robustly stable gain neighborhood; does not disprove quasiconvexity or C*.'},
 'interpretation':'Exact symbolic identity checks supplement the written human-readable proof; no originality certificate.'}
(out/'exact_algebra.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
