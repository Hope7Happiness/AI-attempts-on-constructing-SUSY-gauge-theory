"""Rational certificate for the two-loop tilted predictor and kernel."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
from runpy import run_path

ref = run_path(str(Path(__file__).with_name("check_overlap_cyclic_toron_haar_dec20.py")))
pi_lo, pi_hi = ref["PI_LO"], ref["PI_HI"]
constants, weight = ref["constants"], ref["weight"]
down, up = ref["down"], ref["up"]
alpha = Q(35, 36)


def action_poly(u):
    return Q(1, 6) - 2*u*u + Q(8, 3)*u**3


def exp_positive_bounds(x_lo, x_hi, order=24):
    assert 0 <= x_lo <= x_hi < 2
    lo = sum(x_lo**j / factorial(j) for j in range(order+1))
    partial = sum(x_hi**j / factorial(j) for j in range(order+1))
    nxt = x_hi**(order+1) / factorial(order+1)
    hi = partial + nxt/(1-x_hi/(order+2))
    return down(lo), up(hi)


def tilt_bounds(u_lo, u_hi):
    assert 0 <= u_lo <= u_hi <= Q(1, 2)
    x_lo = alpha*pi_lo**2*action_poly(u_hi)
    x_hi = alpha*pi_hi**2*action_poly(u_lo)
    e_lo, e_hi = exp_positive_bounds(x_lo, x_hi)
    return down(1/e_hi), up(1/e_lo)


def lower_response(c_lo, c_hi, data):
    h_lo, h_hi = zip(*[(b_lo/(a_hi-c_lo), b_hi/(a_lo-c_hi))
                       for ((a_lo,a_hi),(b_lo,b_hi)) in data])
    return max(0, down(9*h_lo[0]+18*h_lo[1]-27*h_hi[2]))


def tilted_cells(radius, upper, grid):
    left=constants(upper) if upper is not None else None
    right=constants(Q(0))
    count=len(grid)-1
    for i, ((_,c_hi),(c_lo,_)) in enumerate(zip(grid,grid[1:])):
        a,b=weight(c_lo,c_hi,left)
        d,e=weight(c_lo,c_hi,right)
        d,e=(4-c_hi)*d,(4-c_lo)*e
        h_lo,h_hi=tilt_bounds(Q(i,2*count),Q(i+1,2*count))
        f=lower_response(c_lo,c_hi,constants(radius))
        g=ref["upper_response"](c_lo,c_hi,constants(radius))
        yield ((1+c_lo)*a*h_lo,(1+c_hi)*b*h_hi,
               (1+c_lo)*d*h_lo,(1+c_hi)*e*h_hi,f,g,e/d)


def kernel_bound(radius,upper,grid):
    rows=list(tilted_cells(radius,upper,grid))
    step=Q(1,2*len(rows))
    tail=(Q(11*2187,512)/pi_lo**6*((1-radius)**(-6)+(1+radius)**(-6)))
    l_lo=l_hi=l_d=0
    r_lo=sum(x[2] for x in rows); r_hi=sum(x[3] for x in rows)
    r_d=sum(x[2]*x[4] for x in rows)
    right_prefix=0; left_suffix=sum(x[0] for x in rows)
    largest=second=0
    for i,(a,b,d,e,f,g,e_over_d) in enumerate(rows):
        if d:
            right=step*r_hi/d
        else:
            # On the final cell the decreasing 1+c cancels.  The increasing
            # two-loop tilt does not, so retain its certified endpoint ratio.
            h_lo,h_hi=tilt_bounds(Q(i,2*len(rows)),Q(i+1,2*len(rows)))
            right=step*e_over_d*h_hi/h_lo
        left_mean=l_d/l_lo if i else g
        r_lo,r_hi,r_d=r_lo-d,r_hi-e,r_d-d*f
        right_mean=r_d/r_hi if r_hi else 0
        l_lo,l_hi,l_d=l_lo+a,l_hi+b,l_d+b*g
        if a:
            left=step*l_hi/a
            common=left*right/(left+right)
        else: common=right
        ceiling=up(common*(2*(left_mean-right_mean)+tail))
        largest=max(largest,ceiling)
        left_suffix-=a
        cell_mass=up(Q(1)/(right_prefix/e+left_suffix/b))
        right_prefix+=d
        second+=cell_mass*ceiling**2
    return largest,second


def nearest_mean_tilt(lower,upper,grid):
    left=constants(lower)
    right=constants(upper) if upper is not None else None
    numerator=denominator=0
    count=len(grid)-1
    for i,((_,c_hi),(c_lo,_)) in enumerate(zip(grid,grid[1:])):
        response=ref["upper_response"](c_lo,c_hi,left)
        a,b=weight(c_lo,c_hi,right)
        h_lo,h_hi=tilt_bounds(Q(i,2*count),Q(i+1,2*count))
        numerator+=(1+c_hi)*response*b*h_hi
        denominator+=(1+c_lo)*a*h_lo
    return numerator/denominator


def check():
    for i in range(100):
        lo,hi=tilt_bounds(Q(i,200),Q(i+1,200))
        assert 0 < lo <= hi <= 1
    grid=list(ref["cosine_grid"](1024))
    radii=(0,10,16,22,28,None)
    kernel_expected=((219825,16594),(221236,20259),(207464,21414),
                     (192100,21168),(185482,26267))
    kernel_results=[]
    for lower,upper,radius,target in zip(
            radii[:-1],radii[1:],(0,5,9,12,16),kernel_expected,strict=True):
        h=None if upper is None else Q(upper,100)
        value,second=kernel_bound(Q(radius,100),h,grid)
        result=((value*10**6).__ceil__(),(second*10**6).__ceil__())
        print("kernel",lower,upper,*result)
        assert result==target
        kernel_results.append((value,second))
    assert max(x[0] for x in kernel_results)<Q(111,500)
    assert max(x[1] for x in kernel_results)<Q(163,1000)**2
    grid=list(ref["cosine_grid"](2048))
    rr=[Q(i,1000) for i in (0,45,75,100,150,220,300)]
    cases=list(zip(rr,rr[1:]))+[(Q(17,100),None)]
    mean_expected=(1572625,1573943,1551251,1595329,1606134,1624105,1669165)
    means=[]
    for (lower,upper),target in zip(cases,mean_expected,strict=True):
        near=nearest_mean_tilt(lower,upper,grid)
        rest=ref["tail"](lower if upper is None else upper)
        total=Q(591509,3*10**6)+2*(near+rest)
        result=(total*10**6).__ceil__()
        print("mean",lower,upper,result)
        assert result==target
        means.append(total)
    assert max(means)<Q(167,100)
    assert Q(167,100)+Q(111,500)*Q(29,20)+Q(1,200)<2
    print("PASS two-loop tilted predictor and angular kernel certificates.")


if __name__=="__main__":check()
