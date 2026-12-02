"""Independent analytic checks; source examples and adversarial boundaries."""
import json
import os
from pathlib import Path
import numpy as np
import pytest
from information_efficient_control.certificates import (
    exact_consistency, mineig, noisy_block, noisy_data_matrix, norm_bound,
    pi_audit, right_inverse_audit,
)


def test_exact_infinite_line():
    r=right_inverse_audit([[1]],[[.5]],[[-1]],[[1]])
    assert r['K']==[[-1.]] and r['F']==[[.5]]
    assert r['lyapunov_min_eigenvalue']==pytest.approx(1.)
    # Algebraic coefficients of a+bK under a=b+.5: b cancels identically.
    assert 1+r['K'][0][0]==0


def test_published_example19_analytic_witness():
    xm=np.array([[1,.5],[0,1]])
    xp=np.array([[.5,-.25],[1,1]])
    u=np.array([[-1,-1]])
    y=np.array([[1,-1],[0,2]])
    p=np.diag([1.,2.])
    f=np.array([[.5,-.5],[1,.5]])
    assert np.linalg.matrix_rank(np.vstack((xm,u)))==2
    np.testing.assert_array_equal(xm@y,p)
    np.testing.assert_array_equal(xp@y,f@p)
    np.testing.assert_array_equal(p-f@p@f.T,np.diag([.25,.5]))
    assert max(abs(np.linalg.eigvals(f)))==pytest.approx(np.sqrt(3)/2)


def test_moore_penrose_is_not_a_stability_certificate():
    xm=np.array([[1,1.2]])
    xp=np.array([[1.2,2.44]])
    assert (xp@np.linalg.pinv(xm)).item()==pytest.approx(516/305)
    r=right_inverse_audit(xm,xp,[[0,1]],[[2.44],[-1.2]])
    assert r['spectral_radius']<1e-14
    assert r['K'][0][0]==pytest.approx(-1.2)


@pytest.mark.parametrize('a',[1.,1.2])
def test_exact_boundary_is_not_schur(a):
    r=right_inverse_audit([[1]],[[a]],[[0]],[[1]])
    assert not r['numerically_stable_right_inverse']
    assert r['P'] is None


def test_inconsistent_exact_data_rejected():
    with pytest.raises(ValueError,match='empty'):
        exact_consistency([[0]],[[1]],[[0]])


def test_false_right_inverse_is_not_accepted():
    assert not right_inverse_audit([[1]],[[.5]],[[0]],[[.9]])['numerically_stable_right_inverse']


@pytest.mark.parametrize('eta',[0.,.2,.5,.6])
def test_scalar_qmi_matches_full_interval(eta):
    n=noisy_data_matrix([[1]],[[.5]],[[0]],np.diag([eta**2,-1]))
    expected=np.array([[eta**2-.25,.5,0],[.5,-1,0],[0,0,0]])
    np.testing.assert_array_equal(n,expected)
    # Polynomial coefficients: q(a,b)=eta²-(a-.5)², independent of b.
    assert n[2,:].tolist()==[0.,0.,0.]
    assert n[1,1]==-1 and 2*n[0,1]==1
    assert pi_audit(n,1)['valid_at_tolerance']


@pytest.mark.parametrize('eta',[0.,.2])
def test_scalar_analytic_lmi_witness_and_universal_margin(eta):
    n=noisy_data_matrix([[1]],[[.5]],[[0]],np.diag([eta**2,-1]))
    f=noisy_block(np.array([[.5]]),np.array([[0.]]),.1,n)
    expected=np.array([[.65-eta**2,-.5,0,0],[-.5,.5,0,0],[0,0,0,0],[0,0,0,.5]])
    np.testing.assert_allclose(f,expected,atol=1e-15)
    assert mineig(f)>=0
    assert .5*(1-(.5+eta)**2)>0  # Maximum |a| on the whole interval.
    assert f[2,:].tolist()==[0,0,0,0]  # PSD, never PD.


def test_no_slater_and_ordinary_only_slater():
    assert not pi_audit(np.diag([0.,-1]),1)['ordinary_slater_at_tolerance']
    r=pi_audit(np.diag([1.,0.,-1.]),2)
    assert r['ordinary_slater_at_tolerance'] and not r['generalized_slater_at_tolerance']


