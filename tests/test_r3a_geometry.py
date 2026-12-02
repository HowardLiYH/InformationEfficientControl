"""Small checks of R3A derivations; no numerical check is a universal proof."""
import unittest
from fractions import Fraction
import numpy as np
from scipy.linalg import solve_discrete_are, solve_discrete_lyapunov
from information_efficient_control.regret_geometry import (
    scalar_value, scalar_gain, isotropic_radius, lqr_reference, fixed_cost,
    aligned_full_actuator, psd_sqrt)

DIAGNOSTICS = {}

class GeometryChecks(unittest.TestCase):
    def test_scalar_formula(self):
        rows=[]
        for a,b,q,r in [(.5,.7,1.,1.),(-.8,.2,2.,.4),(.9,0.,1.,2.),(0.,3.,2.,1.)]:
            p,k,j=lqr_reference([[a]],[[b]],[[q]],[[r]],[[1.]])
            self.assertAlmostEqual(scalar_value(a,b,q,r),j,places=10)
            self.assertAlmostEqual(scalar_gain(a,b,q,r),float(k[0,0]),places=10)
            rows.append({'a':a,'b':b,'value':j})
        DIAGNOSTICS['scalar_formula']=rows

    def test_isotropic_rank_and_certificate_slack(self):
        result=isotropic_radius(2,1,.5,np.inf)
        self.assertAlmostEqual(result['radius'],1/3)
        self.assertAlmostEqual(result['optimistic_comparator'],7/3)
        self.assertFalse(result['worst_plant_attained'])
        self.assertAlmostEqual(result['zero_cost']-2,2*result['radius'])
        bounded=isotropic_radius(2,1,.5,.7)
        j=lqr_reference(.5*np.eye(2),[[.7],[0]],np.eye(2),np.eye(1),np.eye(2))[2]
        self.assertAlmostEqual(j,bounded['optimistic_comparator'])
        DIAGNOSTICS['isotropic']={'unbounded':result,'bounded':bounded}

    def test_isotropic_adversarial_alignment(self):
        a=-.4;beta=.5;k=np.array([[.1,.04,-.02],[.01,-.07,.03]])
        v,s,ut=np.linalg.svd(k,full_matrices=False)
        b=-beta*ut.T@v.T
        j=fixed_cost(a*np.eye(3),b,k,np.eye(3),np.eye(2),np.eye(3))
        oracle=lqr_reference(a*np.eye(3),b,np.eye(3),np.eye(2),np.eye(3))[2]
        expected=sum((1+s*s)/(1-(abs(a)+beta*s)**2))+1/(1-a*a)
        self.assertAlmostEqual(j,expected,places=10)
        radius=isotropic_radius(3,2,a,beta)['radius']
        self.assertGreater(j-oracle,radius)
        DIAGNOSTICS['isotropic_witness']={'cost':j,'oracle':oracle,'regret':j-oracle,'radius':radius}

    def test_performance_difference_and_pair_bound(self):
        a=np.array([[.7,.4],[0,.3]]);b=np.array([[.5],[.2]])
        q=np.diag([2.,1.]);r=np.array([[.7]]);m=np.array([[1.,.2],[.2,2.]])
        p,ks,opt=lqr_reference(a,b,q,r,m);k=.8*ks
        w=solve_discrete_lyapunov(a+b@k,m)
        rhs=float(np.trace(w@(k-ks).T@(r+b.T@p@b)@(k-ks)))
        excess=fixed_cost(a,b,k,q,r,m)-opt
        self.assertAlmostEqual(excess,rhs,places=10)
        d=2*abs(scalar_gain(.8,.6));radius=isotropic_radius(1,1,.8,.6)['radius']
        self.assertGreaterEqual(radius,d*d/4)
        DIAGNOSTICS['performance_difference']={'excess':excess,'identity':rhs,'scalar_pair_lower':d*d/4,'scalar_radius':radius}

    def test_full_actuation_geometric_witness(self):
        a=np.array([[.7,1.2],[0,-.3]]);q=np.array([[2.,.2],[.2,1.]])
        m=np.array([[1.,.1],[.1,2.]]);rho=.8;beta=.6
        p0=solve_discrete_lyapunov(a.T,q);p0s=psd_sqrt(p0);p0is=np.linalg.inv(p0s)
        j0=float(np.trace(p0@m));rows=[]
        for k in [.003*np.array([[1.,2.],[-1.,1.]]),.003*np.array([[1.,2.],[-1.,1.],[.5,-.2]])]:
            nm=k.shape[0];r=rho*np.eye(nm)
            b,s=aligned_full_actuator(a,p0,k,beta)
            self.assertTrue(np.allclose(b@b.T,beta*beta*np.eye(2),atol=1e-10))
            cross=a.T@p0@b@k
            self.assertTrue(np.allclose(cross,beta*s,atol=1e-10))
            self.assertGreater(np.linalg.eigvalsh((cross+cross.T)/2).min(),0.)
            # Sufficient uniform stability certificate for the entire B ball.
            margin=np.linalg.norm(p0s@a@p0is,2)+beta*np.linalg.norm(p0s,2)*np.linalg.norm(k@p0is,2)
            self.assertLess(margin,1.)
            base=np.zeros((2,nm));base[:,:2]=beta*np.eye(2)
            oracle=lqr_reference(a,b,q,r,m)[2];co=lqr_reference(a,base,q,r,m)[2]
            self.assertAlmostEqual(oracle,co,places=9)
            j=fixed_cost(a,b,k,q,r,m)
            lower=rho*np.linalg.eigvalsh(m).min()*np.linalg.norm(k,'fro')**2
            self.assertGreaterEqual(j-j0,lower-1e-10)
            for factor in [0.,.3,.8]:
                other=lqr_reference(a,factor*b,q,r,m)[2]
                self.assertGreaterEqual(other,co-1e-9)
            rows.append({'m':nm,'coisometry_residual':float(np.linalg.norm(b@b.T-beta*beta*np.eye(2))),
                'uniform_stability_bound':float(margin),'cost_excess_over_zero':j-j0,'strict_lower_bound':float(lower),'zero_radius':j0-co})
        DIAGNOSTICS['full_actuation']=rows

    def test_witness_domain_and_zero_drift(self):
        with self.assertRaises(ValueError): aligned_full_actuator(np.eye(2),np.eye(2),np.ones((1,2)),1.)
        with self.assertRaises(ValueError): aligned_full_actuator(np.zeros((2,2)),np.eye(2),np.eye(2),1.)
        p,k,j=lqr_reference(np.zeros((2,2)),np.array([[1.],[2.]]),np.eye(2),np.eye(1),np.eye(2))
        self.assertTrue(np.allclose(k,0.));self.assertAlmostEqual(j,2.)
        DIAGNOSTICS['singular_boundary']='Numerical direct construction rejects singular cases; compactness proof handles them.'

    def test_exact_sign_pair_counterexample(self):
        rr=Fraction(9,10);kk=Fraction(1,5)
        zero=2/(1-rr*rr)
        cost=2*(1+kk*kk)*(1+rr*rr+kk*kk)/(1-(rr*rr-kk*kk)**2)
        self.assertLess(cost,zero)
        a=np.array([[0.,-.9],[.9,0.]]);k=np.diag([.2,-.2]);values=[]
        for sign in [-1.,1.]:
            b=sign*np.eye(2);j=fixed_cost(a,b,k,np.eye(2),np.eye(2),np.eye(2))
            self.assertAlmostEqual(j,float(cost),places=10)
            values.append(lqr_reference(a,b,np.eye(2),np.eye(2),np.eye(2))[2])
        self.assertAlmostEqual(*values,places=10)
        DIAGNOSTICS['sign_pair']={'zero_cost_exact':str(zero),'nonzero_cost_exact':str(cost),'improvement':float(zero-cost),'oracle_cost':values[0]}

    def test_nonuniform_stability_boundary(self):
        rows=[]
        for t in [.2,.1,.05,.025]:
            a=1-t**4;b=t**5;p=scalar_value(a,b);k=scalar_gain(a,b)
            radius=isotropic_radius(1,1,a,b)['radius']
            identity=(1+b*b*p)*k*k/(1-a*a)
            self.assertAlmostEqual(radius/identity,1.,places=6)
            rows.append({'t':t,'t_squared_radius':t*t*radius,'gain_over_t':k/t,'t_fourth_p':t**4*p})
        self.assertLess(abs(rows[-1]['t_squared_radius']-.125),.001)
        DIAGNOSTICS['boundary_stress']=rows

    def test_weak_actuation_spectral_coefficient(self):
        a=np.array([[.7,.8],[0,.2]]);q=np.diag([2.,1.]);m=np.diag([1.,1.5]);rho=.8
        p0=solve_discrete_lyapunov(a.T,q);w=solve_discrete_lyapunov(a,m)
        t=p0@a@w@a.T@p0;eig,v=np.linalg.eigh(t);rows=[]
        for nm in [1,2]:
            g=v[:,-nm:];coefficient=float(eig[-nm:].sum()/rho)
            for beta in [.002,.001]:
                p,k,_=lqr_reference(a,beta*g,q,rho*np.eye(nm),m)
                # Performance-difference formula avoids cancellation of large costs.
                delta=float(np.trace(w@k.T@(rho*np.eye(nm)+beta*beta*g.T@p@g)@k))
                observed=delta/beta**2
                self.assertLess(abs(observed/coefficient-1),.002)
                rows.append({'m':nm,'beta':beta,'predicted_coefficient':coefficient,'observed_at_leading_actuator':observed})
        DIAGNOSTICS['weak_actuation']=rows

    def test_singular_initial_moment_does_not_imply_matrix_optimality(self):
        a=.5*np.eye(2);b=np.array([[0.],[1.]]);q=np.eye(2);r=np.eye(1);m=np.diag([1.,0.])
        p,k,j=lqr_reference(a,b,q,r,m);p0=solve_discrete_lyapunov(a.T,q)
        self.assertAlmostEqual(float(np.trace((p0-p)@m)),0.)
        self.assertGreater(np.linalg.norm(p0-p),.1)
        DIAGNOSTICS['singular_moment']={'zero_excess_on_supported_states':float(np.trace((p0-p)@m)),'value_matrix_gap':float(np.linalg.norm(p0-p))}

    def test_planar_underactuated_alignment(self):
        a=np.array([[.3,-.7],[.7,.3]]);q=1.2*np.eye(2);m=np.eye(2);r=np.array([[.8]]);beta=.6
        p0=solve_discrete_lyapunov(a.T,q);j0=float(np.trace(p0));rows=[]
        oracle=lqr_reference(a,[[beta],[0]],q,r,m)[2]
        for k in [np.array([[.03,-.02]]),np.array([[-.01,-.04]])]:
            direction=np.linalg.solve(a.T@p0,k.T);b=beta*direction/np.linalg.norm(direction)
            self.assertLess(np.linalg.norm(a,2)+beta*np.linalg.norm(k,2),1.)
            self.assertAlmostEqual(lqr_reference(a,b,q,r,m)[2],oracle,places=10)
            excess=fixed_cost(a,b,k,q,r,m)-j0
            self.assertGreaterEqual(excess,.8*np.linalg.norm(k)**2-1e-10)
            rows.append({'b':b.ravel().tolist(),'cost_above_zero':excess,'oracle':oracle})
        DIAGNOSTICS['planar_alignment']=rows

    def test_two_state_exact_robust_feasibility(self):
        rows=[]
        for a in [np.array([[.8,2.],[0,-.5]]),np.array([[.3,-.7],[.7,.3]]),np.array([[.5,1.],[0,0.]])]:
            beta=.6;direction=np.array([[.3,-.7]])
            adj=np.array([[a[1,1],-a[0,1]],[-a[1,0],a[0,0]]])
            tau=np.trace(a);delta=np.linalg.det(a)
            constants=np.array([1-delta,1-tau+delta,1+tau+delta])
            forms=[adj,adj-np.eye(2),adj+np.eye(2)]
            norms=np.array([np.linalg.norm(direction@mat) for mat in forms])
            idx=int(np.argmin(constants/(beta*norms)));scale=float(constants[idx]/(beta*norms[idx]))
            k=scale*direction;v=k@forms[idx]
            b=(1 if idx==0 else -1)*beta*v.T/np.linalg.norm(v)
            radius=float(max(abs(np.linalg.eigvals(a+b@k))))
            self.assertAlmostEqual(radius,1.,places=9)
            self.assertTrue(np.all(constants>.5*scale*beta*norms))
            for angle in np.linspace(0,2*np.pi,17):
                plant=beta*np.array([[np.cos(angle)],[np.sin(angle)]])
                self.assertLess(max(abs(np.linalg.eigvals(a+plant@(.5*k)))),1.)
            rows.append({'A':a.tolist(),'active_inequality':idx+1,'boundary_radius':radius,'direction_scale_to_boundary':scale})
        DIAGNOSTICS['exact_robust_feasibility']=rows

    def test_dare_reference_regression(self):
        a=np.array([[.8,2.],[0,-.5]]);b=np.array([[-.05],[.05*np.sin(np.pi)]])
        p,k,j=lqr_reference(a,b,np.eye(2),np.eye(1),np.eye(2))
        iterate=np.eye(2)
        for _ in range(200):
            iterate=np.eye(2)+a.T@iterate@a-a.T@iterate@b@np.linalg.solve(np.eye(1)+b.T@iterate@b,b.T@iterate@a)
        self.assertLess(np.linalg.norm(iterate-p),1e-10)
        self.assertAlmostEqual(j,10.340771861859,places=8)
        # Balanced solver's behavior is platform-sensitive; retain its residual, do not require failure.
        bad=solve_discrete_are(a,b,np.eye(2),np.eye(1),balanced=True)
        residual=bad-np.eye(2)-a.T@bad@a+a.T@bad@b@np.linalg.solve(np.eye(1)+b.T@bad@b,b.T@bad@a)
        DIAGNOSTICS['dare_regression']={'audited_value':j,'riccati_iteration_error':float(np.linalg.norm(iterate-p)),'balanced_residual_this_runtime':float(np.linalg.norm(residual))}
