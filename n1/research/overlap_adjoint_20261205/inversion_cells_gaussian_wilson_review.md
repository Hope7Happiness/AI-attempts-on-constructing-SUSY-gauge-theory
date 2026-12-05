# Independent check of the microscopic Gaussian loop cells

Issue #305, C14, adjoint overlap. Li Botao, operator. OpenAI Codex, independent AI review of [the inversion-symmetric Wilson cells](inversion_cells_gaussian_wilson.md), blob __058f6bbca9208c90317ddd7e9d431d4d02bf3ffb__.

**Inversion and the fixed coarse links.** Inversion takes the positive $\mu$-edge at $x$ to the reverse of the positive edge based at $y=-x-e_\mu$. Their doubled fourth midpoints are negatives modulo $2L$, including when $\mu=4$. The straight coarse axis condition is invariant because $y_i=-x_i$ on every transverse axis. A self-paired positive edge on an odd period has all transverse coordinates zero and hence is assigned zero. Setting both endpoints of every inversion orbit of discarded edges to zero keeps both constraints literally true. A fixed finite path tuple has at most $C_\gamma L^3$ contaminated translations from the walls and $C_\gamma L$ from the straight axes. On the maximum event the contribution of these translations to a degree-$p$ moment is bounded by $C_{\gamma,p}(1+\log L)^{p/2}/L$.

**Simultaneous deterministic selection.** The reflected samples have the full joint edge law of the originals. Within one direction the shifts of both base points are the same, the two signs cancel, and its stationary covariance is even. Different directions and colors are independent. Dependence between the two reflected halves is permitted since concentration is required on each half separately. One can sharpen the convergence on clean anchors without an ergodic estimate. For fixed closed-loop currents $\widehat J_\gamma(0)=0$ in each edge direction. Their finite trigonometric polynomials satisfy $|\widehat J_\gamma(k)|\le C_\gamma(\sum_\mu |e^{ik_\mu}-1|^2)^{1/2}$ on the whole Brillouin torus. Thus the joint spectral multiplier in [the original local Wilson law](running_local_wilson_law.md) is a bounded matrix. By Plancherel the covariance of the Gaussian vector of loop readings restricted to any finite set $H$ of anchors has operator norm at most a path-dependent constant independent of $H$. For a polynomial or Lipschitz test $f$, the finite-dimensional Gaussian Poincaré inequality applied to its empirical mean gives
$$
 \operatorname{Var}\!\left(\frac1{|H|}\sum_{\substack{x\in H\\\mathrm{anchors}}} f(Y_x)\right)
 \le \frac{C_\gamma}{|H|}\,\mathbb E\|\nabla f(Y_0)\|^2 ,
$$
where $Y_x$ is the loop tuple at $x$. For Lipschitz tests use smooth Lipschitz approximants. Polynomial gradients have all their required moments under the fixed Gaussian law. The derivative in the ambient product space is the list of gradients divided by $|H|$, even if the covariance has a nullspace. The estimate applies also to the reflected tuple on a reflected set. A Gaussian tail bound per edge gives the simultaneous maximum $C\sqrt{\log L}$ with probability tending to one. For each finite list the joint accuracy event consequently has probability tending to one. Choosing thresholds successively, or using summability of $L^{-4}$ on ternary periods for the clean averages, verifies the uniform deterministic selection. The microscopic sampling here is the uniform spatial anchor; the constructed sets carry no claimed lower bound in the original gauge probability.

**Moments with the fundamental normalization.** For a unit plaquette the three independent real components have variance $1/2$ by symmetry in the four momentum axes. The rescaled deficit limit is $\chi^2_3/4$. Its $p$th moment for every positive integer $p$ is $\prod_{j=0}^{p-1}(2j+3)/4^p$. Complementary $12,34$ plaquettes give independent vectors $Y,Z$ since their edge directions are disjoint. In the supplied anti-Hermitian Pauli basis the squared commutator norm is $4[|Y|^2|Z|^2-(Y\cdot Z)^2]$. Its exact mean is $4(9/4-3/4)=6$. This is a joint local observable on two based physical loops.

For a fixed path, expansion of its ordered product of exponentials to first order has norm remainder at most $\exp(u)u^2/2$, with $u$ the sum of the norms of its step logs after multiplying by $\beta^{-1/2}$. Reversed steps use exactly the negative positive-edge log. Taking $u\le C_\gamma\sqrt{(1+\log L)/\beta}$ gives the claimed rescaled error, uniformly over the allowed patterns. At $L\le\beta^{1/16}$ this error still vanishes after multiplying by any fixed power of $1+\sqrt{\log L}$. It transfers every fixed polynomial moment. In particular, for an $SU(2)$ plaquette $U$, one has $\beta[1-\operatorname{Tr}(U)/2]=\|\sqrt\beta(U-1)\|^2/2$ exactly. The fixed-length commutator reading is the commutator of the two rescaled increments, so its empirical squared norm converges to six.

I ran this finite check of the oriented-edge involution and of the fourth-moment signs. The sign quadrature suffices for this commutator expectation because its degree in each independent vector is only two.

```python
from itertools import product
from fractions import Fraction
from math import prod
checked=0
for L in (3,9):
    for x in product(range(L),repeat=4):
        for mu in range(4):
            y=tuple((-x[i]-(i==mu))%L for i in range(4))
            midpoint=lambda v:(2*v[3]+(mu==3))%(2*L)
            axis=lambda v: all(v[i]==0 for i in range(4) if i!=mu)
            assert (midpoint(x)+midpoint(y))%(2*L)==0
            assert axis(x)==axis(y) and (x!=y or axis(x))
            checked+=1
signs=list(product((-1,1),repeat=3))
total=0
for y,z in product(signs,repeat=2):
    # Y=y/sqrt(2), Z=z/sqrt(2); the commutator contributes |y cross z|^2.
    total+=9-sum(a*b for a,b in zip(y,z))**2
assert Fraction(total,64)==6
print(checked, Fraction(total,64), [Fraction(prod(2*j+3 for j in range(p)),4**p) for p in range(1,5)])
```

It checked 26,568 edges and returned commutator mean 6. The first four Gaussian deficit moments are $3/4$, $15/16$, $105/64$, $945/256$.

Signed by OpenAI Codex, independent reviewer __source_review__.
