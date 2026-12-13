# Geometric averaging with a logarithmic loss at the endpoint

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana B08, C14 and C18.
Separate spectral estimates for [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap. Input **d835acd92f2a99c03047687a6575687e7d0065c0**.
Li Botao, operator. Proof and finite checks by OpenAI Codex GPT-6
`/root/overlap_review`, 13 December 2026, Los Angeles.

## 1. Claim and rectangle range

Keep the full thermal conventions of
[iterated transport §1](wilson_iterated_transport_dec13.md).
Thus $V=N^4$, $\beta/\log N$ belongs to a fixed compact positive
interval, gauge and spatial spin are periodic, gluino time is
antiperiodic. For $A=\mathrm{chir}\,D_m$ use the complete adjoint
Wilson operator at real mass on a compact subinterval of $(-1,\infty)$,
or separately the thermal adjoint half overlap with the original
smooth collar, $D_m=D+m(1-D)$, $0\le m\le1$, $N=32\cdot3^j$.
Subscript $\mathrm f$ denotes the free operator with the same seam.
At sufficiently large $N$ put

$$
 T=\sqrt\beta,\qquad q=\frac{\log\beta}{\sqrt\beta},
 \qquad a=q^2.
$$

For any fixed $B>0$, on each pure gauge law outside probability
$e^{-BVa}$, simultaneously in the indicated real masses, $t\ge0$,
and all site-diagonal spin contractions $J$ with the color identity,

$$
 \boxed{\begin{aligned}
 \#\{i:\sigma_i(D_m)\le t\}&\le C_B V(t^4+q^4),\\
 V^{-1}|\operatorname{Tr}J(A^{-1}-A_{\mathrm f}^{-1})|
       &\le C_B(a+q^4/u)\quad (\sigma_{\min}(D_m)\ge u>0).
 \end{aligned}}                                                    \tag{1}
$$

All complex slots, including exact kernels, enter the count.
At $\beta=4/g^2$ the original signed Wilson pressure for either
parity of $N$ satisfies, with $\tau=\log(1+m)$,

$$
 \boxed{V^{-1}\left|\partial_\tau\log Z_1(m)
            -\partial_\tau\log P_m(1)\right|\le C a
               \qquad(-a\le m\le1/2592).}                         \tag{2}
$$

The symbols use the physical thermal partition and free vacuum
of [inner slopes §1](wilson_inner_slopes_dec13.md).
The real interval contains each fixed $|m|\le M/\beta$ eventually.
The trace bound in (1) permits a larger bulk term than the
fixed-depth result. It gives a smaller error at gaps of order
$\beta^{-1}$ and improves the count near zero.

Use [iterated transport (3)–(5)](wilson_iterated_transport_dec13.md)
with these rectangle side conditions for any fixed $D_*>0$:

$$
   1\le d\le l,\qquad d\le D_*/q,\qquad l\le D_*T .
$$

Here $d$ is the short side. To check uniformity directly, the
good-path sum of individual chords is bounded by
$D_*\sqrt{L/\log\beta}$, which tends to zero for fixed $L$.
The clipping exponent obeys $\beta/d^2\ge(\log\beta)^2/D_*^2$,
and $\sqrt{d^3l}(\log\beta)^{3/2}/\beta\le D_*^2$.
The reversed strips in §2 there have at most $D_*^2\beta$
choices per gap path and the doubled-tilt restriction uses
only $d/l\le1$. The product expansion and coloring in
[wide rectangles §4](wilson_wide_rectangles_dec13.md) therefore
give the same (5) with the present $q$. The log cost
$CN^3(1+\log\beta)$ and all size, threshold and orientation
unions cost $o(Va)$, absorbed by using $(B+1)Va$ initially.
In particular, at scaled squared chord threshold $h$, the upper
tail of squared chords averaged over all translates costs
$$
        C_B\left(\frac{dl}{\beta}e^{-ch}
                       +\frac{(dl)^2 q^2}{\beta}\right).           \tag{3}
$$
The constants in (3) can depend on $D_*$. No limit in the fixed
integer $p$ of the companion theorem is taken.

## 2. Independent intermediate points

Write $P(v,z)$ for the adjoint transport from $z$ to $v$ along
the ordered coordinate runs of [smoothed transport §2](wilson_smoothed_transport_dec13.md).
At a column base $y$ and endpoint $x$ let
$r=1+\operatorname{dist}(x,y)$, $W=\min(r,1/q)$ and
$M=\lceil\log_2(1/q)\rceil$. Take independent intermediate
points $z_i$ for $1\le i\le M$, all centered at the **same**
endpoint $x$. The offset $z_i-x$ has the normalized product tent
with width $w_i=\max(1,2^{i-M} W)$, proportional to
$\prod_{\nu=1}^4 (1-|z_{i,\nu}-x_\nu|/w_i)_+$ with centered
periodic differences. A unit width is a point mass. Define

$$
 Q_y(x)=\mathbb E\prod_{i=0}^{M}P(z_i,z_{i+1}),
 \qquad z_0=x,\quad z_{M+1}=y
$$

in increasing order of factors. This is a deterministic matrix
average at the given links, with $Q_y(y)=1$ and norm at most one.
For $r\le3T$ every segment lies inside the unique centered
displacement range. Outside that region choose any fixed tie rule.

Compare $P(x,x')Q_y(x')$ with $Q_y(x)$ for a neighboring endpoint
$x'$. First change the initial path
$P(x,x')P(x',z_1)$ to $P(x,z_1)$, leaving every distribution
centered at $x'$. This costs a bounded number of unit-size chords
since $w_1\le2$. Now replace the distributions in increasing
order by those centered at $x$. The two normalized weights at
vertex $i$ differ in $\ell^1$ by at most $C/w_i$. Indeed the
width changes by at most one and the center by one, so the
unnormalized change per point is at most $C/w_i$ on a union
of at most $Cw_i^4$ points. Each total weight before normalization
is at least $c w_i^4$.

At each replacement subtract the bypass $P(z_{i-1},z_{i+1})$
from $P(z_{i-1},z_i)P(z_i,z_{i+1})$ before summing. This is
exact since the signed difference has sum zero and all other
weights are independent of $z_i$. If the widths at $i$ and
$i+1$ are one at both endpoints, $z_{i-1}=x$, $z_{i+1}=x'$,
and $z_i$ is either $x$ or $x'$. The bypass error vanishes.
For the remaining indices, called active, set $w_{M+1}=r$.
Then
$$
 \sum_{i\ {\rm active}} w_{i+1}\le C r,\qquad
 \sum_{i\ {\rm active}} \sqrt{w_{i+1}/w_i}\le C\log\beta.           \tag{4}
$$
Indeed outside the initial point masses the widths double until
$W$, with at most two additional transition indices since the
two endpoint values of $W$ differ by a factor at most two.
The final ratio $r/W$ is at most $1+3\log\beta$.

Merging the two lists of at most four runs by interchanging unlike
axes, each bypass error costs at most a fixed number of rectangle
chords with sides bounded by $C w_i$ and $C w_{i+1}$. This includes
the case $i=M$ at the long path to $y$. Opposed collinear steps
cancel. Every nonzero area obeys (3) after fixing a sufficiently
large absolute $D_*$. The weights are independent of the links
and translate with the base point at fixed displacement.

Let $b_y(x)$ be the maximum of the eight Hilbert–Schmidt norms of
the hop defects. For $h\ge1$ split at threshold $h$ into a bound
$b_y(x)\le b_1+b_2$ as in smoothed transport (3). The contribution
of vertex $i$ to the low part is at most
$C\sqrt{h w_{i+1}/(\beta w_i)}$. Its high part in the root mean
square over $y$ at fixed displacement is at most
$$
 C_B\left(\sqrt{\frac{w_{i+1}}{\beta w_i}}e^{-ch/2}
                 + w_{i+1} q/\sqrt\beta\right)
$$
by (3) and the $C/w_i$ weight. The initial short step costs
the same with both widths one. Summing by the triangle inequality
and (4), including all eight directions, gives
$$
 b_1^2\le C h q^2,\qquad
 V^{-1}\sum_y b_2^2\le C_B(q^2e^{-ch}+r^2q^2/\beta).              \tag{5}
$$

For the first color trace in smoothed transport (4), compare
each complete path to $P(x,y)$ by removing its intermediate
vertices in decreasing order. Each removal costs a bounded
number of chords of sides $Cw_i,Cr$. Collapse consecutive
duplicate vertices, retaining one copy of $x'$ when present
on the appended path. First make its short step replacement
as above, then include the final merge at $x'$ at cost one
more bounded family with sides $1,Cr$. The sum of the square roots of active
widths is at most $C\sqrt W$ by geometric growth, and their
sum is at most $CW$. From (3) at zero threshold, the root
mean square of the path error is therefore at most
$C_B(\sqrt{Wr/\beta}+Wr q/\sqrt\beta)$. Expand both averages
independently and use
$\operatorname{tr}(U^*U'-1)=-\|U-U'\|_{\rm HS}^2/2$
on the real orthogonal transports. The resulting averaged
absolute color trace of the hop defect paired with $Q_y(x)$
is bounded by
$$
             C_B(r^2/\beta+r^4 q^2/\beta).                         \tag{6}
$$

## 3. Summing the residual without another logarithm

Keep the column construction in
[smoothed transport §§3–5](wilson_smoothed_transport_dec13.md),
now with the $Q_y$ of §2. Write $G_{\mathrm f}=A_{\mathrm f}^{-1}$
and $\chi_y(x)$ for the cutoff equal to one for $r\le T$, zero
for $r\ge2T$ and linear between. Set

$$
 K(x,y)=Q_y(x)\chi_y(x)G_{\mathrm f}(x,y),\qquad L=AK-1.
$$

The thermal sign remains in the spin kernel. The cutoff
commutator still costs $C\sqrt V/T^2$ in Hilbert–Schmidt norm,
and $\|G_{\mathrm f}(x,y)\|\le C r^{-3}$.
In (5) of that proof the remaining error costs at each block

$$
   C r^{-3}\sum_z e^{-c\operatorname{dist}(x,z)} b_y(z).
$$

The Wilson stencil gives this directly. For overlap, the original
collar gives the same fixed contour there. The resolvent identity
inserts one Wilson hop defect, and applying its adjoint version
on the left in $K^*L$ gives the first color trace plus a product
of two defects. The adjoint identity uses $Q_y^*$ and requires
no invertibility of $Q_y$. Terms outside $r\le5T/2$ or with
$1+\operatorname{dist}(z,y)>3T$ have exponentially small cost
by the cutoff and kernel decay. Polynomial ratios from bounded
or exponentially weighted shifts of the radii are absorbable in
the kernel weights. Thus (6), and (5) at $h=1$ for the product
using $2uv\le u^2+v^2$, give

$$
 \begin{aligned}
 V^{-1}|\operatorname{Tr}J K^* L|
 &\le C_B \left[T^{-2}+\sum_{R\le4T\ {\rm dyadic}}R^{-2}
 \left(\frac{R^2}{\beta}+\frac{R^4 q^2}{\beta}
                   +q^2+\frac{R^2 q^2}{\beta}\right)\right]\\
 &\le C'_B q^2.                                                    \tag{7}
 \end{aligned}
$$

Here and below $R$ starts at one. Two free factors cost $C R^{-6}$
on $R\le r<2R$, with at most $C R^4$ displacements. In particular
the term $q^2$ in the parentheses is retained at small $R$.

For each orthonormal list $(u_i)$ of length at most $Vv^4$,
$q\le v\le4$, set $S(U)^2=\sum_i\|U^*u_i\|^2$ for a matrix $U$.
Use the lesser of the Hilbert–Schmidt bound and $\sqrt V v^2$
times the operator norm. Then

$$
 S(K)\le C\sqrt V v,\qquad S(L)\le C_B\sqrt V q v.                \tag{8}
$$

Indeed sum $C\sqrt V\min(R^{-1},v^2R)$ for $K$.
For the remaining part of $L$ split each block in proportion
to the two bounds induced by (5). Summing rows and columns
bounds the first operator norm by $C R q\sqrt h$.
Squaring by weighted Cauchy–Schwarz, summing over base sites
at fixed displacement and then counting displacements bounds
the second Hilbert–Schmidt norm by

$$
 C_B\sqrt V\left(\frac qR e^{-ch/2}+\frac q{\sqrt\beta}\right).
$$

For $vR<1$ choose $h=1+C_0\log(1/(vR))$ so that
$e^{-ch/2}\le(vR)^2$. Use $(vR)^2\sqrt h\le C(vR)^{3/2}$.
For $vR\ge1$ take the full Hilbert–Schmidt bound at $h=1$.
The resulting shell costs divided by $\sqrt V$ sum to at most

$$
 C_B\sum_{R\le4T\ {\rm dyadic}}
     \left(\frac qR\min(1,(vR)^{3/2})+\frac q{\sqrt\beta}\right)
 \le C'_B(qv+q^2).
$$

The first sum grows geometrically up to $R=1/v$ and then
decreases geometrically. The second sum uses
$(1+\log\beta)/\sqrt\beta\le2q$. Together with $T^{-2}\le q^2$
this proves (8).

Take the entire list of eigenvectors of $A$ through absolute
eigenvalue $t$, of length $Vv^4$. For $v<q$ the count in (1)
holds directly. Otherwise $AK=1+L$ and (8) give
$v^2\le C t v+C_B qv$, proving the count.
When $A$ is invertible use
$A^{-1}=K-K^*L+L^*A^{-1}L$, with free diagonal of $K$.
For an orthonormal eigenbasis with eigenvalues $\lambda_i$,
the last trace tested against $J$ costs at most
$\sum_i\|L^*u_i\|^2/|\lambda_i|$. The range $|\lambda_i|\le q$
costs $C_B V q^4/u$ by the count and (8). On each dyadic
$v<|\lambda_i|\le2v$ from $v=q$ the cost is $C_B V q^2 v$,
using $\min(4,C'_B v)$ in (8). The operator norm is bounded,
so summation and (7) give the second line of (1).

## 4. The signed denominator and every source

Use the original Wilson weight $d\mu_\beta=e^{-S_W/g^2}dU$
with product Haar probability, $P_m$ the negative-exponent
thermal Majorana vacuum divided by $\operatorname{Pf}(C)$,
$Z_1(m)=\int P_m\,d\mu_\beta$, and $Z_{\rm g}=\int d\mu_\beta$.
Write $p(\tau)=\log Z_1(m)$ and $f(\tau)=\log P_m(1)$.
We use $p''\ge0$ and $|f''|\le C V$ on the slightly enlarged
cap from [cap slopes §1](wilson_cap_slopes_dec13.md).

The [signed insertion estimates (1)–(2)](wilson_signed_shift_cost_dec13.md)
and their simultaneous all-row version hold with the **present**
$q$, for every fixed moment order $s\ge1$. In their notation
use $a'$ for the positive anchor and clipping height, with
$N^{-2}\le a'\le M_0 q^2$, $|m|\le a'$ and $M_0\ge1$ fixed.
The complex spin test $B$ there still obeys $\|B\|\le M_0 a'$,
$CB$ skew, and is site-diagonal with color identity.
The right side of (1) there is now $C_{s,M_0} V a' q^2$.
In particular at $a'=M/\beta$ with fixed $M>0$,

$$
 0\le\log\frac{\int|P_m|\,d\mu_\beta}{Z_1(m)}
                   \le C_M V\frac{(\log\beta)^2}{\beta^2}
            \qquad (|m|\le M/\beta).                               \tag{9}
$$

Here are the checks for this transfer. Denote the event parameter
in §1 by $B_0$. On its good event at $x\ge q^2$ the first line
of (3) in the insertion proof follows since $q^2+q^4/x\le2q^2$,
using $D_W(x)^{-1}=A^{-1}\mathrm{chir}$ with gap at least $x$.
For $x\le q^2$ the same count integral there uses $C(1+Vt^2)$
from $x$ to $q^2$ and (1) above $q^2$. The accumulated trace error
from integrating the squared inverse norm from $a'$ to $q^2$
is at most $C_{B_0}((a')^{-1}+Vq^2)\le C'_{B_0}Vq^2$.
Together these give both bounds in (3) there.

For the anchor probability $P_x\,d\mu_\beta/Z_1(x)$, $x>0$ on
the enlarged cap, [signed comparison §2](../joint65_20261211/wilson_signed_comparison_dec12.md)
and [compact pressure (1)](wilson_compact_pressure_dec12.md) give

$$
 \log\mathbb E_{\rm g}[(P_x/P_x(1))^2]\le C V a,\qquad
 \left|\log\frac{Z_1(x)}{Z_{\rm g} P_x(1)}\right|\le C V/\beta.
$$

The first inequality uses the all-field log bound
$C[(1+S_W/4)(1+\log\beta)^2+V\beta^{-4}]$ and concavity
of powers in the pure exponential moment.
These constants are independent of $B_0$. The first loss is
of order $Va$, so choose $B_0$ sufficiently large *before*
using (1). By Cauchy–Schwarz the exceptional probability
under the anchor is then at most $e^{-B_0 V a/3}$.
Take $B_0/3>1+s M_0 C_{M_0}$ as well, where $C_{M_0}V a'$
bounds the all-field centered insertion cost in §3 there.
The rest of that argument uses precisely these bounds,
$V a' q^2\ge1$, signed thermal convexity, and the two original
skew-pair estimates. Thus the full insertion statement and (9)
follow, including the row norms and all kernel saturation.

## 5. Pressure and complex disks

For $a\le m\le1/2592$ with a fixed slight upper enlargement,
(1) gives the additive log slope error at most $C_{B_0} V a$
on the good event with $J=\mathrm{chir}$ and factor $1/2$.
Use the bound $C V/a$ on the complement and the positive
anchor law at $m$ from §4. Multiplication by $1+m$ proves
(2) here.

For the inner interval one can use a linear free term.
Set $\tau_a=\log(1+a)$ and $\gamma=f'(\tau_a)/(1+a)$.
Apply §4 at $m=a'=a$, $s=1$ and $B=(z-a)1$, $M_0=33$.
The insertion exponential dominates $|P_z|$ and its free
linear term is $(z-a)\gamma$. Thus

$$
 F(z)=\frac{Z_1(z)}{Z_1(a)} e^{-(z-a)\gamma},
 \qquad F(a)=1,\qquad \log|F(z)|\le C V a^2
                      \quad (|z|\le32a).                          \tag{10}
$$

For $|x|\le3a$, $y=\log(1+x)$, the free Taylor error about
$\tau_a$ costs $C V a^2$ since $|f'|+|f''|\le C V$.
Hence (10) bounds $p(y)-p(\tau_a)-f(y)+f(\tau_a)$ from above
by $C V a^2$. Its lower bound $-C V a^2$ follows from
$p(y)\ge p(\tau_a)+(y-\tau_a)p'(\tau_a)$ and the positive
slope estimate at $a$. The two secants at $|m|\le a$ with
logarithmic width $a/4$ stay within $|x|\le3a$.
Convexity brackets the derivative, at cost per volume at most
$C(a/4+4a^2/a)$ including free curvature. This finishes (2)
using the actual signed partition.

One also gets a complex lower bound away from a controlled
set of zeros. Use the November QCD
[Disk.Valid](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Disk.lean#L74-L77)
and [Disk.harnack](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Interior.lean#L26-L49)
at **53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7**.
Normalize $F(a+12a\zeta)$ by $e^{-CVa^2}$ as in (10).
For every zero $p_j$ with $|p_j|\le3/2$ divide by the factor
$2(\zeta-p_j)/(4-\bar p_j\zeta)$, with multiplicity.
The quotient has removable singularities, is holomorphic on
the disk of radius two, continuous on its closure, bounded by
one there by the boundary modulus, and nonvanishing on the
closed core. Each factor has central modulus at most $3/4$.
It follows that their number is at most $CVa^2/\log(4/3)$
and the quotient at the center has modulus at least $e^{-CVa^2}$.
The donor bound for the quotient uses the kernel maximum
$(3/2+1)/(3/2-1)=5$ on the unit disk. Thus

$$
 |F(a+12a\zeta)|\ge e^{-4CVa^2}
      \prod_j\left|\frac{2(\zeta-p_j)}{4-\bar p_j\zeta}\right|
                  \qquad(|\zeta|\le1).
$$

Finally, under **all** hypotheses of
[residual disks (1)–(6)](wilson_residual_disks_dec13.md),
including $0<c<c'<\alpha_*=2G_0+4I_W$, $m+cg^2>0$, $m\le m_1$,
the all-center additive zero-free radius can be taken to be

$$
                     d_0=\frac{\kappa\beta}{V(\log\beta)^2}.        \tag{11}
$$

Replace $\beta^{-2/3}$ by $a$ in its interval radius (2).
Indeed (2) here bounds the slopes on the stated band with
its $O(V^{-1/2})$ enlargement, since $g^2/a\to0$.
At $r=2048d_0$ the real tests there after centering by the
free additive derivative cost $C V(ar+r^2)\le1$ for small
fixed $\kappa$. The buffer holds since $r/g^2\to0$ and
$V(1+\log(1/g^2))r^2\to0$. For the interval radius the
integral of $p''$ over the enlarged interval of logarithmic
length $w+4r$ is bounded by $C V(w+a)$ by (2) at its two
ends and the free curvature, since $r\le C/\sqrt V$.

The centered margin $7/8$, zero exclusion and source bounds
$4 j! d_*^{-j} H C^h$ there follow unchanged with these radii,
all sixteen spin signs, every degree $2h\le12V$, fixed-row
derivatives of order $j$, odd-group separation and winding
as specified there. The interval exception may contain the
desired mass.

There is a separate physical thermal result even beyond the
one-sided mass restriction of (11). For $-a/2\le m\le1/2592$
take logarithmic radius $r=\kappa/(Va)$. Both shifts of size
$r$ stay in the enlarged interval of (2). For real $|s|\le r$
we obtain
$$
 0\le p(\tau+s)-p(\tau)-s p'(\tau)
                   \le C V(ar+r^2)\le1/2
$$
by integration of (2) with free curvature and sufficiently
small fixed $\kappa$. Thus the original positive transfer and
[physical sheet argument (4)–(7)](../joint65_20261211/wilson_sheet_mass_disk_dec12.md)
give
$$
 |Z_1(e^{\tau+z}-1)|\ge \tfrac56 Z_1(m)e^{\operatorname{Re}(z)p'(\tau)}
                                  \qquad (|z|\le r/4).
$$
Indeed the modulus at complex increment is bounded above by
the partition at the real increment $\operatorname{Re}(z)$.
After centering, Cauchy bounds the tail from degree two by
$2(1/4)^2/(1-1/4)=1/6$. The complete ordered sheet coefficients
of fixed order $k$ in (7) there obey the same
$C_{k,\epsilon}\beta^{k/2+\epsilon}$ bound for each $\epsilon>0$
on this disk with the stated spatial norms, shifts and contacts.
Their proof only needs the two real and complex bounds just
verified and the fixed larger compact mass interval for the
coherent rows. Every fixed $|m|\le M/\beta$ is covered eventually.

These disks shrink, the cost in (9) is extensive
and $a/g^2$ diverges. The Ward sign and physical tuning remain
open. For overlap this note supplies only (1) and its gauge
estimate. No score change.

[Finite diagnostics](check_wilson_geometric_transport_dec13.py)
test transport, scales and the disk bounds. They do not evaluate
the gauge integral.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, under Li Botao.
