"""R2B analytical references and certificate audits; no learner or benchmark tests."""
import json
import os
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import pytest
from information_efficient_control.performance import (
    cost_evaluation,known_plant_lqr,output_factors,h2_block,uniform_storage_bound,solve_noisy_h2,
)
from information_efficient_control.certificates import noisy_data_matrix,mineig


@pytest.mark.parametrize('f,k,expected',[(.5,-1,8/3),(.9,0,100/19),(.7,0,100/51)])
def test_scalar_lyapunov_cost(f,k,expected):
    r=cost_evaluation([[f]],[[k]],[[1]],[[1]],[1])
    assert r['initial_cost']==pytest.approx(expected)
    assert r['lyapunov_equation_residual']<1e-12


def test_published_data_educational_matrix_cost():
    f=np.array([[.5,-.5],[1,.5]]);k=np.array([[-1.,-.5]])
    r=cost_evaluation(f,k,np.eye(2),[[1]],[1,0])
    np.testing.assert_allclose(r['S_cost'],np.array([[100,4],[4,49]])/11,atol=2e-14)
    assert r['initial_cost']==pytest.approx(100/11)


def test_zero_initial_is_not_all_initial_states():
    assert cost_evaluation([[.5]],[[-1]],[[1]],[[1]],[0])['initial_cost']==0
    assert cost_evaluation([[.5]],[[-1]],[[1]],[[1]],[2])['initial_cost']==pytest.approx(32/3)


def test_strict_storage_and_telescoping():
    s=F(14,5);f=F(1,2);qk=F(2)
    residual=s-f*f*s-qk
    assert residual==F(1,10)
    for n in [1,3,10]:
        states=[f**i for i in range(n+1)]
        finite=sum(qk*x*x for x in states[:-1])
        right=s-s*states[-1]**2-sum(residual*x*x for x in states[:-1])
        assert finite==right
    assert F(8,3)<s<F(3)


def test_known_plant_dare_reference():
    r=known_plant_lqr([[.9]],[[1]],[[1]],[[1]],[1])
    expected=(.81+np.sqrt(.81**2+4))/2
    assert r['initial_cost']==pytest.approx(expected)
    assert r['DARE_residual']<1e-12
    assert 100/19-r['initial_cost']>3


def test_cost_factor_dimensions_and_no_cross_term():
    q=np.diag([1.,0.]);r=np.array([[2.]])
    c,d=output_factors(q,r)
    assert c.shape==(3,2) and d.shape==(3,1)
    np.testing.assert_allclose(c.T@c,q)
    np.testing.assert_allclose(d.T@d,r)
    np.testing.assert_array_equal(c.T@d,np.zeros((2,1)))


@pytest.mark.parametrize('f',[1.,1.1])
def test_unstable_cost_evaluation_rejected(f):
    with pytest.raises(ValueError,match='Schur'):
        cost_evaluation([[f]],[[0]],[[1]],[[1]],[1])


def test_invalid_weight_rejected():
    with pytest.raises(ValueError): output_factors([[1]],[[0]])


def test_original_noise_assumption_enforced():
    c,d=output_factors([[1]],[[1]])
    with pytest.raises(ValueError,match='negative definite Phi22'):
        solve_noisy_h2([[1]],[[.5]],[[0]],np.diag([.04,0.]),c,d,2.)


def test_analytic_noisy_scalar_multiplier():
    y=F(50,99); alpha=F(7,2);beta=F(1,1000)
    # Schur-reduced multiplier matrix: top/bottom diagonal and off-diagonal.
    top=y+F(21,100)*alpha-beta
    bottom=alpha-F(50,49)
    off=-alpha/2
    assert top>0 and bottom>0 and top*bottom-off*off>0
    assert F(199,100)*y-1>0 and F(199,100)<2
    assert F(99,50)*(1-F(7,10)**2)-1==F(49,5000)
    c,d=output_factors([[1]],[[1]])
    n=noisy_data_matrix([[1]],[[.5]],[[0]],np.diag([.04,-1]))
    block=h2_block(np.array([[float(y)]]),np.array([[0.]]),float(beta),float(alpha),n,c,d)
    assert mineig(block)>-1e-13
    np.testing.assert_array_equal(block[2,:],np.zeros(6))


