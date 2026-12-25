# Arbitrary sites, with the absolute value before the gauge integrals

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2, C18 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [tiles (1)–(2)](overlap_volume_tiles_dec25.md)
at **42297017a31cc1a35ce00b0449175a256ed93ad7**,
[positive pairs (1)](overlap_division_square_dec24.md),
blob **d9abbdc1ba3f43b8fa719d4d302433128f12b480**,
and [norm reading (1)–(3)](overlap_division_variation_dec24.md),
blob **f6e9d24b8419e44b639dad8bb11cff2326f6cebb**.
Use the original massless ket and normalized samplers,
and stop them at an observing level $j<N$. We derive
a bound simultaneous in the positions, including
coincidences, before integrating even the finest gauge
links. The volume enters through an explicit choice
of the observing level.

## 1. A local linear evaluation

For a set $S$ of $k$ sites at level $j$ let
$v_{j,S}^{\rm hist}$ be the coefficient vector on
all $12k$ individual slots of $B_j$ at those sites on
one entire history. That is, set every other variable
to zero in the centered coefficient polynomial
[probe (1)](overlap_spectrum_probe_dec25.md),
blob **d9fcbd04b690074e25b9bf22aed17d3d929b0c4f**,
with $s=j$. Take $d\mu$ to be the original
unnormalized gauge weight times all auxiliary
probability kernels. Further draws below $j$
may be included in $d\mu$. Let
$$
 Y_j(S)=\frac{1}{\mathcal Z}\int
                         \|v_{j,S}^{\rm hist}\|\,d\mu .
$$
The norm is taken before the first integration.
The empty set gives one. Use $X$ for the centered
column in source order at the stated lattice.
At a single site $v$ define
$$
 F_v=\prod_{\sigma=\pm1}
 \exp\left\{\sigma
        \sum_{\substack{1\le l\le3\\\mathrm{adjoint\ colors}}}
       X_{v,\sigma,1,l}X_{v,\sigma,2,l}\right\}.
$$
The labels $1,2$ are the two ordered chiral partners.
The exponent per chirality is invariant by adjoint
orthogonality. All six pair factors commute and
each squared pair vanishes. In field order apply
the phase of [plane §1](overlap_gram_plane_dec25.md)
on conversion from the source reading. This gives
an even tile word of weight at most $2^6$.
On each history the exact substitution uses $B_j X$
in the displayed prescription, with both legs on
the **same** draw. By norm reading (1) with the
$6k$ lines of strength one,
$$
       Y_j(S)=\mathbb E\left(
                       \prod_{v\in S}F_v\right).                    \tag{1}
$$
Indeed the norm is the sum of complete-line
coefficients multiplied by the signs in $F_v$.
Every such signed coefficient is nonnegative,
including those on a vanishing empty coefficient.
Equation (1) does not average local factors
separately. The comparison integral will be used
only to estimate the right hand side.

## 2. Avoiding the margins simultaneously

Take an integer $B$ as in buffer §1, enlarged by
two, and $b$ a power of three with
$b>(2B+2)k$. Suppose $b\mid n_j$ with even quotient.
For each direction among its $b$ offsets at most
$2B+2$ per site put a grid boundary within the
forbidden distance. The union over $S$ leaves
an offset, chosen separately for each direction.
Thus every used site is interior. Multiply the
words in the same tile before applying tiles (2).
There are at most $k$ marked tiles. The entire word
has weight at most $2^{6k}$ and degree at most $12k$.
By [division (2)](overlap_gram_division_dec25.md)
on the original list at this **one** level, the cost
of changing the normalized density, including
the earlier depths by the separate bounds of
[copies §3](overlap_volume_copies_dec25.md), is at most
$2^{6k}2^{-(N-j)}e^{C A_j}$. No telescoping
of $12k$ separate conditional histories occurs.
Consequently
$$
 \boxed{\displaystyle
 Y_j(S)\le 2^{6k}
     \left[\exp\left\{ k b^4(C_{L,h}+w_0 L^{-4j})
                     +\frac{k b D}{n_j}\right\}
                        +2^{-(N-j)}e^{C A_j}\right].}              \tag{2}
$$
This applies also to $S$ selected as an arbitrary
fixed subset of a larger array. A subset selected
after seeing the gauge history can require summing
over its possible values.

For a bound depending explicitly on $k$, if the
least such $b$ exceeds $n_j/32$, then
$n_j\le 96(2B+2)k$ and the direct estimate
$$
 Y_j(S)\le 2^{3k}\exp(C_{L,h} V_j+w_0 V_0)
$$
follows by norm reading (2) and [Haar (1)](overlap_volume_haar_dec25.md).
Otherwise $b$ divides $n_j/32$ since the latter
is a power of three. With the additional onset
$2^{-(N-j)}e^{C A_j}\le1$, the two bounds imply
for every $k\ge1$
$$
   Y_j(S)\le \exp\left\{C(1+w_0) k^5+C k^2D/n_j\right\}.            \tag{3}
$$
A single choice of $N$ relative to $d,j$ suffices
for all these bounds. We use the dependence on $k$
in (3) only at fixed degree or fixed output size.
For sets admitting a common grid with $b$ fixed,
(2) instead has at most an exponential cost in $k$
when $D/n_j$ is bounded.

## 3. Refinement as the period grows

For side $d$ put
$$
         j(d)=\lceil 3\log_L d\rceil .
$$
Then $n_{j(d)}\ge n_0 d^4$ and $D\le (C_{L,h}+w_0)V_0$
by Haar §2. On the selected sequence one may take
$N>j(d)$ so large that $A_{j(d)}/(N-j(d))\to0$.
In (3), at $j(d)$ or at any higher level with the
same onset, this yields
$$
          \sup_{|S|=k}Y_j(S)\le
                     \exp\{C'(1+w_0)k^5\}.                         \tag{4}
$$
The constant here can depend on the fixed $n_0$.
In particular (4) bounds the variation of each
coefficient with arbitrary bounded Borel gauge
multipliers on the **whole** history. More generally,
at each draw a functional supported on those slots
of norm at most one may be chosen as a function of
all the links and all the choices. Its absolute
reading is at most the norm in (1). For a fixed
number $p$ of possibly dense rows $f_i$ on level
$j$, whose entries may have that same dependence,
the absolute centered variation satisfies
$$
 \frac{1}{\mathcal Z}\int\left|
    \left\langle\Omega_+,
           \prod_{\substack{1\le i\le p\\\mathrm{row\ order}}}
                              (f_i B_j X)\,\Psi\right\rangle
                             \right|\,d\mu
 \le e^{C'(1+w_0)p^5}
    \prod_{i=1}^p \left(
     \sum_{\substack{q\\\mathrm{site,\ spin,\ color}}}
                                  \|f_{i,q}\|_\infty\right).        \tag{5}
$$
Expand the rows first, using the sites of each
individual term in (4). An $\ell^2$ bound on a
dense row does not by itself control the sum in (5).
For raw slots use the original contact
$B_j C^{-1}B_j^T$ of [raw (1)](overlap_mixed_raw_dec25.md)
before extraction. Its norm is at most
$\rho^{2(N-j)}$ by norm reading §3. At degree $p$
each nonempty partial pairing gains this factor,
at cost of a fixed number of partial pairings
on $p$ positions times the bound (5).

The choice $j(d)$ is a proof device on the same
thermal sequence. Its spacing decreases with volume.
A site in (4) is in cell units. The factor $a_j^{-3/2}$
on a local field in physical units still has to
be restored. The bound is not yet the fixed physical
resolution result.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
