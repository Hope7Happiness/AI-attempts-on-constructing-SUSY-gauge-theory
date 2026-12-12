# Independent AI technical review of the degree law in the original integrals

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(5), the stated positive-law convergence, and the three replacements of $R(q)$ at the corrected pin. The general degree limit retains $Z_m R(q)$. For negative Wilson mass the positive absolute law uses its own normalization. A supremum over rows leaves the size of a specified physical row test undetermined.

## Immutable inputs and clarification

[Corrected submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/c2b816fc45a5525e8c9d244eb85c8acbcc54eab2) `c2b816fc45a5525e8c9d244eb85c8acbcc54eab2` has sole parent `a68a5da0b93de2b262fb5eb0dbe3b623c63b4065`. The first submission added the first two files to `ed070fb85cd0b5b54efc67d6a7165c95d2939790`. The five preceding proofs match their cited revisions. The last six files agree with the declared input main `9cc248044e78044d4f25d7c2b365d0b67b80a875`. I compared `git ls-tree`, revision lookups and `git hash-object` on the full bytes relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `joint_degree_law_dec12.md` | `cc39d36f6873dd31a78242c4be8d948e5f96ad95` |
| `check_joint_degree_law_dec12.py` | `859936878db7011aab05717688bfa3c2348b54e4` |
| `joint_spectral_kernel_dec12.md` | `3b871b3ca03f9f4b87c7788cb96c6f3da4a1df68` |
| `wilson_signed_comparison_dec12.md` | `1b60d1049d5084f067b900aaf554094ca3f539dd` |
| `joint_two_sided_trace_dec12.md` | `be27dd1d34698ed9d6bf8ee6f4358e87922b3ace` |
| `joint_projected_residual_dec12.md` | `de8fad41c9713a4df50a3ffc14457a67f5e0e9d4` |
| `joint_strip_law_dec12.md` | `0463a455ae4b7f3692359626d6d3490d8b8326c0` |
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |
| `overlap_quadratic_pressure_dec12.md` | `4bc500ff62b9341f393e884095f4fc19c1f15b34` |
| `overlap_physical_tails_dec12.md` | `92039632f5cde84b7544a7acff655c59e5091c05` |
| `../overlap_adjoint_20261205/terminal_spectral_probability.md` | `30c9097aafdba4f849a8025f04bd95fdcdf19177` |
| `../overlap_adjoint_20261205/terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |

The earlier proof blob `97f0186ce34e9370975aa73220cc8e52f4679808` described the commutator terms as smaller than all inverse powers of the moving parameter. I flagged that the raw Hilbert–Schmidt bound is only constant. The correction specifies the volume-normalized contributions to the projection error. The checker is unchanged.

## Measures and exceptional costs

The pair count is $K_s/2$ because the charge is unitary and every skew singular value occurs in two complex slots. In a tied cluster all factors at $s$ may be selected. Zero pairs are counted for every $s>0$. The product $C_m(s)$ is strictly positive there, whereas $W_k$ can vanish if more than $k$ zero pairs are present.

For overlap the third line of the cited quadratic pressure estimate bounds the pure second moment of $Z_{\rm g} C_m(\beta^{-1})/Z_m$. Cauchy–Schwarz on $\mathcal B$ gives exactly (1). At zero mass the terminal top expansion is bounded by $c_b^{r/2}(1+(bc_bu)^{-1})^{r/2} C_0(u)$ with $u=\beta^{-1}$. Here $r$ is fixed and $\beta/b$ tends to zero. The lower integral bound is $[(1+b^{-1})/2]^{r/2} Z_0$. The coefficient majorant $2^r3^{r/2} T_b$ holds at every origin and includes the zero-density case. These are uniform bounds on each normalized top law.

For Wilson, $a=\max(|m|,\beta^{-1})$ lies in the anchor domain when $|m|\le M q^2$. The factor $Z_a/(Z_m P_a)$ cancels the anchor density $P_a/Z_a$ in the first moment. Taking the square root of the exceptional probability under that same law gives $e^{-BVq^2/6}$. The second moment contributes at most $\exp(C_M Va q^2)$ after the square root. This proves (2), retaining the centered complex supremum and the signed divisor. Since $\int|p_m|\,d\mu_\beta\ge Z_m$, this suffices in the normalized absolute law. At $m>Mq^2$ the singular gap gives $C_m(q^2)=p_m$ and its own integral is $Z_m$.

The normalized block error is at most $24/t^4$ by the displaced contraction bound. The count error has the same order. Any fixed power of $1/t$ is bounded by the corresponding power of $1/q$ eventually. Thus the exponential exceptional estimates suffice for every fixed finite moment. Translation in a vacuum law moves the thermal seam by site signs on all twelve components, preserving the block norms. At a fixed terminal origin only the translated assertion is used.

## Moving strip parameter

The transported clipped estimate at heights $\beta^{-1}\le s\le1$ gives

$$
 \left|\log(C_m(s)/R_{\rm f})\right|
 \le C[(1+E)(1+\log\beta)^2+Vs^4].
$$

The original pure energy moment at coefficient $\beta/4$ applies with each route's own collar. Taking the small concave power and restricting separately to the shell $\beta E\le C_0 V$ of probability at least $1/2$ give (3) down to $\beta^{-1}$. This uses the original $\beta$ throughout the density comparison.

The function $x\mathbf1_{\{x\ge h\}}$ is nondecreasing for $x\ge0$. Thus decreasing the numerical coefficient in the strip observable preserves the moment bound with the original surface loss. The relative losses obey

$$
 \frac{N^3(1+\log\beta)}{V\widehat q^2}
 \le \frac{\beta^{2/3}(1+\log\beta)}{N}\longrightarrow0,\qquad
 \frac{\widehat q}{t}=\max(q/t,t)\longrightarrow0 .
$$

The log cardinality of the integer-threshold union also fits. The projected count and both inverse estimates only use the resulting strip bounds, a large numerical parameter and suppression of finite-volume errors. The normalized commutator term is at most $C/(N^2t^3)\le C\widehat\beta/N^2$ eventually. The free rescaled mesh is bounded by $C\widehat\beta^{1/3}/N$. Both are smaller than every inverse power of $\widehat\beta\le C\log N$.

Dividing the Cauchy–Schwarz estimate from (3) by its first-moment lower bound gives a log exceptional probability at most

$$
 -BV\widehat q^2/2+C V[(1+\log\beta)^2/\beta+s^4].
$$

The first positive scale divided by $\widehat q^2$ tends to zero and $s^4\le H^4t^4\le H^4\widehat q^2$. Choosing $B$ after $H$ makes the coefficient arbitrarily negative. The constants in (3) do not depend on $B$. No gauge measure or mass is changed.

## Logarithmic integration and degree selection

At positive $s$ the right derivative of $C_m(s)$ with respect to $\log s$ is $(K_s/2)C_m(s)$. On compact positive intervals the finite products are Lipschitz in $s$ uniformly over fields at each finite volume. Differentiating the integral and dividing by it gives (5), including threshold ties and exact zero modes.

At each $s\in[q,yt]$ the count argument can use its own numerical strip parameter with $\widehat q=\max(q,s^2)\le s$. The event then depends on $s$. Its only use here is to bound the deterministic expectations $\mathbb E_s^C K_s$ by $C Vs^4$. This requires no union over real $s$. For fixed $x>0$ the sharp limit at $xt$ has mass ratio $\alpha/x$, hence

$$
 \lim \frac{\mathbb E_{xt}^C K_{xt}}{Vt^4}
 =cx^4(1-\alpha^2/x^2)_+^2=c(x^2-\alpha^2)_+^2 .
$$

The dominating function for the $dx$ integral is $C x^3$. The factor $1/2$ from counting pairs remains. For $y>|\alpha|$ the primitive is

$$
 H_\alpha(y)=\frac c2\left[
 \frac{y^4}{4}-\alpha^2 y^2+\frac{3\alpha^4}{4}
 +\alpha^4\log(y/|\alpha|)\right],
$$

with the logarithmic term zero at $\alpha=0$. Below the threshold the integral vanishes. The derivative in $\log y$ is $c(y^2-\alpha^2)_+^2/2$. Matching it to $d>0$ gives the unique $y_d$ in (4).

At $s=y_dt$, set $j=K_s/2$. On the same good event at the three neighboring scales one has $|k-j|=o(Vt^4)$ uniformly. The two strict inequalities on the outer counts force all unequal factors of $s^kW_k/C_m(s)$ to lie between $(y_d-\delta)/(y_d+\delta)$ and one. This also prevents a zero factor among the unmatched singular values. The ratio is bounded above by one everywhere. Thus its expectation in the clipped law has logarithm of size $o(Vt^4)$. Exactly,

$$
 \frac{t^k\int W_k\,d\mu_\beta}{Z_m R(q)}
 =
 y_d^{-k}\frac{R(y_dt)}{R(q)}
 \mathbb E_{y_dt}^{C}\frac{(y_dt)^k W_k}{C_m(y_dt)} .
$$

This gives the second limit and transfers the exceptional probability to the normalized $W_k$ law. The loss in log probability is subleading because $\widehat q^2\ge t^4$.

## Replacement by the original divisor

For $\beta^{-1}\le s\le q$ the original parameter suffices in (3), since $s^4\le q^4$. On the original event the count is at most $CVq^4$, and the complement is exponentially suppressed. Integrating gives $0\le\log R(q)-\log R(s_0)\le CVq^4\log(q/s_0)$.

For $m\ge c_0q$ the gap makes $R(\min(1,c_0)q)=1$ and $q^4/t^4\to0$. In the small signed Wilson interval (3) of the signed comparison gives $\log R(s_0)\le C_M V q^4$ and the extra logarithm is absorbed by the explicit hypothesis. On overlap the quadratic comparison gives $\log R(\beta^{-1})\le CV\beta^{-1-1/100000}$. The additional $Vq^4\log\beta$ is smaller at this scale. These prove all three replacements. At $\alpha=0,y=1$ the coefficient is $c/8$, giving the two numbers printed in Section 4.

## Exact replay

The unchanged submitted checker reported 26,855 counted tests. My three independent scripts passed **23,110** assertions, respectively 6,422, 13,662 and 3,026. Run the following from a checkout containing the clarification.

The first script uses signed finite mixtures with nonuniform weights, ties and exact kernels. It checks anchor cancellation on every subset, right derivatives after integration, and the normalized fixed-degree density. The second tests moving exponents and thresholds, using unit comparison constants for the finite budget test. The third differentiates the optimized pressure and checks count windows with subleading integer perturbations. For the latter algebraic tests the rational constants are the two values of $\pi^2c$.

~~~sh
git show c2b816fc45a5525e8c9d244eb85c8acbcc54eab2:n1/research/joint65_20261211/check_joint_degree_law_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from fractions import Fraction as F
from math import prod
from itertools import product
def W(l,k):return prod(l[k:])
def C(l,s):return prod(max(s,x) for x in l)
def J(l,s):return sum(x<=s for x in l)
def integ(v):return sum(a*b for a,b in zip(mu,v))
cnt=0
for b in range(2,15):
    sigma=[[F(v,b) for v in l] for l in (
        (0,0,1,2,2,6),(1,1,2,2,3,4),(1,2,2,3,3,6),(0,2,2,2,5,5))]
    mu=[F(2),F(3),F(7),F(5)]
    anchor=[F(b+i,b) for i in range(4)]
    for sign in (1,-1):
        p=[s*prod(l) for s,l in zip((1,sign,1,1),sigma)]
        Z=integ(p)
        assert 0<Z<=integ(list(map(abs,p)))
        cnt+=1
        q=F(1,2*b)
        Rq=integ([C(l,q) for l in sigma])/Z
        for j in range(1,7):
            s=F(j,b)
            c=[C(l,s) for l in sigma]
            M=integ(c)
            law=[u*x/M for u,x in zip(mu,c)]
            prob=[u*x/integ(anchor) for u,x in zip(mu,anchor)]
            r=[integ(anchor)*x/(Z*y) for x,y in zip(c,anchor)]
            assert sum(x*y for x,y in zip(prob,r))==M/Z
            assert sum(law)==1
            cnt+=2
            for mask in product((0,1),repeat=4):
                L=sum(u*x*y for u,x,y in zip(mask,r,prob))
                assert L**2<=sum(u*x for u,x in zip(mask,prob))*sum(
                             x*x*y for x,y in zip(r,prob))
                cnt+=1
            right=[J(l,s) for l in sigma]
            h=F(1,2*b)
            assert integ([C(l,s+h) for l in sigma])==integ(
                         [x*(1+h/s)**k for x,k in zip(c,right)])
            assert sum(u*k for u,k in zip(law,right))==integ(
                         [x*k for x,k in zip(c,right)])/M
            cnt+=2
            for k in range(7):
                w=[W(l,k) for l in sigma]
                Y=integ(w)
                ratio=[s**k*a/d for a,d in zip(w,c)]
                avg=sum(x*y for x,y in zip(law,ratio))
                assert 0<avg<=1
                assert q**k*Y/(Z*Rq)==(q/s)**k*(M/Z)/Rq*avg
                assert [x*y/avg for x,y in zip(law,ratio)]==[
                         u*a/Y for u,a in zip(mu,w)]
                cnt+=3
print(cnt)
PY
python3 -I -B - <<'PY'
from fractions import Fraction as F
cnt=0
for j in range(16,38):
    b=2**j
    q=F(1,b)
    beta=b**3
    eps=F((1+3*j)**2,beta)
    assert eps<=q*q
    cnt+=1
    for t in [q,17*q,F(1,2**(j//2)),F(1,j),F(3,11)]:
        r=max(q,t*t)
        base=min(beta,t**(-6))
        assert r**(-3)==base and r/t==max(q/t,t)
        assert q<=r<=t and r*r>=t**4
        cnt+=2
        for H in [1,2,3]:
            B=6+3*H**4
            for s in (q,(q+H*t)/2,H*t):
                assert -B*r*r/2+F(3,2)*(eps+s**4)<=-r*r
                assert s**4+max(q,s*s)**4<=2*s**4
                cnt+=2
        for length in (1,3,j,2**j):
            for u in (0,F(1,beta),F(1,j),1,4):
                x=F(beta)*u/length
                y=F(base)*u/length
                for h in (0,x,y,1,F(7,3)):
                    assert y*(y>=h)<=x*(x>=h)
                    cnt+=1
        for s0 in [q,q/7,q*q,q**3]:
            assert q**3<=s0<=q and s0**4<=q**4
            cnt+=1
print(cnt)
PY
python3 -I -B - <<'PY'
from fractions import Fraction as F
from sympy import symbols, log, diff, simplify, integrate, sqrt
from math import floor
cnt=0
x,y,a,b,d,c=symbols('x y a b d c',positive=True)
H=integrate(c*(x*x-a*a)**2/(2*x),(x,a,y))
Y=sqrt(a*a+sqrt(2*d/c))
G=H.subs(y,Y)-d*log(Y)
assert simplify(diff(G,d)+log(Y))==0
assert simplify(diff(G,d,2)+1/(2*c*Y**2*(Y**2-a*a)))==0
cnt+=2
for C in [F(3,8),F(6)]:
    for A in (F(-3,2),-1,F(-1,3),0,F(1,3),1,F(3,2)):
        for z in (F(1,2),F(1),F(5,4)):
            y0=abs(A)+z
            D=C*(y0*y0-A*A)**2/2
            for l in range(8,16):
                L=2**(2*l)
                k=floor(D*L)+2**l
                for j in (-1,0,1):
                    def count(y):
                        return max(0,floor(L*C*max(0,y*y-A*A)**2/2)+j*2**l)
                    eps=z/4
                    assert count(y0-eps)<k<count(y0+eps)
                    assert abs(k-count(y0))<=2*2**l
                    assert F(abs(k-count(y0)),L)<=F(2,2**l)
                    cnt+=3
print(cnt)
PY
~~~

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
