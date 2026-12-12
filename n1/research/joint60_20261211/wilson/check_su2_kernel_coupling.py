"""Exact scalar arithmetic; no physical integration or complete RG claim."""
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
import hashlib
import json

checks=[]
def check(value,label):
    if not value: raise AssertionError(label)
    checks.append(label)

def moment(j,power,multiplier):
    total=F(0)
    for ell in range(j+1):
        falling=rising=F(1)
        for r in range(j-ell):falling*=F(3,2)-r
        for r in range(ell+power):rising*=F(3,2)+r
        total+=comb(j,ell)*abs(falling)*rising*F(5,3)**ell*multiplier
    return total

for n in range(9):
    check(F(comb(2*n,n),(n+1)*4**n)/factorial(2*n)==F(1,4**n*factorial(n)*factorial(n+1)),f'Haar coefficient {2*n}')
check(F(5,3)<=F(4,3)**2 and F(80,27)<3 and F(320,81)<4,'complex disk factors')
first=[moment(j,1,F(3,2)) for j in range(3)]
second=[moment(j,2,F(1,2)) for j in range(3)]
check(first==[F(9,4),F(51,4),F(169,2)],'first integral derivative coefficients')
check(second==[F(15,8),F(55,4),F(465,4)],'second integral derivative coefficients')
check(first[0]<=3 and 1-F(3,64)==F(61,64),'zero-free denominator')
check(3*F(64,61)<4,'log value bound')
check(first[1]*F(64,61)==F(816,61)<14,'log first derivative')
check(first[2]*F(64,61)+first[1]**2*F(64,61)**2/64==F(340292,3721)<92,'log second derivative')
corrected=[second[0]+9*F(32,61),second[1]+first[1]*3*F(64,61),second[2]+first[2]*3*F(64,61)+first[1]**2*F(64,61)**2]
check(corrected==[F(3219,488),F(13147,244),F(8352345,14884)],'subtracted log constants')
check(all(x<y for x,y in zip(corrected,[7,54,562])),'subtracted log bounds')
check(F(2*14,4)==7 and F(6*14+4*92,4)==113,'coupling derivative prices')
check(F(2*54,16)==F(27,4) and F(6*54+4*562,16)==F(643,4),'extension prices')
check(F(8)/(1-F(4,128))==F(256,31),'full Cauchy coefficient sum')
check([F(256,31)*x for x in [1,7,113]]==[F(256,31),F(1792,31),F(28928,31)],'full-series derivative prices')
check([F(256,31)*x for x in [F(7,16),F(27,4),F(643,4)]]==[F(112,31),F(1728,31),F(41152,31)],'full-series extension errors')
stirling=[[0]*13 for _ in range(13)];stirling[0][0]=1
for n in range(1,13):
    for b in range(1,n+1):stirling[n][b]=stirling[n-1][b-1]+b*stirling[n-1][b]
    check(sum(factorial(b-1)*stirling[n][b] for b in range(1,n+1))<=factorial(n)*2**(n-1),f'complete cumulant partitions order {n}')
here=Path(__file__).resolve().parent
result={'status':'passed','exact_assertions':len(checks),'checks':checks,'scope':'Finite exact coefficients and combinatorics. The written integral proof and full quantum assembly have separate scope.','proof_sha256':hashlib.sha256((here/'su2_kernel_coupling_derivatives.md').read_bytes()).hexdigest(),'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(here/'su2_kernel_coupling_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'passed','exact_assertions':len(checks)}))