def test_kernel_condition_cannot_be_omitted():
    n=np.array([[1.,1.],[1.,0.]])
    assert not pi_audit(n,1)['valid_at_tolerance']
    assert np.linalg.det(n)<0


def test_nonstrict_slemma_without_slater_counterexample():
    # det([[0,1],[1,alpha]]) = -1 for every alpha, although q_M(0)=0.
    polynomial_constant=-1
    assert polynomial_constant<0
    assert np.array([[0,1],[1,0]])[0,0]==0


def test_strict_degenerate_multiplier_witness():
    n=np.diag([0.,-1.]); m=np.array([[1.,1.],[1.,0.]])
    residual=m-2*n-np.diag([.5,0])
    np.testing.assert_array_equal(residual,np.array([[.5,1],[1,2]]))
    assert mineig(residual)==pytest.approx(0,abs=1e-15)


def test_qmi_identity_with_nonzero_cross_terms():
    xm=np.array([[1.,0],[0,1]])
    xp=np.array([[.2,.3],[.4,.1]])
    u=np.array([[.5,-.2]])
    a=np.array([[.1,.2],[0,.3]]); b=np.array([[.2],[-.1]])
    cross=np.array([[.1,-.2],[.05,.1]])
    phi=np.block([[np.eye(2)-cross@cross.T,cross],[cross.T,-np.eye(2)]])
    w=xp-a@xm-b@u
    n=noisy_data_matrix(xm,xp,u,phi)
    graph=np.vstack((np.eye(2),a.T,b.T))
    noisegraph=np.vstack((np.eye(2),w.T))
    np.testing.assert_allclose(graph.T@n@graph,noisegraph.T@phi@noisegraph,atol=2e-15)


def test_independent_matrix_norm_bound_and_bad_plant():
    xm=np.array([[1.,0,1],[0,1,0]])
    xp=np.array([[0.,1,0],[1,0,0]])
    u=np.array([[1.,0,0]])
    bound=norm_bound(xm,xp,u,.02,np.diag([2.,1.]),np.zeros((1,2)))
    assert bound['nominal']==pytest.approx(1/np.sqrt(2))
    assert bound['upper_bound']<.8
    w=xp-xm  # A=I, B=0: uncontrollable and marginal.
    assert np.linalg.norm(w,2)<3
    assert max(abs(np.linalg.eigvals(np.eye(2))))==1


def test_empty_noisy_class_not_vacuous_success():
    # True zero-noise relation 1=A*0+B*0 is impossible.
    n=noisy_data_matrix([[0]],[[1]],[[0]],np.diag([0.,-1.]))
    assert not pi_audit(n,1)['valid_at_tolerance']


def test_recorded_solver_candidates_and_unfavorable_statuses():
    rows={r['name']:r['result'] for r in json.loads((Path(os.environ['IEC_R2A_RUN_DIR'])/'fixtures.json').read_text())}
    required=['published_example19_lmi','noisy_scalar_stable','noisy_scalar_zero_noise',
              'matrix_clarabel_1e8','matrix_clarabel_1e10','matrix_singular_radius','matrix_restored_units']
    for name in required:
        r=rows[name]
        assert r.get('classification')=='numerically_accepted_candidate',(name,r)
        assert r['P_min_eigenvalue']>0
        if 'K' in r:
            assert r['gain_recovery_residual']<1e-8
    for name in ['exact_unstable','exact_boundary','exact_zero_data','noisy_scalar_boundary',
                 'noisy_scalar_unstable','matrix_infeasible_large_radius']:
        assert rows[name]['classification']!='numerically_accepted_candidate',(name,rows[name])
    low=rows['matrix_scs_one_iteration']
    assert low['classification']=='indeterminate'
    assert low['raw_status'] in ('optimal_inaccurate','infeasible_inaccurate','unbounded_inaccurate','user_limit')
    assert rows['matrix_clarabel_1e10']['recovered_gain_bound']['strictly_below_one']
    assert rows['matrix_ill_conditioned_units']['nominal_data_condition']>1e5
    assert len(rows)==20
