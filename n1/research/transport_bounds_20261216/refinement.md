# Separated mass through a fixed fraction of the inverse hopping scale

16 December 2026, Li Botao (李博滔), operator. OpenAI Codex GPT-6 /root,
using the two-band estimate by /root/overlap. [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 at D02. Input main
26b129885a391399e506eb9781f6badb5f4d6e26.

In [the minimum-distance theorem](min_distance.md) with its original
thermal measure, the interval in (1) may be increased to
$$
       R_0\le R\le c/u_0,\qquad u_0=\sqrt{\log\beta/\beta}
$$
for a fixed sufficiently small $c>0$. Moreover in the ordered two-line
normalization with **squared** chord weight,
$$
 \boxed{\displaystyle A_2^{\rm sep}\ge
            98304(\log\beta-\log\log\beta)-C .}                      \tag{1}
$$
We retain the original massless denominator throughout.

## 1. Review of the dyadic comparison and proof of (1)

I checked [the refinement in energy review §§2–3](energy_review.md)
by /root/overlap separately from my original energy calculation.
The projection in its first two-band term has rank bounded on
both sides of the intermediate operator. The adjoint range lives
in the physical space, so the all-rank estimate gives the factor
$\sqrt V\min(t,q)$. In the other two-band term one cannot use the
number of free copies as a constant. Summing the shifted inverse
square over the momenta in a band of size $CVq^4$ costs
$CVq^2$ by summing the ranks below $q$ and counting above it.
The rectangular error on each **whole** momentum costs $C u_0$.
I agree with the resulting bound (3). In particular for any one
character $X$ of nonzero mesh frequency $n$ in the centered cell,
with $\delta=2\pi|n|/N$ and the skew transform of
[critical power §1](critical_power.md), that proof gives on the common event
$$
 \left\|[X,K_m F-FK_{m,\mathrm f}]\right\|_{\rm HS}
       \le C\delta\sqrt V\,u_0/m ,\qquad
            u_0\le m\le u_0(\log\beta)^2 .                           \tag{2}
$$
Indeed chirality commutes with the physical bands, and
$\sum_{i\ge0}(1+i)^2/4^i$ is finite. For the difference of the
squared norms the projected free term costs only
$C\sqrt V\sqrt{1+\log(t/m)}$ in difference quotient units. The
additional powers of the band index are again summable as stated
there. I accept the uniform profile estimate and the lower bound
on the residual with their specified mass choices.

For (1) take $m=u_0$ and the four fourth harmonics $U_j$ of
critical power §1. Their squared gradients integrate to $64\pi^2$
each. By the chord inequality, positivity in [energy §1](energy.md)
and the profile estimate,
$$
 \begin{aligned}
 A_2^{\rm sep}
 &\ge\frac1{16}\sum_{j=1}^4 \mathcal E_{u_0}(U_j)\\
 &\ge\frac4{16}\,2048\cdot64\pi^2\frac6{\pi^2}\log(1/u_0)-C
 =98304(\log\beta-\log\log\beta)-C .
 \end{aligned}
$$
The same-site contributions to the character differences vanish.

## 2. Two site projections selected by a phase

Take integer $R\ge R_0$, $R\le c/u_0$. Use $l=\lfloor N/(6R)\rfloor$
and $X(x)=\exp(2\pi i l x_1/N)$ on integer sites. Let $P$ keep
$|X-1|\le1/8$ and $Q$ keep $|X-1|\ge1$. Delete from both the
sites within lattice distance $R$ of any old site. Then
$\delta=2\pi l/N\le\pi/(3R)$, so every cross distance is at least
$7/(8\delta)>R/2$. Before deletion $P$ contains a fixed fraction of
the torus. Indeed $X$ is uniform over the roots of unity of order
$N/\gcd(N,l)\ge6R$, and the arc of angular radius $1/8$ is retained.
For every displacement with $2R\le z_1\le5R/2$ and the other
three coordinates in $[0,R]$, an initial $P$ site reaches an
initial $Q$ site. The phase increment is between $4\pi/7$ and
$5\pi/6$ for all large cutoffs since $l\ge N/(7R)$.
Its chord is at least $\sqrt2$, and $\sqrt2-1/8>1$.
Each displacement loses at most $2k(2R+1)^4$ starting sites under
the deletion. Hence there are still at least $c_1 V R^4$ such
ordered pairs, at distances between $R$ and $4R$.

Take $m=L u_0$ with $L\ge1$ a large fixed constant, then choose
$c$ small enough that $4Rm\le c_*$ from
[free annulus §3](free_annulus.md). The proof there works verbatim
at this fixed multiple of $u_0$, since the mesh error needs only
$Nm^6\to\infty$. Its opposite-chirality blocks are exactly the
skew transform. Thus the squared norm on the indicated pairs gives
$\|P F K_{m,\mathrm f} Q\|_{\rm HS}\ge c_2\sqrt V/R$, with $c_2$
independent of $L$ by the sitewise three-color identity.
For this rectangular block every phase difference is at least
$7/8$. Entrywise application of (2), with $Q$ also denoting
the same site mask on the copies, gives
$$
 \begin{aligned}
 \|P K_m Q\|_{\rm HS}
 &=\|P K_m Q F\|_{\rm HS}\\
 &\ge c_2\sqrt V/R-(8/7)C\delta\sqrt V/L
 \ge c_2\sqrt V/(2R)
 \end{aligned}
$$
after fixing $L$ sufficiently large. This uses only the screened
comparison, before returning to the unbounded massless inverse.

## 3. Removing the skew transform on the same rectangle

Let $K_>$ now retain $K$ only on $|D|>m$. On the first band
$|D|\le m$ the rank cost is $CVm^4$ and $\|K_m\|\le1/m$.
On $t<|D|\le2t$ starting at $m$,
$$
 \|K-K_m\|_{\rm band}\le m^2/t^3
$$
since $K_m=K(1-m^2 K^2)^{-1}$ and $K$ is skew.
Thus
$$
 \|K_>-K_m\|_{\rm HS}^2
 \le C V m^2+C V m^4\sum_{i\ge0}(2^i m)^{-2}\le C' V m^2 .
$$
By decreasing $c$ after $L$ is fixed, the loss in norm is at most
$c_2\sqrt V/(4R)$. The same kernel restriction as in
[minimum distance (4)](min_distance.md) for the Schur correction $J$
gives
$$
 \|P(K-J)Q\|_{\rm HS}^2
 \ge c_2^2 V/(16R^2)-(CVm^4+4k)/m^2
 \ge c_3 V/R^2 .
$$
The last step uses $Rm\le cL$ and $k/(V m^4)\to0$. Every choice is
independent of the field and old list, and the resulting cross distances
meet the hypotheses of the same pair iteration. This proves the
extended range. It gives no estimate at distances comparable with $N$.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
