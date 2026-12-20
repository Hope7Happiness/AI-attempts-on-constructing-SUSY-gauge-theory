# Transported Wilson face pairs from a single divergence

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at B08 and D01. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
20 December 2026, UTC. Input main
**e8fa68d6d2d2de7153ab5a35c53cb42816e5c5d6**.

## 1. The fieldwise reduction

Use the [Wilson law and chart §1](wilson_local_center_dec15.md)
**51e17f52aaef7d0486a1ebd387c1d9c6d1f30085**.
The periodic links on $V=N^4$ sites have product Haar weight
$e^{-\beta E}$ with $\beta=4/g^2=4\log N$,
$E=\frac12\sum_{f\ {\rm faces}}|1-U_f|^2$ in fundamental
unit quaternions. Write $F_{\mu\nu}(x)=\operatorname{Im}U_{\mu\nu}(x)$
for the imaginary quaternion of the face going first along
positive axis $\mu$, then positive axis $\nu$, based at $x$.
Use increasing axes as the independent components, with the
opposite order given by antisymmetry. The Euclidean dot product
is the real quaternion inner product on imaginary parts.

Write $T_\mu$ for the forward shift pulled back by conjugation by
$U_\mu(x)$, and $T_\gamma$ for the same operation along the
translated word $\gamma$. Write $d_A$ for the alternating forward
difference with $T_\mu-1$ on arrays labelled by increasing axes.
Thus on link arrays
$(d_A X)_{\mu\nu}=(T_\mu-1)X_\nu-(T_\nu-1)X_\mu$.
Use the mean site inner product $\langle\ ,\ \rangle$ with the
sum over independent components and its norm $\|\ \|_2$,
also for scalar arrays. Stars are adjoints for these products.

Fix two face labels $i,j$ and a word of at most a fixed number of
straight signed axis runs, each of length at most $D=\beta^{51/200}$.
Put $H_i=T_\gamma F_j$ with all other entries of $H$ zero.
Use $R=\lfloor\beta^{13/100}\rfloor$. We exhibit an explicit
link array $X$ with

$$
 \boxed{\left|\langle F,H\rangle-\langle d_A^*F,X\rangle\right|
              \le C_B\beta^{-1-26/100},\qquad
          \|X\|_2\le C_B R/\sqrt\beta .}                             \tag{1}
$$

This holds simultaneously on the [wide rectangle event (1)](wilson_wide_rectangles_dec13.md)
**2dfba55654652d65de6c681298b380dbd0a97a09** with a sufficiently
large fixed shape constant, of pure probability at least
$1-e^{-B V\beta^{-4/5}}$ for any fixed $B>0$ and all sufficiently
large $N$. Constants can depend on the run bound.

## 2. Path comparisons and the rectangle sum

Write $\ell=1+\log\beta$. On this event a rectangle of area $A$
in the allowed range has chord of norm at most
$C_B(\sqrt{A/\beta}+A\beta^{-9/10})$.
In particular a face has norm at most $C_B/\sqrt\beta$ and its part
above $C\sqrt{\ell/\beta}$ has norm at most $C_B\beta^{-9/10}$
by the same estimate with threshold a large multiple of $\ell$.
For a product of a translated face and a bounded chord $J$ this gives

$$
   \|\,|F_i|J\|_2\le C_B(\sqrt{\ell/\beta}\,\|J\|_2+
                                          \beta^{-9/10}) .           \tag{2}
$$

Translations of either factor are arbitrary. The same bound holds
for a fundamental face chord in place of $|F_i|$.
The difference of two adjoint transports on paths with the same
ends is bounded in operator norm by twice the chord of the closed
word. Swapping two runs costs a rectangle of their side lengths,
since common ends and conjugations preserve the chord.
Runs on one axis combine exactly. Thus for boundedly many runs
of size $O(R\ell)$, reordering costs at most
$C_B R\ell/\sqrt\beta$ in mean square norm. Moving one such
short path past $\gamma$ costs at most
$C_B\sqrt{R\ell D/\beta}$, and moving one unit step past the
short path costs at most $C_B\sqrt{R\ell/\beta}$.
Indeed the largest short-side cube times long side here is
$O((R\ell)^3D)=o(\beta)$.
For later use any closed word with boundedly many runs of size
$O(D)$ has chord norm at most

$$
                   C_B\beta^{-1/2+26/100}.                         \tag{3}
$$

Subdivide both sides of each swap at $\lfloor\beta^{1/4}\rfloor$.
There are at most $C\beta^{1/100}$ pieces, each costing at most
$C_B\beta^{-1/4}$. All comparisons take place on translated
patches of diameter less than $N/2$ even across the periodic seam.

Consider an average over a rectangle of $L$ by $M$ adjacent faces
in their plane with $1\le L,M\le C R\ell$. Transport them to a
common corner by going up first, then across. In that tree frame
every horizontal link and the left vertical column are identity.
With $v_{k,l}$ the vertical links, the ordered plaquettes are
$P_{k,l}=v_{k+1,l}v_{k,l}^{-1}$ and the rectangle is

$$
  \prod_{\substack{0\le l<M\\{\rm rows,\ increasing}}}
  \ \prod_{\substack{0\le k<L\\{\rm columns,\ decreasing}}} P_{k,l}
     =\prod_{\substack{0\le l<M\\{\rm rows,\ increasing}}} v_{L,l}.
$$

Every prefix gives the completed rectangle followed by a partial
row on its right edge, each factor a rectangle up to conjugation.
If $P$ is the next face and $U$ the prefix, the difference
between $UP-U$ and $P-1$ is $(U-1)(P-1)$. Sum, take imaginary
parts and use (2) on each term. Dividing by $LM$, the norm of
the transported average is bounded by

