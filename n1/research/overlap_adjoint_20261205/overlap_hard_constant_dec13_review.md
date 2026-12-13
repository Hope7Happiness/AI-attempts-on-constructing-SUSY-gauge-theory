# Independent technical review of the finite hard-cut constant

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Submitted proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5). No correction required.** The finite term in (2) has $+3(1-\gamma)/\pi^2$ after $3B(0)$. The collision exponent in (3) is negative and its inverse supplies the deterministic rescaling in §3. I wrote the earlier geometric transport input and reviewed several operator estimates. This review independently checks the new subtraction, collision and terminal argument.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `4bad2d64ec7c281518b6a2f71ac36542a392dacb` | `40e856f8d260616623588eb10c8843161b63ab6c` |
| Sole direct parent | `4e2e025ef0f4a82f5367ec16b5f2ff1b345bf6a7` | `6424b47570ca3903617c7548b34aae9395cd3333` |
| Hard constant | `ec5644b2b9ccdcc9c50f6aa1b906c674d021b63f` | `0e765b7f60bc35d87447119884b33428e564a49e` |

Only the first two files were added. The six direct references and nine supporting sources agree with the parent. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_hard_constant_dec13.md` | `b58cc9aed1f1dcaa9621331e62c77feb3f7a4798` | `44e4b6b9cc6cedfd7b6407797e8eaa5b0f92269bddbda0239a65f5d99676ad2b` |
| `check_overlap_hard_constant_dec13.py` | `120d7e12cddfb560904830c09cdfc5832843dd78` | `a7756d6b9877c34699c5e6f665f674496f098329c8f724571ab374eb1762f10f` |
| `overlap_hard_spectrum_dec13.md` | `7a92fa3145b3402757990191a854f5bec280cafb` | `d0d5a68de525fc5ee898ac31ce8598d23f6ca88efb17b90d21f2dd76635e7064` |
| `overlap_logarithmic_finite_part_dec13.md` | `4ad3e86fccb716f56769eb9e0758be0626cf0be3` | `0cfb08dd0f6d0754cbdd201d44d4c3178037a912236c1db6f941d26356b6f81d` |
| `overlap_kinetic_spectrum_dec13.md` | `dfae51d569e0885d108758286462073bf21f7a45` | `96e9e95d17fb26f2df0e7ba61e2f8907e4574dae283cc58f5f2feaa213416342` |
| `overlap_distinct_quartets_dec13.md` | `b4683fc32c0db5bd7b78b2511f1c6020125dda5c` | `10778065a84e9b43fa1f38a37289ac387866eca026250f476f19b9995e0d663b` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `overlap_single_count_dec13.md` | `dd634aa66963605fcc98ab3f9f528c26b4c78c89` | `cd1b0802c5bf7f5d194f7599661afe547b11ca254364e7a77ca9ae73a05af3ad` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_localized_columns_dec13.md` | `5a98241b16507c1db99ee7a0ab65eb970a013eee` | `4d8f360f83a9f5b0d5d9b34d431dcd477f866cf661c2fb43df327c7d3dcb68ba` |
| `overlap_local_spectral_law_dec13.md` | `e027e94043b32e7aaa3c0246715e8f3a5df6ae71` | `fbcc113e796fcbd7c01964f68812e10d9c1beac4b65de214403b04a7c5d5afe0` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` | `c64c2a0869c3cdec9ba412ea789faab633e0c2ca133c820be9587e15aa597e5f` |
| `overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` | `cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1` |
| `overlap_first_mark_inverse_dec13.md` | `e9a2cf1ef15e971efda334607664b083d1acb117` | `552afd1a013412333bf47fc6458bd0baf64fc8bc750d9faae2346c2b6aaf480e` |
| `overlap_two_sided_counts_dec13.md` | `0eeb6135d6be34c96628ee3cb760d2d26f2ae571` | `2a8942993017310bd7c0f84ce5add78090ebb9d6e62725d11d5f7b6a6899f177` |
| `free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | `4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |

## Cells and the Fourier boundary

Keep $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a fixed compact positive interval, $u_0=\sqrt{\log\beta/\beta}$ and $q=(\log\beta)/\sqrt\beta$. Use the original thermal adjoint half overlap with periodic gauge and spatial spin, antiperiodic time, positive Majorana exponent and smooth collar. First take $u_0\le h\le t_0/2$ as in hard spectrum. Write $s(p)=|D_{\rm f}(p)|$ on $Q=[-\pi,\pi)^4$, $F_0=(s^{-2}-1)^2$ off zero. The sampled function $F_0\mathbf1_{s>h}$ is assigned zero through $h$.

From free anchor §1 the squared symbol is analytic with unique zero at the origin. At radius $r=|p|$ it satisfies $s^2=r^2/4+O(r^4)$ uniformly in direction, with radial and angular derivatives of the remainder bounded by $C r^3$ and $C r^4$ respectively. Hence $\partial_r s=1/2+O(r^2)$ and $|\nabla_\omega s|\le C r^3$ on directions $\omega$ of the unit three-sphere. For small $t_0$ the surface $s=h$ has a single radius on each ray, differing from $2h$ by at most $Ch^3$ and with angular gradient bounded by $C h^3$ by implicit differentiation. Its area is at most $C h^3$.

The thermal cells have side $2\pi/N$, center shifted by half a step in time, and wrap on the momentum torus. As $Nh\ge Nu_0\to\infty$, those touching the jump lie in $|s-h|\le C/N$ by the Lipschitz property. Radial integration gives volume at most $C h^3/N$, including cells with center precisely on the jump. Multiplication by $C h^{-4}$ bounds their $L^1$ cost by $C/(Nh)$. For other cells in the support, the derivative bound $|\nabla F_0|\le C r^{-5}$ on one periodic cell varies in its majorant by at most a constant factor because $r\ge ch$. The remaining cost is bounded by

$$
 \frac C N\int_{ch}^{2\pi} r^{-5}r^3\,dr\le\frac{C'}{Nh}.
$$

For centered integer displacement $z$, put $\widehat f(z)$ for the integral of $e^{\mathrm i p\cdot z}F_0\mathbf1_{s>h}$ with measure $d^4p/(2\pi)^4$. If $z\ne0$ integrate in a component with $|z_i|\ge |z|/2$. Opposite faces cancel since $z$ is integral. The inner boundary and the derivative give

$$
 |z_i|\,|\widehat f(z)|
 \le C h^3 h^{-4}+C\int_{ch}^{2\pi} r^{-2}\,dr\le C'/h .
$$

In particular the jump contributes a surface term. The cell integral of the step function equals the thermal sum $G_h^>(z)$ times the product $a(z)$ of $\sin(\pi z_i/N)/(\pi z_i/N)$ over the four axes, extended by one at zero. For $|z_i|\le N/2$ this product is at least $(2/\pi)^4$, and $|1-a(z)|\le C|z|/N$. Thus

$$
 |G_h^>(z)-\widehat f(z)|
 \le a(z)^{-1}\left[\frac C{Nh}+|1-a(z)|\,|\widehat f(z)|\right]
 \le\frac{C'}{Nh}.
$$

At zero the second term vanishes. Both centered representatives at a half-period tie are covered, with the true thermal sign in the grid sum.

## Subtraction and the constant at zero

Use $u=|p|^2/4$, $M_0(p)=(1+u)e^{-u}/u^2$, and $B(z)$ of logarithmic subtraction (1). The combined integrand $F_0-\sum_{k\in\mathbb Z^4\ {\rm reciprocal\ lattice}}M_0(p+2\pi k)$ is bounded by $C(1+r^{-2})$ by the expansion above and summability of the shifted Gaussians. In the difference $\widehat f(z)-B(z)$ the combined residual on $s\le h$ occurs with a minus sign. Its absolute integral costs at most $Ch^2$. Extending all the nonzero shifts from $s>h$ to the whole cube costs $Ch^4$. For the central $M_0$, replacing $s>h$ by $r>2h$ costs at most $Ch^3 h^3 h^{-4}=Ch^2$ by the area, radius error and integrand bound. All these estimates are uniform in $z$.

The reciprocal translates unfold without phases for integer $z$, and only the central cube meets $r\le2h$. With $\Phi$ the directional average of the phase as in §1, the measure is

$$
 \frac{2\pi^2}{(2\pi)^4}(2\sqrt u)^3\,\frac{du}{\sqrt u}=\frac{u\,du}{\pi^2}.
$$

The remaining coefficient is therefore $\pi^{-2}\int_{h^2}^\infty\Phi(2\sqrt u|z|)(1+u)e^{-u}\,du/u$. This proves the replacement (1). In the translated-block estimate the scalar error costs at most twelve times its modulus, since the signed spin-color transport is unitary.

At $z=0$ and $x=h^2$ the integral before division by $\pi^2$ equals

$$
 \int_x^\infty e^{-u}\frac{du}u+e^{-x}
 =-\log x-\gamma+1+
 \int_0^x\frac{1-(1+u)e^{-u}}u\,du .
$$

This follows by the integral definition of Euler's constant in logarithmic subtraction §4 or by matching the derivative and limit. The remainder is between zero and $x^2/4$ since $1-(1+u)e^{-u}=\int_0^u t e^{-t}\,dt$. The $Ch^2$ error from the lattice subtraction still remains. Hard spectrum (4) compares $S_2(h)/V$ with $3G_h^>(0)$ to error $C u_0/h$. The factor is $12/4=3$ from slots per site and per quartet. Thus the logarithmic term is $6\log(1/h)/\pi^2$ and the constant is $C_*=3B(0)+3(1-\gamma)/\pi^2$, proving (2).

## Distinct draws at the physical count

For the rest use the hard estimate at $h=q$, which lies in its range eventually. Set $w_i=(1-v_i)/v_i$ on $v_i>q^2$ and zero elsewhere, $S_l=\sum_{i\ {\rm quartets}}w_i^l$ for $l=1,2,3$. On the distinct-quartet event $S_1/V=\alpha_N+O(\varepsilon)$ with $\alpha_N$ the free odds per volume bounded above and away from zero, $\varepsilon=(\log\beta)^3/\beta$, and $S_3/V\le C/q^2$. The last bound follows by summing $C t^4 t^{-6}$ in doubled singular bands from $q$.

For $b=N/32$, $x_b=2/(b+1)$ and $K=\lfloor V\alpha_N x_b^2\rfloor$, one has $c\sqrt V\le K\le C\sqrt V$. This is below the coefficient-law ceiling and $K/(Vq^2)\to0$. I checked the logarithmic estimate of distinct quartets (4) directly. Under the product-weight law on sets of $j$ labels, let $M_j$ be the expected sum of selected weights as in that proof. Counting extensions gives

$$
 \frac{(j+1)e_{j+1}(w)}{S_1 e_j(w)}=1-\frac{M_j}{S_1},
 \qquad 0\le M_j\le j/q^2\le S_1/2\quad(0\le j<K).
$$

This ensures positivity successively. Removing one label $i$ gives inclusion probability $j w_i\Pr_{j-1}(i\ {\rm absent})/(S_1-M_{j-1})\le2j w_i/S_1$. Thus $M_j\le 2j S_2/S_1$. Subtracting $j S_2/S_1^2$ from $M_j/S_1$, the denominator change costs $4j^2 S_2^2/S_1^4$ and previously included labels at most $4j^2 S_3/S_1^3$. Also $(M_j/S_1)^2\le4j^2 S_3/S_1^3$ since $S_2^2\le S_1 S_3$. Applying $-x-x^2\le\log(1-x)\le-x$ on $[0,1/2]$ and summing gives

$$
 \left|\log\frac{K!e_K(w)}{S_1^K}+\binom K2\frac{S_2}{S_1^2}\right|
 \le C K^3 S_3/S_1^3\le C'/(\sqrt V q^2).
$$

For the prefactor let $v=V\alpha_N x_b^2$ and $\theta=v-K\in[0,1)$. Then

$$
 \frac{Vx_b^4}2-\frac{\binom K2}{V\alpha_N^2}
 =\frac{(1+2\theta)v-\theta(1+\theta)}{2V\alpha_N^2}
 \in\left[0,\frac{3x_b^2}{2\alpha_N}\right],\qquad
 Vx_b^4=\left(\frac{64b}{b+1}\right)^4.
$$

Inserting $S_1/V$ changes the bounded prefactor by at most $C\varepsilon$. Multiplication by $S_2/V$ costs the further factor $C\log(1/q)$ in this error and in replacing $Vx_b^4$ by $64^4$. By (2) the remaining error is at most $C[u_0/q+q^2+(Nq)^{-1}]$. The full error including the collision bound is at most $C(\log\beta)^{-1/2}$ since $u_0/q=(\log\beta)^{-1/2}$. This proves (4). Subtracting its main term in the logarithm gives

$$
 \log\frac{K!e_K(w)}{S_1^K}
 =\frac{3\cdot64^4}{\pi^2}\log q-\frac{64^4 C_*}2
       +O((\log\beta)^{-1/2}),
$$

which gives exactly the sign and multiplicative constant of (3).

## Both events and the terminal experiment

Use the intersection of the rectangle event of hard spectrum and the geometric event of distinct quartets. Rectangle moments §1 gives failure at most $\exp(-V\beta^{-1-1/440})$ under each stated law. The geometric event has pure failure at most $\exp(-B V q^2)$ for fixed sufficiently large $B$ by geometric transport §1 and localized columns §1. Coefficient laws (2)–(3) transfer the latter to at most $\exp[-B V q^2/2+CV\beta^{-221/220}]$ in the sea and coefficient probabilities. For the massless terminal top the mark covariance identity gives $p_0\le H_U(1,0)\le p(x_b1)$. Hence transferring from the sea at $x_b$ costs a factor at most $Z_{x_b}/Z_0$ as in local spectral law §5. Its logarithm is bounded by

$$
 C V(x_b^2+x_b/\beta+\beta^{-221/220})=o(V\beta^{-1-1/440}).
$$

The union of failures thus costs at most $2\exp(-cV\beta^{-1-1/440})$ in each law. On it the probability in (3) is between zero and one with the stated convention at $S_1=0$. Its scaling costs only $\exp[(3\cdot64^4/\pi^2)\log(1/q)]$. This proves the mean absolute version of (3) as well.

In the single-count application $h$ is now the lower threshold $c_0/b\le h\le q$. All high weights still use $q$. The terminal rank is $r=12\cdot32^4$, $d=r/4$, $R=r/2$, $s_b=(1+b^{-1})/2$ and $T_b=s_b^R H_U(1,0)$. Let $W$ be the original clipped weight, $W_1$ its first-sum version. On the intersection, the first log term costs $C K\varepsilon$ and the quadratic term $C\log(1/q)$. Both logarithms before clipping therefore have magnitude less than $K\sqrt\varepsilon$ eventually. To use single count (2) multiply $W_1$ by

$$
 \exp\!\left\{\frac{64^4}2
       \left[\frac6{\pi^2}\log(1/q)+C_*\right]\right\}.
$$

Call the resulting weight $\widetilde W_1$ here. The plus sign compensates the omitted positive term in $\log W$. By (4), $\widetilde W_1/W=1+O((\log\beta)^{-1/2})$ on the intersection. The factor containing $S_1$ itself has been kept exactly.

For a fixed allowed low count $j\le d$, the unnormalized $K$-mark mass on $\mathcal A,l=j$ equals $p_{2j,h}e_{K-j}(w)$ pointwise. This forbids every mark in $h^2<v_i\le q^2$ and keeps all other labels, including forced zeros. Distinct quartets (6) follows by the preceding extension bound at $K-j$ since the difference of quadratic exponents costs at most $C_d\log(1/q)/\sqrt V$ and each factor $(K-a)/S_1$ for $0\le a<j$ is $x_b^2[1+O_d(\varepsilon)]$. Therefore

$$
 \frac{K!}{(V\alpha_N)^K}\widetilde W_1 e_{K-j}(w)
 =x_b^{2j}[1+O_r((\log\beta)^{-1/2})].
$$

For $M_j(f),I_j(f)$ now in the notation of single count §2 use $\widetilde W_1$ in the former. Off the intersection use the original $\pi_K$ for $M_j$ and $p_{2j,h}\le p_{2j}$ with $\pi_j$ for $I_j$, before conditioning on any outcome. Indeed $K!/(V\alpha_N)^K\le1$ and

$$
 \frac{P_{2a}}{Z_0}\le x_b^{-2a}\frac{Z_{x_b}}{Z_0}
 \quad (0\le a\le K).
$$

Both $2K\log(1/x_b)$ and $K\sqrt\varepsilon+C\log(1/q)$ are $o(V\beta^{-1-1/440})$, as is the pressure cost above. Thus for every gauge test $0\le f\le1$,

$$
 |M_j(f)-I_j(f)|\le C_r(\log\beta)^{-1/2} I_j(f)
       +\exp(-c' V\beta^{-1-1/440}).
$$

By massless visibility (4), $0\le Y_j\le1$ for the actual terminal acceptance of single count §1, with $Y_0=1$. Thus $I_0(1)=1$ and $\sum_{0\le j\le d\ {\rm low\ counts}}I_j(Y_j)\ge1$. Summing the comparison with tests $fY_j$ gives the relative error for their total and, by positive normalization, total variation error $C_r(\log\beta)^{-1/2}$. The zero outcome alone gives this same error from the vacuum. The exact conditional probability is

$$
 \Pr_{\rho_1}(l=0\mid{\rm accepted})
   =\frac{M_0(1)}{\sum_{0\le j\le d\ {\rm low\ counts}}M_j(Y_j)} .
$$

The common deterministic rescaling cancels. In massless visibility §4 the compressed high source has norm at most $1/h$. Turning it on along the anti-Hermitian path in that determinant gives inverse norm at most one, so the derivative of log modulus costs $r x_b/(2h)$ including the square root. The resulting factors $e^{\pm r x_b/(2h)}$ persist by continuity of the undivided polynomials at singular fields. Hence the log of $\int T_b\,d\mu_\beta/(s_b^R Z_0)$ differs from the log of the accepted target sum by at most $r x_b/(2h)$. Adding the conditional log gives (5). The additional total variation cost for the top law is at most $e^{r x_b/h}-1\le C_{r,c_0} x_b/h$ since $x_b/h\le2/c_0$. No uniform positive lower bound for that conditional probability follows.

## Reproduction

Bash at the repository root, Python 3.13.2 and SymPy 1.14.0.

```sh
set -eo pipefail
rev=ec5644b2b9ccdcc9c50f6aa1b906c674d021b63f
base=4bad2d64ec7c281518b6a2f71ac36542a392dacb
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in overlap_hard_constant_dec13.md check_overlap_hard_constant_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_hard_constant_dec13.py" | python3 -I -B -
```

```text
ec5644b2b9ccdcc9c50f6aa1b906c674d021b63f 0e765b7f60bc35d87447119884b33428e564a49e 4e2e025ef0f4a82f5367ec16b5f2ff1b345bf6a7
A	n1/research/overlap_adjoint_20261205/check_overlap_hard_constant_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_hard_constant_dec13.md
b58cc9aed1f1dcaa9621331e62c77feb3f7a4798
44e4b6b9cc6cedfd7b6407797e8eaa5b0f92269bddbda0239a65f5d99676ad2b  -
120d7e12cddfb560904830c09cdfc5832843dd78
a7756d6b9877c34699c5e6f665f674496f098329c8f724571ab374eb1762f10f  -
Overlap hard constant: 3270 exact checks passed
```

The first independent test uses the exact radial Jacobian, the hard primitive and the even moments of a uniform coordinate on the unit three-sphere. It expands the free symbol along rational unit rays. For the grid test $X=e^{\mathrm i\pi/N}$ so $X^N=-1$. In this polynomial quotient the two endpoint phases of each cell give exactly the center phase times $X^z-X^{-z}$ in one coordinate. The same sum is checked by summing the jumps at consecutive faces. This tests the cell identity in each direction separately, including both centered ties and the temporal half-step.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from sympy import symbols,pi,exp,expint,EulerGamma,log,series,diff,simplify
from sympy import Rational as Q, factorial as fac
t=Counter()
def ck(k,b):
    assert b,k
    t[k]+=1
u,x,r=symbols('u x r',positive=True)
rad=2*pi**2*(2*u**Q(1,2))**3*diff(2*u**Q(1,2),u)/(2*pi)**4
ck('radial',simplify(rad-u/pi**2)==0)
E=expint(1,x)+exp(-x)
ck('primitive',simplify(diff(E,x)+(1+x)*exp(-x)/x)==0)
ck('constant',simplify(series(E,x,0,4).removeO()-
    (1-EulerGamma-log(x)+x**2/4-x**3/9))==0)
moment=Q(1)
for j in range(19):
    ck('angular',moment/fac(2*j)==1/(4**j*fac(j)*fac(j+1)))
    moment*=Q(2*j+1,2*j+4)
for w in [(1,0,0,0),(Q(3,5),Q(4,5),0,0),(Q(1,2),)*4,
          (Q(1,3),Q(2,3),Q(-2,3),0)]:
    ck('direction',sum(x*x for x in w)==1)
    a=[(r*x)**2/2-(r*x)**4/24+(r*x)**6/720 for x in w]
    den=1+2*sum(a[i]*a[j] for i in range(4) for j in range(i))
    v=series((1+(sum(a)-1)/den**Q(1,2))/2,r,0,7).removeO()
    ck('symbol',series(v,r,0,4).removeO()==r**2/4)
    ck('radial slope',series(diff(v**Q(1,2),r),r,0,2).removeO()==Q(1,2))
    M=(1+r**2/4)*exp(-r**2/4)/(r**2/4)**2
    ck('cancellation',series(r**2*((1/v-1)**2-M),r,0,1).removeO().is_finite)
def ring(terms):
    out=[0]*n
    for k,a in terms:
        q,j=divmod(k,n)
        out[j]+=(-a if q%2 else a)
    return out
for n in (4,6,8,10,16):
    for shift in (0,1):
        p=[2*j+shift-n for j in range(n)]
        for h in (0,1,2,n//2):
            a=[(j*j+2*j+5 if abs(j)>h else 0) for j in p]
            for z in range(-n//2,n//2+1):
                b=ring([((j+l)*z,x*l) for j,x in zip(p,a) for l in (-1,1)])
                c=ring([((j+1)*z,a[i]-a[(i+1)%n]) for i,j in enumerate(p)])
                f=ring([(j*z,x) for j,x in zip(p,a)])
                g=ring([(i+l*z,x*l) for i,x in enumerate(f) for l in (-1,1)])
                ck('boundary',b==c)
                ck('cell factor',b==g)
                if z==0:
                    ck('zero',f[0]==sum(a) and not any(f[1:]))
                if z==n//2:
                    ck('tie',f==ring([(-j*z,(-1)**shift*x) for j,x in zip(p,a)]))
print(dict(t),sum(t.values()))
PY
```

