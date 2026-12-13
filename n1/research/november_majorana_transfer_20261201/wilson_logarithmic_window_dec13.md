# Signed Wilson propagation through the square root of the logarithmic mass scale

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**2e304602a1040db9a389b5f5fcf8d2ed04d8318c**.

## 1. Both mass signs, all periods

Use [unequal slabs (1)–(6)](wilson_unequal_slabs_dec13.md)
**bd79176535aa56c7b89941b46c721e318c590a28**,
[the original local inverse (1)–(8)](wilson_local_decay_dec13.md)
**9503ad0516d3606191ee553e491ab849872e0a47**
and [the restoration identities (3)–(8)](wilson_onsite_propagation_dec13.md)
**53926e898560127caa892216830ed95bde90a012**.
Keep $N$ any sufficiently large integer, $V=N^4$,
$\beta=4/g^2$ with $\beta/\log N$ in a compact positive
interval. Use the physical signed Wilson–Majorana integral
$I^\eta$ with periodic gauge links, negative quadratic exponent,
division by $\operatorname{Pf}(C)$ and real spin signs $\eta$.
The physical spin is spatially periodic with antiperiodic
time. Put $Z_\eta=I^\eta[1]$, and $Z_4$ the original
all-antiperiodic partition.

Take fixed $0<\xi<1/2$, $\delta>0$. For a sufficiently large
fixed $C_*$ use

$$
 C_*\sqrt{\log\beta/\beta}\le u=|m|\le1/2592,\qquad
 E_*=|\log(1+m)|,\qquad L=\lfloor\beta^{1/2+1/1760}\rfloor .
$$

Let $P$ be a product of $k$ ordinary external factors and
$p$ transport entries of total length $\Lambda$ as in unequal
slabs §1, using the range $R$ below. For $2h$ deterministic
Majorana rows $r_i$ on arbitrary supports, let $D$ be the
least sum of distances in a matching of all labels, using
the minimum distance between the two supports and maximum
cyclic coordinate distance between sites. Use $D=0$ for
the empty list and omit zero rows. At every fixed $h$
we obtain, uniformly over the data and the sixteen signs,

$$
 \boxed{\begin{aligned}
      0\le 1-Z_\eta/Z_4&\le e^{-(1-\xi)E_*N},\\
 \frac1{Z_\eta}
   \left|I^\eta\left[P\prod_{i=1}^{2h}\lambda(r_i)\right]\right|
 &\le C_{h,\xi} u^{-h}e^{\delta k+C(p+\Lambda/L)-(1-\xi)E_*D}
                     \prod_{i=1}^{2h}\|r_i\|_2 .
 \end{aligned}}                                                       \tag{1}
$$

The row $\lambda(r_i)$ evaluates the ordered field on
$r_i$. The norms are full Euclidean norms. The second
bound extends to the fixed-cube polynomial row coefficients
of restoration §4, with the support and norm of the fixed
scalar lists there. At arbitrary $h$ for one-site rows
one may use the second bound with $2(Cu^{-5})^h$ in place
of $C_{h,\xi}u^{-h}$ and $1/200000$ in place of $1-\xi$.
The constant $C_*$ can depend on the fixed degree and
factor hypotheses for (1). For the arbitrary-degree
version it is independent of $h$.

## 2. A potential with a fixed ratio of chord thresholds

Use [the site shift and its skew congruence §§1–3](wilson_onsite_gap_dec13.md)
**89c53902ee31f6907ab494645780a8e091989663**.
Put $\sigma=\xi/16$, $A\ge\max(10^8,1000/\sigma)$ fixed,
and choose the good radius $\rho_0$ of unequal slabs
with its constant sufficiently large as specified in §3.
Take $C_*$ sufficiently large that

$$
           \rho_0\le u/4096,\qquad 2\rho_0\le \sigma u/1000 .
$$

A cube is good if every fundamental face chord in it
is at most $\rho_0$. On a face with deficit
$E_f=|1-U_f|^2/2$ set

$$
 \begin{aligned}
 d_0&=\lceil 10^6/u^2\rceil,\qquad
           p_f=1-(1-E_f/2)^{d_0},\\
 q_f&=\sum_{\substack{j>K/2,\ j\le K\\{\rm binomial\ terms}}}
                    \binom Kj p_f^j(1-p_f)^{K-j}.
 \end{aligned}
