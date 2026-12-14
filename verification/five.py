"""Scalar checks for A and a regression test for the discarded proof."""
from fractions import Fraction as F
from itertools import product
from math import comb

def need(ok):
    if not ok:
        raise ValueError('A: failed exact comparison')

def run():
    for i,j,y,w in product(range(2),repeat=4):
        b=i+j
        d=b+y+w
        need((min(1,b) if y*w else -max(0,2-d))==d-2-(b==2 and y+w>=1))
    # Identities of degree at most two in each variable. Three inputs suffice.
    for t,q,m,s in product(map(F,(-1,0,1)),repeat=4):
        p=t-q
        b=F(1,2)-q
        base=(F(1,2)-p)*p+b*q-t*(p+t)
        need(base==t/2-3*t*t+3*t*q-2*q*q)
        need(b*(p+q)-t*(F(1,2)-p-t)==2*p*t)
        w=s+m/2
        h=1-s-m-t
        g=(h+m/2)**2/2+(F(1,2)+q/5)*m+2*(F(1,2)-3*q/5)*s+2*(F(1,2)-p-t)*t-F(1,2)
        need(g==(t+w)**2/2-4*t*t+2*t*q+q*(m-6*s)/5)
        need((t+w+2*q/5)**2-((t+w)**2-8*t*t+4*t*q+4*q*w/5)
             ==8*(t-q/4)**2+4*t*q/5-17*q*q/50)
        w0=F(2,15)+11*t/10-37*q/40
        D=F(16,75)-31*t/25
        need(base-8*q*w0/5==t/2-3*t*t-D*q-13*q*q/25)
        need(t/2-3*t*t-D*t/2==59*t/150-119*t*t/50)
    a=F(1,15)
    eps=F(1,48)-F(1,50)
    need(eps==F(1,1200) and 2*a**3/F(3,5)>eps)
    need(F(4,9)+F(441,800)<1 and F(59,150)<F(119,50)*F(16,93))
    Dmin=F(16,75)-F(31,250)
    need(eps/Dmin<F(1,100))
    u=2*a*a-eps
    need(a>F(8,500) and u>F(1,300))
    need(2*a*u>eps and Dmin>2*(F(8,5)*u+a/3))
    print('A: pin patterns, degree identities and residual margins passed')
    # A scalar model of the two premises preceding historical (7).
    t=p=F(1,12)
    b=F(1,2)
    L=2*p*t*t/(b+t)
    e=p*t-L/2
    need(2*t*e==b*L and 2*e==2*p*t-L and L<4*p*t*t/(b+2*t))
    print('A: old implication fails at L =',L,'and e(B)/n^2 =',e)
    # Forward differences recover the Bernstein coefficients after
    # interpolation in the power basis. This is historical only.
    for j in (4,5):
        def poly(u):
            t=F(j+u,60)
            D=F(16,75)-31*t/25
            A=t/2-3*t*t-F(1,50)
            return 7*75*50*60**4*(40*t**3*D/7-(D+3*t+40*t*t/7)*A)
        values=[poly(u) for u in range(5)]
        power=[F(0)]*5
        basis=[F(1)]
        for k in range(5):
            for i,x in enumerate(basis):
                power[i]+=x*values[0]
            values=[b-a for a,b in zip(values,values[1:])]
            basis=[(a-k*b)/(k+1) for a,b in zip([F(0)]+basis,basis+[F(0)])]
        coeff=[sum(power[k]*F(comb(i,k),comb(4,k)) for k in range(i+1)) for i in range(5)]
        need(all(x>0 and x.denominator==1 for x in coeff))
        print('Historical quartic',j,*(int(x) for x in coeff))

if __name__=='__main__':
    run()