```text
{'radial': 1, 'primitive': 1, 'constant': 1, 'angular': 19, 'direction': 4, 'symbol': 4, 'radial slope': 4, 'cancellation': 4, 'boundary': 392, 'cell factor': 392, 'zero': 40, 'tie': 40} 902
```

The next test brackets the logarithm of the distinct probability by rational sums of the step bounds, including zero weights. It checks the exact physical floor error, perturbations of the first sum and the sign of the scaled logarithm.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from math import comb,factorial
from sympy import symbols,pi,log,expand
t=Counter()
def ck(k,v):
    assert v,k
    t[k]+=1
for n in (31,67,129):
    for seed in range(8):
        w=[(i*i+3*i*seed+7*seed+2)%11 for i in range(n)]
        S,B,C=[sum(x**j for x in w) for j in (1,2,3)]
        kmax=S//(2*max(w))
        e=[1]+[0]*kmax
        for x in w:
            for j in range(kmax,0,-1):
                e[j]+=e[j-1]*x
        ck('Cauchy',B*B<=S*C)
        product=Q(1)
        lower=upper=Q(0)
        for k in range(1,kmax+1):
            z=Q(k*e[k],S*e[k-1])
            ck('extension',Q(1,2)<=z<=1)
            product*=z
            ck('probability',product==Q(factorial(k)*e[k],S**k))
            x=1-z
            lower-=x+x*x
            upper-=x
            main=Q(comb(k,2)*B,S*S)
            err=Q(16*k**3*C,S**3)
            ck('log bracket',-err<=lower+main<=upper+main<=err)
            if k>=3:
                for d in (1,2,3):
                    ck('shifted count',Q(factorial(k)*e[k-d],S**k)==
                       Q(factorial(k),factorial(k-d)*S**d)*
                       Q(factorial(k-d)*e[k-d],S**(k-d)))