$$

Take $K$ the least odd integer above $200A\log\beta$.
This is a deterministic polynomial. For
$|1-U_f|\le\rho_0$,

$$
            p_f\le (10^6+1)\sigma^2/(4\cdot2000^2)<1/16 .
$$

For $|1-U_f|>u/240$ one has
$1-p_f\le\exp[-10^6/(4\cdot240^2)]<1/16$.
The binomial bound $2^K(1/16)^{K/2}=2^{-K}$
therefore gives $q_f\le2^{-K}$ in the first case
and $q_f\ge1-2^{-K}$ in the second. This replaces
a power test requiring a positive power separation
of the two radii.

Let $\mathcal F_x$ be the faces of the radius-four cube
at $x$ and put $q_x=1-\prod_{f\in\mathcal F_x}(1-q_f)$.
It is between zero and one, is at most $\beta^{-40A}$
on a good radius-four cube and at least $1/2$ if any
face there exceeds $u/240$. Its link degree is at most
$4|\mathcal F_x|K d_0\le C_A\beta$.
Use $q$ for multiplication by these values. Thus the
two inputs to site shift (3) and its gap proof still
hold. With $J=C\,\mathrm{chir}$, $H_m=\mathrm{chir}\,D_W(m)$,
and $t\ge0$ an auxiliary scalar,

$$
        B^\eta(t)=J[H_m+\mathrm i(q+t1)],\qquad
        \|(B^\eta(t))^{-1}\|\le512/[u(1+t)].                         \tag{2}
$$

The original links with the given seam are used here.
There is no extra determinant in the law.

## 3. Inverse steps on the signed integral

Use $b=u/512$, $M=16$ and the Hermitian dilation and
Chebyshev polynomial of the local inverse with

$$
 \begin{aligned}
 n&=\lceil 16 A M b^{-1}\log\beta\rceil,\quad R=2n+8,\\
 S&=\lceil A\log\beta/E_*\rceil,\qquad w=\lceil1/u\rceil .
 \end{aligned}
$$

In particular $R\le C_A\sqrt{\beta\log\beta}$, $w\le S<R$,
$R/S\le C$ and $w^4\le\beta^2$ eventually.
For $0\le t\le\beta^2$ truncate the inverse polynomial
$Q$ in displacement at $S$ as there, obtaining $Q_S$.
Call $1-Q_S B^\eta(t)$ the residual.
For $d=d(X,Y)\le S$ and endpoints in sets $X,Y$ of
radius at most $w$ the ordinary and selected bounds are

| Factor | Ordinary | Selected |
|---|---|---|
| Residual site entry | $\beta^{-A/50000}$ | $\beta^{-(1-3\sigma)A}$ |
| Unit column element of $1_X Q_S1_Y$ | $C u^{-1} e^{-E_*d/40000}$ | $C_\sigma u^{-1} e^{-(1-2\sigma)E_*d}$ |
| $q_x$ | $\beta^{-30A}$ on its good cube | |

A residual can move by $S+1$. A selected matrix bound
requires a good radius-$3R$ cube at its start.
We verify the changes at this endpoint of the estimates.

1. The polynomial error and all-field weighted inverse
   bound in local inverse (1), (4) use only (2) and
   $\|B^\eta(t)\|\le16(1+t)$. They are unchanged.
2. In the good cube the represented chord is bounded
   by $e=2\rho_0\le\sigma u/1000$. For the tilt of
   magnitude $(1-\sigma)E_*$ on any one axis,
   the lower constant in local inverse (6) therefore obeys

$$
    (3\sigma/2-\sigma^2)u^2-60ue-15eu^2
                                 \ge (\sigma/2)u^2 .
$$

   Its other coefficients obey $(1-\sigma/2)u-2u^2>0$.
   Thus the same localized equation (7) there gives (8),
   since the $q$ and boundary errors still cost
   $\beta^{-20A}$ before inversion. The factors from
   $1/u$ and $w^4$ are at most $\sqrt\beta$ and $\beta^2$,
   absorbed by the same slack in $A$.
3. In bounding a residual row use
   $C(S+1)^4\le C_A\beta^2(\log\beta)^2\le\beta^3$
   eventually. The former $\beta^2$ bound on the number
   of sites is not needed. The all-field row sum tends
   to zero and the inverse Neumann series converges
   absolutely at every field.
