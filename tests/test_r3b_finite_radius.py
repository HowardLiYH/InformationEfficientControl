import numpy as np
import pytest
from scipy.linalg import solve_discrete_lyapunov
from information_efficient_control.finite_radius import state_cost,weighted_cost,robust_jury_slacks,polar_alignment
from information_efficient_control.regret_geometry import lqr_reference


@pytest.mark.parametrize('a',[np.zeros((2,2)),np.array([[.3,1.2],[0,.3]]),np.array([[.7,-.8],[.1,.2]]),np.array([[0,2.],[0,0]]),np.array([[.99,0],[0,-.98]])])
def test_cost_identities(a):
    s=np.array([[2.,.3],[.3,1.]])
    assert state_cost(a)==pytest.approx(np.trace(solve_discrete_lyapunov(a,np.eye(2))),rel=1e-11)
    assert weighted_cost(a,s)==pytest.approx(np.trace(solve_discrete_lyapunov(a.T,s)),rel=1e-11)


def test_jury_extremal_witness():
    a=np.array([[.4,.5],[-.1,.3]]);k=np.array([[.2,-.1]]);beta=.8
    slacks=robust_jury_slacks(a,k,beta)
    adj=np.array([[a[1,1],-a[0,1]],[-a[1,0],a[0,0]]])
    dirs=[-k@adj,k@(adj-np.eye(2)),k@(adj+np.eye(2))]
    for i,d in enumerate(dirs):
        b=-beta*d.T/np.linalg.norm(d);f=a+b@k;tr=np.trace(f);det=np.linalg.det(f)
        assert [1-det,1-tr+det,1+tr+det][i]==pytest.approx(slacks[i])


@pytest.mark.parametrize('h',[np.array([[1.,2.],[0,0]]),np.zeros((2,2)),np.array([[1.,2.],[.2,-1.]])])
def test_singular_polar_alignment(h):
    k=np.array([[1.,.4],[0,2.],[.5,-.2]])
    b=polar_alignment(h,k);s=h@b@k
    assert np.allclose(b@b.T,np.eye(2),atol=1e-12)
    assert np.allclose(s,s.T,atol=1e-12)
    assert np.linalg.eigvalsh((s+s.T)/2).min()>=-1e-12


def test_antipodal_sublevel_and_grid_regret():
    rng=np.random.default_rng(6032026)
    for _ in range(30):
        a=rng.normal(size=(2,2));a*=.85/max(abs(np.linalg.eigvals(a)))
        beta=float(rng.choice([.1,1.,10.]));k=rng.normal(size=(1,2))
        while min(robust_jury_slacks(a,k,beta))<=.001:k*=.5
        costs=[];oracles=[]
        for radius in [0.,.4,1.]:
            for angle in np.linspace(0,2*np.pi,12,endpoint=False):
                b=beta*radius*np.array([[np.cos(angle)],[np.sin(angle)]])
                p,ks,j=lqr_reference(a,b,np.eye(2),np.eye(1),np.eye(2))
                assert np.linalg.eigvalsh(p).min()>0
                assert max(abs(np.linalg.eigvals(a+b@ks)))<1
                jp=weighted_cost(a+b@k,np.eye(2)+k.T@k)
                jm=weighted_cost(a-b@k,np.eye(2)+k.T@k)
                assert max(jp,jm)>=state_cost(a)+np.sum(k*k)-1e-8*state_cost(a)
                costs.append(jp);oracles.append(j)
        assert max(np.array(costs)-oracles)>=state_cost(a)-min(oracles)+np.sum(k*k)-1e-8*state_cost(a)


def test_riccati_first_variation():
    a=np.array([[.3,.7,0],[0,.5,.1],[0,0,.6]]);g=np.array([[1.],[.2],[-.4]])
    p0=solve_discrete_lyapunov(a.T,np.eye(3))
    y=solve_discrete_lyapunov(a.T,a.T@p0@g@g.T@p0@a)
    errors=[]
    for beta in [.1,.05,.025]:
        p,_,_=lqr_reference(a,beta*g,np.eye(3),np.eye(1),np.eye(3))
        errors.append(np.linalg.norm(p-p0+beta**2*y))
    assert 12<errors[0]/errors[1]<20
    assert 12<errors[1]/errors[2]<20


def test_nonconvexity_does_not_refute_antipodal_bound():
    a=np.array([[-.91,-2.19],[.02,-.16]]);b=np.array([[-8.],[3.1]]);v=np.array([[-.06,-1.]])
    t=.001
    assert min(robust_jury_slacks(a,t*v,9))>0
    j0=state_cost(a);jp=weighted_cost(a+t*b@v,np.eye(2)+t*t*v.T@v);jm=weighted_cost(a-t*b@v,np.eye(2)+t*t*v.T@v)
    assert jp+jm<2*j0
    assert max(jp,jm)>j0+t*t*np.sum(v*v)