for i in range(1,24):
    b=3**i
    V=(32*b)**4
    x=Q(2,b+1)
    for a in (Q(1,11),Q(5,7),Q(21,10)):
        v=V*a*x*x
        K=int(v)
        d=v-K
        CK=Q(comb(K,2),V)/a**2
        ck('floor',V*x**4/2-CK==((2*d+1)*v-d*(1+d))/(2*V*a*a))
        ck('volume',V*x**4==Q(64*b,b+1)**4)
        for e in (Q(-1,4),Q(0),Q(1,7),Q(1,4)):
            ck('odds perturbation',abs(CK/(1+e)**2-V*x**4/2)
               <=3*x*x/a+2*V*x**4*abs(e))
q=symbols('q',positive=True)
c=symbols('c',real=True)
L=64**4*(6*log(1/q)/pi**2+c)/2
ck('sign',expand(-L-3*64**4*log(q)/pi**2+64**4*c/2,log=True)==0)
print(dict(t),sum(t.values()))
PY
```

```text
{'Cauchy': 24, 'extension': 498, 'probability': 498, 'log bracket': 498, 'shifted count': 1350, 'floor': 69, 'volume': 69, 'odds perturbation': 276, 'sign': 1} 3283
```

The last model uses fields with forced marks, forbidden marks, a gap and a vanishing high sum. It enumerates the initial subsets and retains two low coordinates in the acceptance numerator. The clipping factor and common scalar are rational stand-ins for checking normalization, including a multiplicative perturbation before conditioning.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import prod
t=Counter()
def ck(k,v):
    assert v,k
    t[k]+=1
def mass(v,S):
    return prod(1-x if i in S else x for i,x in enumerate(v))
def elem(w,k):
    return sum(prod(w[i] for i in S) for S in combinations(range(len(w)),k))
A=[[0,1,2,4,5,7,10,13,16],[0,0,1,4,6,9,11,13,14],
   [1,1,3,4,5,6,7,8,9],[1,2,3,4,8,10,11,12,13],[1,2,3,4,4,4,4,4,16]]
fields=[[Q(i,16) for i in row] for row in A]
I=range(9)
d=2
for k in (3,4,5):
    for h2 in (Q(1,16),Q(1,8),Q(1,4)):
        rows=[]
        for u,v in enumerate(fields):
            lows={i for i in I if v[i]<=h2}
            gap={i for i in I if h2<v[i]<=Q(1,4)}
            highs={i for i in I if v[i]>Q(1,4)}
            w=[(1-v[i])/v[i] for i in highs]
            S=sum(w)
            W1=min(Q(3,2),max(Q(2,3),Q(3)/S))**k if S else Q(3,2)**k
            if not S:
                ck('zero odds',W1==Q(3,2)**k)
            for j in range(d+1):
                low=sum(mass(v,T) for T in combinations(lows,j))
                accepted=sum(mass(v,T) for T in combinations(lows&{0,1},j))
                y=Q(1) if not j else (accepted/low if low else Q(0))
                ck('contraction',0<=y<=1 and y*low==accepted)
                law=sum(mass(v,T) for T in combinations(I,k)
                          if not gap.intersection(T) and len(lows.intersection(T))==j)
                ck('disintegration',law==low*elem(w,k-j))
                if j==0:
                    ck('vacuum',low==prod(v))
                rows.append((u,j,y,(u+1)*law*W1))
        def totals(a):
            m=sum(a)
            z=sum(x for x,(_,j,_,_) in zip(a,rows) if j==0)
            y=sum(x*r[2] for x,r in zip(a,rows))
            ck('positive',0<z<=y<=m)
            return z/y,[x*r[2]/y for x,r in zip(a,rows)],[x/m for x in a]
        a=[r[3] for r in rows]
        p,f,g=totals(a)
        D=Q(5,3)**(2*k)
        ck('rescaling',totals([x*D for x in a])==(p,f,g))
        for eps in (Q(1,3),Q(1,11),Q(1,101)):
            b=[x*D*(1+(-1)**i*eps) for i,x in enumerate(a)]
            r,F,G=totals(b)
            ck('conditional ratio',(1-eps)/(1+eps)<=r/p<=(1+eps)/(1-eps))
            for x,y in ((f,F),(g,G)):
                ck('TV',sum(abs(s-t) for s,t in zip(x,y))/2<=eps/(1-eps))
print(dict(t),sum(t.values()))
PY
```

```text
{'contraction': 135, 'disintegration': 135, 'vacuum': 45, 'zero odds': 9, 'positive': 45, 'rescaling': 9, 'conditional ratio': 27, 'TV': 54} 459
```

There are 4,644 independent checks and 3,270 submitted checks, for 7,914 total. The finite models supplement the analytic proof. This is an internal AI review without external human refereeing or formal certification. No milestone or score changes.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