4. After division by the listed bounds, every matrix
   entry has an expansion with coefficient sum at most
   $\beta^{C_A}$ as in local inverse §5, using at most
   two ordinary factors in each term. In a direct block
   pairing with the polynomial row extension, expanding
   the two endpoint columns gives at most four factors
   and a fixed extra power of $\beta$. The recorded
   radius-$3R$ cube contains the new footprints because
   $w/R\to0$, the dilation has unit range, and the squared
   step has range two. The divided site potential is
   selected on its radius-four cube. Its global supremum
   is at most $\beta^{30A}$. At $t>\beta^2$ use instead
   the onsite $(\mathrm i t)^{-1}J^{-1}$ and the range-one
   residual with ordinary bounds $1/t,16/t$.

These constants and degrees can all be chosen independently
of the sufficiently large radius constant in unequal slabs.
The overlap of the selected matrix cubes below is bounded
at fixed $h$, and the site-potential multiplicity is at
most twelve. Thus choose that constant after fixing the
bounds just listed, and finally choose $C_*$. By unequal
slabs (2), $k'$ divided factors and $h'$ site rows cost
in $Z_4$ units at most

$$
      2^{k'} (C\sqrt\beta)^{h'}e^{\delta k+C(p+\Lambda/L)}
                                                                         \tag{3}
$$

for the complete integrated product with the external $P$.

## 4. Return to the original mass

Apply [selected paths (3)–(5)](wilson_sparse_steps_dec13.md)
**8e9b8457282a10ec6795b38ef5b9d98c61f2236e**
and the restoration identities cited in §1. We give the
weight and multiplicity checks. In the charge basis with
six ordered pairs at a site, insert
$1+\mathrm i q_x\lambda_1\lambda_2$ to undo each shift.
After Wick pairing in the invertible shifted matrix,
the paths between external labels use disjoint internal
pairs. Sum the closed cycles off those paths, then express
the vacuum with shifts remaining on the visited pairs
by insertion of $1-\mathrm i q_x\lambda_1\lambda_2$ on
those pairs into the original measure. Each pair costs
at most two potential occurrences. These identities apply
before imposing any exclusion at external labels.
Coincident arguments and exact unshifted kernels are
included.

For each of a fixed number of paths, use a lift reaching
distance $d_*\le N$ in a signed coordinate. Choose the
first step reaching each positive level spaced by $S+1$
through $d_*$. Select the residuals among them, up to two
further residuals and the final $Q_S$. Each level start
in the chosen coordinate lies in the interval of length
$S+1$ just preceding the level. The radius-$3R$ cubes
have overlap at most $C(1+R/(S+1))$ per path, including
after projection of the levels to the circle. Give each
selected residual and each nonfinal $Q_S$ distance $S+1$
and the final $Q_S$ its true distance. These cover $d_*$
by the triangle inequality if all residuals are selected.
Otherwise with $b'$ inverse sequences there are at least

$$
       \lfloor d_* /(S+1)\rfloor-b'+2+b'-1
$$

charges of $S+1$. This also covers $d_*$.

Use rate $\tau E_*$ for these charges with
$\tau=1-8\sigma=1-\xi/2$. Give ordinary paths rate
$E_*/200000$ on each actual displacement. With either
choice the sum per residual row after multiplying the
distance weights and including (3) is at most

$$
   C\beta^3(\beta^{-5\sigma A}+\beta^{-3A/200000})
                                                    \le\beta^{-100}.
$$

The sum over ends of a nonfinal inverse costs at most
$\beta^{2A}$ since $e^{E_*(S+1)}\le C\beta^A$.
The internal pair and possible additional insertion
cost at most $2\beta^{-30A}(1+2\beta^{-30A}C^2\beta)
\le4\beta^{-30A}$. The final inverse at fixed ends costs
$C_\sigma/u$. With unit endpoints on sets of radius $w$,
keep the direct block pairing intact. All other paths
gain a residual or internal-pair factor, absorbing the
coordinate expansion $Cw^4$. This gives (5) of selected
paths with price $C_\sigma u^{-1}e^{-\tau E_* d(X,Y)}$.
These numerical majorants are summed after applying (3)
to each product with its actual multiplicities.

