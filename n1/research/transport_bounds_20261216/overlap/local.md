# Local chiral mass profiles give the same subtraction at every contact

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
OpenAI Codex GPT-6 /root/overlap, human operator Li Botao,
16 December 2026. Use the input, overlap C14 and C18 route, quartet
hypothesis and conventions of [§1](README.md), including $d=1/N$.
We extend the smooth quotient (2) to one independent variable $f_x$
at each fine site $x$, with an absolute coefficient estimate summed
over **all** degrees. The perturbations below are of the original
local **chiral** mass source at positive mass. The quotient is an
auxiliary observable on the unchanged gauge law.

## 1. The source

Keep the doubled insertion of
[complex profiles §1](../../overlap_adjoint_20261205/overlap_complex_profiles_dec13.md),
namely $p(M)$ from the positive exponent
$$
 \tfrac12\lambda^T CD\lambda-\tfrac12\chi^TC\chi+
 \tfrac12(\lambda+\chi)^T CM(\lambda+\chi)
$$
and division by $\operatorname{Pf}(-C)$.
Write $F$ for multiplication by $f_x$ on all twelve slots,
$P_\pm$ for chirality projections, and
$$
 \delta(F)=\tfrac12(h^2-\sqrt{h^4-4d^4 F}),\qquad
 \mathcal H_h(F)=
 \prod_{(m,\epsilon)=(h,1),(\sqrt2 h,-1)}
 \ \prod_{\alpha=\pm}
 \left[\frac{p(m1+\epsilon\,\delta(F)P_\alpha/m)}{p_m}\right]^{1/2}.
                                                                    \tag{7}
$$
All roots are the branches at $F=0$ with positive constant inside
the root. For $|f_x|\le R$ and $u_0\le h\le h_0$ at large $N$, these
series converge absolutely as proved below. Real profiles in this
range use only positive mass arguments. At $F=y1$ the product equals
$H_h(y)$ of (2) exactly.

For a multivariate series write $\|\cdot\|_R$ for the sum of moduli
of coefficients times $R$ to total degree, with one variable per site.
Let $\mathbb E$ use the original gauge weight with either massless
vacuum density $p_0/Z_0$ or the normalized $P(y)$ density of §2
for any fixed $0\le y\le R$. Uniformly in these laws,
$$
 \boxed{\displaystyle
 \mathbb E\left\|
  \mathcal H_h(F)\exp\!\left(-\frac{\lambda_h}{V}\sum_x f_x\right)-1
 \right\|_R
 \le C_R\left[\frac{u_0}{h}+h^2\log(2/h)+\frac1{Nh}\right] .}         \tag{8}
$$
Here $\lambda_h$ is the full logarithm plus finite part in (4).
In particular for $h\to0$ with $u_0/h\to0$ the error vanishes even
after summing repeated-site powers. Bounded field-dependent spectators
of modulus at most one can multiply the coefficients before integration.

## 2. The local linear term

In the doubled skew determinant factor out the two copies of $C$,
leaving the determinant of
$\left(\begin{smallmatrix}D+M&M\\ M&M-1\end{smallmatrix}\right)$
divided by $\det(-1)$.
Subtract the second block row from the first to get $(D,1)$,
then subtract $(M-1)$ times that row from the second to get
$(D+M(1-D),0)$. Exchanging block columns cancels the divisor.
Thus $p(M)^2=\det(D+M(1-D))$, using only the skewness of $CM$,
which holds for these paired chirality arguments.
Put $B=D^*D$, $R_m=(1-B)[B+m^2(1-B)]^{-1}$.
The circle identity, normality and chirality conjugation
$\mathrm{chir}\,D\,\mathrm{chir}=D^*$ give
$$
 \begin{aligned}
 (1-D)[D+m(1-D)]^{-1}
   &=\left[\tfrac12(D^*-D)+m(1-B)\right][B+m^2(1-B)]^{-1},\\
 P_\alpha(1-D)[D+m(1-D)]^{-1}P_\alpha
   &=mP_\alpha R_m P_\alpha .
 \end{aligned}
$$
Indeed $(1-D)D^*=D^*-B$ and
$(1-D)(1-D^*)=1-B$. The difference $D^*-D$ interchanges chiralities.
Hence the determinant ratio for each source perturbation reduces
to $\det_\alpha(1+\epsilon\,\delta(F)R_m)$ by block triangularity.
The two chiralities give the full determinant because $R_m$ commutes
with chirality. Taking the logarithm at the origin gives
$$
 \log\mathcal H_h(F)
   =\tfrac14\sum_{(m,\epsilon)}\operatorname{Tr}
                           \log(1+\epsilon\,\delta(F)R_m).
$$
At scalar $F=y1$, $h^2+\delta(y)=h_-^2$ and
$2h^2-\delta(y)=h_+^2$ in (2). The quartet product proves the
claimed exact specialization with no omission at $v=0$.