def test_h2_schur_reduction_independent():
    y=np.array([[.4,.03],[.03,.3]]);l=np.array([[.02,-.01]])
    c,d=output_factors(np.eye(2),[[1]])
    n=np.diag([.02,.02,-1,-1,-1])
    f=h2_block(y,l,.01,2.,n,c,d)
    lower=f[5:,5:]
    schur=f[:5,:5]-f[:5,5:]@np.linalg.solve(lower,f[5:,:5])
    o=c@y+d@l;g=y-o.T@o;h=np.vstack((y,l))
    expected=np.zeros((5,5));expected[:2,:2]=y-.01*np.eye(2)
    expected[2:,2:]=-h@np.linalg.solve(g,h.T)
    expected-=2*n
    np.testing.assert_allclose(schur,expected,atol=2e-15)


def test_matrix_universal_storage_bound():
    xm=np.array([[1.,0,1],[0,1,0]]);xp=np.array([[0.,1,0],[1,0,0]]);u=np.array([[1.,0,0]])
    r=uniform_storage_bound(xm,xp,u,.02,np.diag([1.1,2.5]),np.zeros((1,2)),np.eye(2),np.array([[1.]]))
    assert r['uniform_margin_lower']==pytest.approx(.055)
    assert r['trace_storage']==pytest.approx(3.6)
    optimal=known_plant_lqr([[0,1],[0,0]],[[0],[1]],np.eye(2),[[1]],[1,0])
    assert optimal['trace_cost']==pytest.approx(3.)
    np.testing.assert_allclose(optimal['K_opt'],[[0,0]],atol=1e-14)


def test_exact_satisfactory_does_not_imply_input_constraint():
    x0,k,umax=1,-1,.5
    assert F(8,3)<3  # True absolute cost certificate.
    assert abs(k*x0)>umax  # Independently imposed constraint fails.


def test_relative_minimax_analytic_derivation():
    # Constants 1+Var(w) cancel. J_a(k)-J_a*=2(k+a/2)^2.
    assert 2*F(-1,4)**2==F(1,8)
    assert 2*(F(-1,4)+F(1,2))**2==F(1,8)
    # Two quadratics cross at -1/4; either side increases the dominating term.
    assert 2*F(-1,2)**2==F(1,2)
    # Absolute maximum is minimized at -1/2, with both plant costs equal.
    assert F(-1,2)**2+(1+F(-1,2))**2==F(1,2)


def test_recorded_results_against_independent_references():
    rows={r['name']:r['result'] for r in json.loads((Path(os.environ['IEC_R2B_RUN_DIR'])/'fixtures.json').read_text())}
    good=['exact_rank_def_satisfactory','exact_zero_initial','exact_stable_satisfactory',
          'exact_matrix_satisfactory','exact_identified_satisfactory','noisy_scalar_satisfactory',
          'noisy_matrix_clarabel_1e8','noisy_matrix_clarabel_1e10']
    for name in good:
        assert rows[name].get('classification')=='numerically_accepted_candidate',(name,rows[name])
        assert rows[name]['gain_recovery_residual']<1e-8
    bad=['exact_rank_def_insufficient','exact_rank_def_boundary','exact_stable_too_costly',
         'exact_matrix_insufficient','exact_identified_below_optimum','noisy_scalar_insufficient',
         'noisy_scalar_boundary','noisy_matrix_below_nominal_optimum']
    for name in bad:
        assert rows[name].get('classification')!='numerically_accepted_candidate',(name,rows[name])
    assert rows['noisy_scalar_no_slater_scope']['classification']=='indeterminate'
    assert 'generalized-Slater' in rows['noisy_scalar_no_slater_scope']['message']
    assert rows['noisy_matrix_scs_one_iteration']['classification']=='indeterminate'
    assert rows['noisy_matrix_scs_one_iteration'].get('raw_status')=='optimal_inaccurate'
    assert rows['exact_rank_def_satisfactory']['direct_cost']['initial_cost']==pytest.approx(8/3,abs=2e-7)
    assert rows['exact_matrix_satisfactory']['direct_cost']['initial_cost']==pytest.approx(100/11,abs=2e-7)
    assert rows['noisy_scalar_satisfactory']['storage_performance_upper']<2
    assert len(rows)==23


def test_recorded_absolute_versus_relative_thresholds():
    rows=json.loads((Path(os.environ['IEC_R2B_RUN_DIR'])/'fixtures.json').read_text())
    p=next(r['result']['policies'] for r in rows if r['name']=='absolute_vs_relative_finite_horizon')
    a,r=p['absolute_minimax'],p['regret_minimax']
    assert a['absolute_threshold_pass'] and not a['relative_threshold_pass']
    assert r['relative_threshold_pass'] and not r['absolute_threshold_pass']
    assert a['worst_excess']==pytest.approx(.5)
    assert r['worst_excess']==pytest.approx(.125)
    assert r['decoupled_upper_minus_lower']==pytest.approx(.625)