For two spin choices, the logarithm from the shifted
vacuum ratio in restoration (3) is the integral of
$-\tfrac12\operatorname{Tr}[(G_\eta(t)-G_{\eta'}(t))\mathrm i J]$
with $G_\eta(t)=B^\eta(t)^{-1}$. The restored cycles
are compared by expanding the changed seam multiplier
as one plus its difference from one. As in restoration
(4)–(5), each term after subtraction has a winding
path, either in the trace or a marked cycle. Select
one such path with $d_*=N$, leaving ordinary rates
on all others. For $t>\beta^2$ at least one residual
is required for a winding in the trace, giving the
integrable row bound $C/t^2$. On $0\le t\le\beta^2$
a trace costs at most $C V\beta^{2A+2}$ before removing
the distance weight. With $j$ restored pairs a marked
cycle costs at most $24 V(C\beta^{-28A})^j$.
Use the ordered-list factorial in the cycle sum
and the exponential series for the trace. For
$\eta'$ all antiperiodic,

$$
    |1-Z_\eta/Z_4|\le C V\beta^{3A}e^{-\tau E_*N}
          \exp(C V\beta^{3A}e^{-E_*N/200000})
                         \le e^{-(1-\xi)E_*N},
$$

since $E_* N/\log N\to\infty$. The empty reflection
estimate gives $|Z_\eta|\le Z_4$ and the charge orientation
is real. Hence $Z_4/Z_\eta\le2$ eventually.

For the open terms, split each axis into intervals of
$w$ or $w+1$ sites as in restoration §3. After taking
out rate $(1-\xi)E_*$ in each matched pair, the kernel
between the resulting boxes is bounded by
$\exp[-\xi E_*d(X,Y)/2]$. Its row and column sums are
bounded since $E_*w\ge1/2$. Cauchy–Schwarz on each edge
gives the product of the Euclidean norms. Sum the
$(2h)!/(2^h h!)$ matchings to get (1).
For arbitrary site degree, sum only ordinary paths
to the remaining distinct external coordinates, starting
each time with the first unused label as in restoration
(8). The inverse row sum is $Cu^{-5}$ from summing the
four-dimensional exponential. This avoids a matching
factorial and removes the dependence of the selected
overlap bound on $h$.

## 5. A necessary window

In particular, any sequence on the full cap satisfying
$-\log p_-=o(N\sqrt{\log\beta/\beta})$ for the original
odd thermal probability must eventually have

$$
             \boxed{\displaystyle |m|<C_*\sqrt{\log\beta/\beta}.}   \tag{4}
$$

Indeed $2p_-=1-Z_{\rm periodic}/Z_{\rm thermal}$
by [the exact parity trace §5](../wilson_local_gauge_marginal/README.md)
**8393ae439dccc08b75f87427447bc717fb9dd9af**.
Equation (1) bounds the ratio difference by
$2e^{-(1-\xi)E_*N}$ eventually in its range.
Use $E_*\ge u/2$. The same necessary window holds
for a nonzero separated odd signal with polynomial
coefficient and term budgets, fixed degrees and
factor counts, two odd groups separated by a fixed
positive fraction of $N$, and $\Lambda=O(N)$,
if its negative log modulus is $o(N\sqrt{\log\beta/\beta})$.
Indeed $uL\to\infty$ and the minimum matching
has a cross edge. This also excludes a subsequence
outside (4) under the dense graded-span and charge
hypotheses of [deeper propagation §5](wilson_deeper_propagation_dec13.md)
**d9906e3a7afa5788e8807e6c9afec55beefe91f6**
when the necessary fixed constants are uniform on
that span. For varying degree constants one can take
a single odd element with positive limiting norm:
the nonzero translation and the mixed charge algebra
force the odd subspace to be nonzero, and density
gives such an element. Use its own finite budget.

This reaches every fixed power below $1/2$ in place
of $1/3$ in that estimate. The window still contains
the additive one-loop displacement. In particular no
sign of a ratio of two exponentially small current
readings or actual regular Ward mass follows.

[Exact checks](check_wilson_logarithmic_window_dec13.py)
test the polynomial cutoff, both signs, the inverse
slack, path costs, parity division and clock scales.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