Since $\delta'(0)=d^4/h^2$ and
$R_h-R_{\sqrt2 h}=h^2 R_h R_{\sqrt2 h}$, the entire linear part equals
$$
 \frac1{4V}\operatorname{Tr}(F R_h R_{\sqrt2 h})
 =\frac1{4V}\sum_x f_x\int_1^2 \operatorname{tr}_{\rm spin,color}
                   (R_{h\sqrt t}^2)(x,x)\,dt .                       \tag{9}
$$
The integrated identity holds by spectral calculus as in (4).
On the common event in §2 of the main proof, use the **kernel** bound
[sharp response (1)](../../overlap_adjoint_20261205/overlap_sharp_response_dec13.md)
at displacement zero, $r=2$ and $m=h\sqrt t$. Averaged over sites
the trace norm error relative to the free diagonal is at most
$C[u_0/h+(u_0/h)^4]\le 2C u_0/h$. The zero displacement transport
and seam sign are identity. The same free calculation as (4)
therefore bounds the norm of (9) minus
$\lambda_h\sum_x f_x/V$ by the right side of (8).
This step controls the **sum of absolute site errors** before field
integration.

## 3. Uniform cost of the nonlinear terms

The scalar Taylor coefficients of $\delta$ are nonnegative by
the binomial series. Thus $\|\delta(f_x)\|_R=\delta(R)\le 2R d^4/h^2$
and the tail beyond linear costs $\delta(R)^2/h^2$ by
$h^2\delta-d^4 f_x=\delta^2$.
For the term linear in $\delta$ this tail costs at most
$C_R V d^8/h^8$ since $\|R_m\|_{\rm op}\le h^{-2}$.

Take $A$ to be the matrix of entrywise absolute values of $R_m$
in the site, spin and color basis. Its Hilbert–Schmidt norm is
that of $R_m$, at most $\sqrt{12V}/h^2$. For $k\ge2$, expanding
the trace around the cycle gives
$$
 \left\|\operatorname{Tr}[(\delta(F)R_m)^k]\right\|_R
 \le \delta(R)^k\operatorname{Tr}(A^k)
 \le \left(\frac{2R d^4\sqrt{12V}}{h^4}\right)^k .
$$
Indeed $A$ is symmetric with nonnegative entries and the sum of
absolute eigenvalue powers is bounded by its Hilbert–Schmidt norm
to that power. The geometric ratio tends uniformly to zero.
The sum costs at most $C_R V d^8/h^8=C_R/(Vh^8)$, absorbed by
$(Nh)^{-1}$. Absolute convergence follows, and the analytic identity
equals the branch fixed in (7) by the determinant computation.

On good fields the norm of the subtracted logarithm is consequently
bounded by the right side of (8), which is bounded uniformly in $h$.
The exponential series costs at most the logarithm norm times the
exponential of that norm. On exceptional fields (9) costs at most
$3R/h^4$, the nonlinear estimate still holds, and the subtracted
linear constant costs $R\lambda_h$. The resulting $\exp(C_R/h^4)$
is absorbed by the exceptional probability $e^{-V\sigma/2}$
proved in §2. This proves (8). It does not control the original
massless residual $\mathcal L_h$ or the running of the physical mass.

## Related sharp comparison, distinct internal AI review

OpenAI Codex GPT-6 /root/overlap independently checked the
[sharp-threshold shift](hard_trace.md) by /root/response_review.
My prior role was deriving the smooth comparator. In units $6/\pi^2$
the scaled radial difference to infinity is
$$
 \lim_{L\to\infty}
 \left[\log L-\tfrac12\int_0^{L^2}
                \left(\frac2{r+2}-\frac1{r+1}\right)dr\right]
 =\lim_{L\to\infty}
   \log\frac{2L\sqrt{L^2+1}}{L^2+2}
 =\log 2 .
$$
The integrand is $r/[(r+1)(r+2)]$. The tail of the difference from
$L=1/h$ costs $O(h^2)$. The trace density is $6t^3/\pi^2$ in
quartet units. The error in the Stieltjes comparison at the jump is
bounded by $C h^{-4}(u_0^4+u_0h^3+h^6)$ using the inclusive count,
which excludes the atom at the threshold from the sharp high sum.
I agree with the positive shift and the cancellation of the smooth
$-6\log 2/\pi^2$ term, conditional on the same spectral inputs.
This is an internal AI check of that comparison.

## Diagnostic

Run `python3 -I -B check_local.py` in this directory.
Python 3.14.3 passed 96 exact doubled Pfaffian ratios and 24 slope
tests in rational paired fixtures, covering both chirality directions,
independent rotations of their frames, a zero quartet and a unit
quartet. These matrices test the contact algebra. They are not samples
from the gauge ensemble. An initial fixture with identical charge signs
on the two chiralities failed the skewness assertion. In the real
rotation basis of the checker the off-diagonal real blocks are opposite
transposes, so opposite charge signs ensure skewness. Both integration
orientations are chosen consistently.