$$
 C_B\left((\beta LM)^{-1/2}+R\ell^{3/2}/\beta+\beta^{-9/10}\right).
                                                                         \tag{4}
$$

This bound also holds with a common path to that corner and with
any other paths of bounded run count and size $O(R\ell)$ from the
same base to the individual faces. Indeed sorting both paths to
the same axis order and applying (2) costs the last two terms.

## 3. Finite averaging

Use $d$ for the ordinary alternating forward difference and $\Delta$
for the positive scalar lattice Laplacian acting componentwise,
$\sum_{\mu\ {\rm axes}}(2-T_\mu^{\rm f}-(T_\mu^{\rm f})^*)$ with
$T_\mu^{\rm f}$ the bare shift. The identity
$dd^*+d^*d=\Delta$ follows by cancellation of mixed differences.
Set

$$
    P=1-\Delta/16,\qquad n=R^2,\qquad
    K=\tfrac1{16}\sum_{\substack{0\le k<2n\\{\rm walk\ times}}}P^k,
    \qquad \Delta K=1-P^{2n}.
$$

Here $P$ is the lazy walk choosing one of four axes uniformly and
then taking steps $-1,0,1$ with probabilities $1/4,1/2,1/4$.
Conditional on the axis counts $k_\mu$, each coordinate independently
has the even unimodal law $p_l=4^{-l}\binom{2l}{l+u}$ at integer
displacement $u$, where $l=k_\mu$.
The first difference has absolute sum $2p_l(0)\le C/\sqrt{1+l}$
by the central binomial bound. The probability any count is below
$k/8$ is at most $C e^{-ck}$ by the binomial exponential bound.
Thus every entry of $d^*K$ and $dK$ has coefficient absolute
sum at most $C R$. For $k\le2n$ the absolute mass of $P^k$
outside maximum radius $R\ell$ is at most $C e^{-c\ell^2}$
by the bounded independent steps. The same tail bound with a
factor $C(1+n)$ holds for the first differences of $K$ outside
radius $2R\ell$.

For any of these ordinary convolutions denote by a superscript
$A$ its transport, replacing each shift by the increasing-axis
path to that displacement, after collecting coefficients.
Write $L=(P^n)^A$. We claim

$$
                    \|L F_i\|_2\le C_B/(\sqrt\beta R).              \tag{5}
$$

Drop exceptional counts and displacements at the indicated
negligible cost. More explicitly for each coordinate use the
mixture of uniform intervals $[-a,a]$ with respective probabilities
$(2a+1)(p_l(a)-p_l(a+1))$. The expected reciprocal length equals
$p_l(0)$, and the probability of a radius above $2R\ell$ is at
most twice the displacement tail beyond $R\ell$.
Condition on the transverse displacements. For the two in-plane
intervals use (4), retaining paths through the transverse
coordinates as allowed there. The mean of $(LM)^{-1/2}$ in (4)
is at most $C/R$ by independence given the counts and
Cauchy–Schwarz. This proves (5).

By (2), moving $\gamma$ through each shift gives
$\|L T_\gamma F_j-T_\gamma L F_j\|_2
 \le C_B(\sqrt{RD}\,\ell/\beta+\beta^{-9/10})$
up to a faster than polynomial tail. Hence (5) also bounds
$\|LH\|_2$. Comparing $(P^{2n})^A$ with $L^*L$ on $H$ costs
at most $C_B(R\ell^{3/2}/\beta+\beta^{-9/10})$ in norm, by
sorting two short paths and using (2). The untransported
convolution is exactly $P^{2n}$ by symmetry. Therefore

$$
                  |\langle F,(P^{2n})^A H\rangle|
                                \le C_B/(\beta R^2).                 \tag{6}
$$

## 4. One outer difference

Take $X=(d^*K)^A H$ and $Y=(dK)^A H$. Their norms are at most
$C_B R/\sqrt\beta$ by the absolute sums. In lifting
$dd^*K+d^*dK=1-P^{2n}$ only the outer step is left to sort.
By (2) with the unit strip estimate, including backward shifts,

$$
 \left\|d_A X+d_A^*Y-H+(P^{2n})^A H\right\|_2
       \le C_B R\left(\sqrt R\,\ell/\beta+\beta^{-9/10}\right).
                                                                         \tag{7}
$$

The long word inside $H$ has the same start on each side and
does not move in this calculation. Each term is bounded by a
transport error times the length of a translated face.

Finally $\|d_A F\|_2\le C_B\beta^{-9/10}$. To see the precise
orientation, compare the paths $\mu\nu\lambda$ and
$\lambda\nu\mu$ through the two three-swap orders. The products
of successive path ratios on the two sides agree. In order the
first product uses the face $\mu\nu$, the face $\mu\lambda$
pulled back along $\nu$, then the face $\nu\lambda$.
The second uses $\nu\lambda$ pulled back along $\mu$,
then $\mu\lambda$, then $\mu\nu$ pulled back along $\lambda$.
Subtracting the first imaginary linear sum from the second gives
exactly $(d_A F)_{\mu\nu\lambda}$. The remaining terms have at
least two chords, bounded by (2) with one face as $J$.
Pair (7) with $F$ and move both outer differences onto $F$.
By (6) the total error is bounded by

$$
 C_B\left(\frac1{\beta R^2}
       +\frac{R^{3/2}\ell}{\beta^{3/2}}+R\beta^{-7/5}\right)
                      \le C'_B\beta^{-1-26/100}.
$$

This proves (1). No integration by parts or curvature independence
was used. [Finite tests](check_wilson_ward_flux_dec20.py) cover
the ordered products, path variations, walk and difference identities.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
