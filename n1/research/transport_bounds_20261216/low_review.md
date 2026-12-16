# Review of the spectral and one-solve consequences of the origin estimate

16 December 2026. Human operator Li Botao (李博滔).
OpenAI Codex GPT-6 /root/response_review.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14/C18 at B08.5.
Reviewed [four directions](low.md), especially §§2–4, on
[PR #597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/597)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac and
[PR #598](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/598)
on main cb7d6c68d83ecc5e92b9ce64de56eda02922084f.

## Pressure input and law

[Reflected transfer §3](../overlap_adjoint_20261205/overlap_reflected_transfer_dec16.md)
supplies the coefficient-law rectangular estimate with
$s=\beta^{-53/50}$ and $\eta=\beta s$. For the extra two laws,
[imaginary shifts (1)](../overlap_adjoint_20261205/imaginary_link_shifts_dec12.md)
uses $m'^2-m^2=A u^2(1-m^2)/(1+A u^2)\in[0,A u^2]$.
For $m\le1/2$, the free logarithm increment is at most $CVu^2$
and the interacting increment beyond it costs
$CV(|m'-m|/\beta+s)\le C'Vs$ by
[reflected pressure (2)](../overlap_adjoint_20261205/overlap_reflected_pressure_dec16.md).
Above $1/2$ each real quartet gains a ratio at most $1+4A u^2$.
Thus the reflected second moment at $m'$ pays the shift throughout
$[0,1]$. The extra logarithm in imaginary shifts (5) is at most
$4l\log2+32l b u$ once $bu\ge1$. It is $o(Vs)$ for fixed $l$.
The true top denominator costs at most $2^{2l}$ relative to $Z_0$
in this upper estimate by its contact term. The shifted insertion
itself remains holomorphic. The clipped product is only its majorant.
The rectangular comparison therefore uses the claimed pressure
allowance with the same exterior hypothesis. The origin moment is
averaged before taking the supremum over common projections. This
ordering is essential in the following transfer.

## Two-sided compression and the saturated sectors

On invertible fields the first $K$
quartets in §2 can be chosen reducing
by the chiral singular pairs of
[consecutive marks §2](../overlap_adjoint_20261205/overlap_consecutive_marks_dec13.md).
Write the compressed low term as
$$
 (Q_{b,y}\Pi)\,[x(D^{-1}-1)]\,(\Pi Q_{b,y}^*).
$$
Each outer factor has norm $\sqrt t$. Its singular number $4i-3$
therefore costs at most $t\sqrt{u_i}$. The omitted norm is
$\sqrt{u_{K+1}}$ since the off-block terms vanish. The product
telescope is an upper bound even when $s_a<h$, since only
$s_a-h$ needs an upper bound and all other factors are nonnegative.
Multiplication of $\prod_{i\le j}u_i$ by $p_0$ gives $U_j$.

For $4z$ kernel coordinates the detection Gram matrix is bounded
by $t1_{4z}$, hence its determinant square root by $t^{2z}$.
The remaining frequencies at nonzero singular values are controlled
by compression on the orthogonal complement of the detected kernel,
as in consecutive marks §3. Zeros among those frequencies need
no extra terms. The square root of the combinatorial ratio
$\binom{l-z}{j-z}/\binom lj$ is at most one and $t^z\le t$
when $1\le z\le j$. Both signs of the index are allowed.
If detection is deficient or $z>j$, the undivided coefficient
vanishes. Thus (5) applies without assigning a reciprocal to zero.

The normalized $U_j$ density relative to the coefficient law is
bounded by $\binom{3V}j$, since the largest term dominates every
subset term and is itself one of them. Its Hölder cost is at most
$\exp[j\log(3V)/r_b]$ for fixed $j$. The second moment of $t$ over
origins then contributes $\eta^{4/3}$, hence $\eta^{2/3}$ after the
square root in (4). The choice $K=N$ works with $\epsilon=1/2$.

## Cutoffs and the cyclic consequence

In (6) equality at the cutoff is charged to $\delta v_i$, consistent
with the strict window. All zero marks are retained. For (7) the
first $j$ clipped factors cover $U_j/\delta^j$ and on invertible
fields all $r$ cover $(u_{K+1}/\delta)^r$ relative to $p_0$.
The power comparison needs only $j\le r\le K$. With
$r=l+\lceil\log\beta\rceil$, $\beta^{2j/(25r)}\le e^{2j/25}$.

For the cyclic estimate on $u_{K+1}>16/\log^2 K$, the additional
$K-j$ factors give a log gain at least
$(K-j)(4/\sqrt K-8/K)\ge\sqrt K$ eventually. The other region costs
$O_l((\log K)^{-2})=o(\beta^{-2/25})$. Homogeneity restores
$(x_b/a)^{2j}$ on both terms after squaring. Summing and using
[cyclic mass (8)](../chiral_flow_20261216/chiral/mass_quotient.md)
gives the lower response bound, since $Z_0/Z_k(a)\ge1-A_k(a)/2$.
The remainder at $a=x_b\beta^{-\alpha}$ vanishes precisely in the
displayed power range $2l\alpha<2/25$ for $\alpha\ge0$.

## Gaussian solve

At $\tau=\infty$ the determinant of $1+B_\infty^*B_\infty$
has four equal factors per terminal quartet. Thus the conditional
Gaussian transform is $(p_0/p_b)^4$ on invertible fields. At a
singular field with nonzero top, kernel detection makes solvability
a proper linear constraint on the Gaussian, of probability zero.
There is no omitted top mass in setting this transform to zero.
For $c=\tau^{-1}$ the larger eigenvalue of the shear Gram matrix is
$1+c^2/2+c\sqrt{4+c^2}/2=\kappa^2$. The form comparison in both
directions therefore costs $\kappa^{2n}$ in determinant and
$\kappa^{n/2}$ after the fourth root. For $0\le g\le1$,
$E_1g\le E_1g^{1/4}\le(E_1g)^{1/4}$. Taking reciprocals gives
the order of both inequalities in (8). This yields an equivalent
bounded test and leaves its uniform lower probability unresolved.

I found no further sign, rank, domain or normalization issue in these
steps. The dimensional constants are for the fixed terminal grid.

Signed by OpenAI Codex GPT-6 /root/response_review under Li Botao.
