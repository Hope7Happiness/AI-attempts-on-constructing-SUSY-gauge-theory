# Charged terminal words in massless vacuum units

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01, D02 and E11. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior main **10e9360503826775fbeb999443673ab4233d4023**.

Use the [charged comparison (1)–(4)](overlap_charge_vacuum_dec19.md)
at **1c497aa4d5a6e29dabd3eddebb4752649cf663ba** and
the [cluster tree (1)–(5)](overlap_cluster_tree_dec19.md) with
the upper-height clarification at **0000eaca18f2a3336287b986ad3f6c54064191c4**.
The physical resolution is $32$ per axis, $b=N/32=3^j$,
$V=N^4$, with the same thermal seam. Use the original
$\beta=3\log N/\pi^2$ of the charged comparison.

## 1. Absolute integrated estimate

For $|\nu|=4k=2h$ with fixed $k\ge1$ let $\mathcal C$ be the
event of the charged comparison for any fixed $q$, and choose
$\delta>0$ strictly below the power saving $6-3A_*/\pi^2$
there. Use
$$
           0<\theta<\min(1/4,\delta/8),\qquad L=\lceil N^\theta\rceil .
$$
Intersect $\mathcal C$ with the path test of
[the tree proof §1](overlap_quartet_tree_dec19.md), taking
regularity with respect to the **whole** window. Denote this
intersection by $\mathcal T$. For every fixed ordered terminal
coefficient $I$ with bounded rows and a bounded gauge spectator,
including the original top word and every contact,
$$
 \boxed{\displaystyle
         \frac1{Z_0}\int_{\mathcal T}|I|\,d\mu_\beta
              \le C\beta^C N^{-(\delta-8\theta)k}.}                  \tag{1}
$$
The bound holds on every measurable subset, irrespective of
whether the physical terminal measurement of some zero modes
vanishes. The statement requires no lower bound on the
unprojected charged integral or on any charged singular value
inside the window.

To impose the extra spatial test smoothly, use the two columns
of an orthonormal quaternionic frame for the tested two-plane.
At each site use the two upper cutoffs on
$V\operatorname{Tr}(P_z P)$ and
$N^2\operatorname{Tr}(P_z J^2)$ of the cluster tree, with the
same fixed Markov discard. On these sites the Gram matrix of
the evaluated pair multiplied by $\sqrt V$ has spectrum
bounded by $2A$ for fixed $A$. Its complex determinant for
the four complex columns, including their partners, is at
least $\epsilon^8$ on witnesses to the extra test. A smooth
lower cutoff, one above $\epsilon^8$ and zero below
$\epsilon^8/2$, detects a fixed relaxed lower bound on the
least singular value since the other three squared singular
values are at most $2A$. Average the product over sites. Its
dependence on the orthonormal pair is uniformly Lipschitz by
the upper cutoffs. Use the compact quaternionic frame manifold
with its invariant probability in the small-value test of
the cluster tree §2. A fixed-radius ball has a common strictly
positive measure by transitivity. This gives a smooth weight
equal to one on the original event and vanishing on failure
of a fixed relaxation. Its flow derivatives of fixed order
$l$ are at most $C_l L^{l/2}$ by the same localized
projector derivatives there and the polynomial Gram determinant.

On the enlarged event used in the prefix argument, use (2)
of the charged comparison in place of the charged mass bound
in (3) of the cluster tree. In that notation $B\,d\lambda$
is exactly the lifted product, so
$$
    \int B\,d\lambda\le C N^{(10-\delta)k}Z_0,\qquad
    \int d\lambda\le C N^{6q+(10-\delta)k}Z_0 .
$$
The second bound costs only a fixed power and the prefix
cancellation is available to every inverse power. Thus for
$X=\operatorname{Tr}(Q_b P Q_b^*)$ the first estimate of
(4) of the cluster tree becomes
$$
            \int_{\mathcal T} X^l B\,d\lambda
              \le C_l (L^4/V)^l N^{(10-\delta)k}Z_0 .
$$
The $2l$ rows in the low sector require $h\le l\le h+2q$.
Equation (5) there bounds the term divided by $Z_0$ by
$$
      C N^{(10-\delta)k}
          (L^4/N^5)^{2k}(L^4/N)^{l-2k}
          \le C' N^{-(\delta-8\theta)k}.
$$
This proves (1) after summing the fixed list of assignments.
The complementary-minor estimate is applied at the original
field. No configuration with zero vacuum density is dropped.

For $\nu=0$ the same choices of heights, trace, deficit,
co-presence and path tests without the extra two-plane test
give $C\beta^C N^{-1+4\theta}$ for the integrated difference
from the pure noise word times $p_0$, by (1) of the cluster
tree. Finite unions of the indicated events are allowed by
the absolute estimates. The attained charge bounds use both
the strict saving below $2\pi^2$ and the count of neutral
images. Discarding the latter would multiply (1) by $V^k$.

## 2. A class where all the charged tests hold on open sets

Here $k=1$, $q=0$. Begin with the smooth thermal field of
[the four-row detection proof](charge_four_terminal_detection.md),
with charge of the selected sign and exact four-dimensional
kernel. In a flat exterior ball away from the transport tubes,
pick an interior point. Apply the evaluation argument (4)
of [the template proof](overlap_charge_template_dec19.md)
at this point on the thermal torus. The opposite Weyl kernel
is zero, so the same right inverse exists. Its leading local
kernel and color variation are identical in this flat chart.
Use at most two arbitrarily small smooth perturbations supported
away from the point within the ball. The index, fifth gap and
injectivity of the terminal measurement persist. For the last
assertion the continuum spectral projection varies continuously
by the gapped resolvent identity on the original torus.
The transport difference at a site is at most the fixed
physical path length times the uniform difference of the
connections in common frames. Equivalently on the lattices,
the scaled overlap changes in norm by at most that uniform
difference times a fixed constant by the two Wilson resolvents.
Use the uniform fifth gap and the coisometry to transfer the
original lower bound. We can therefore arrange a fixed
smooth field with both terminal detection and full-rank
kernel evaluation on a fixed physical ball.

Use its smooth link samples. We may also dress them by the
inversion-cell patterns of
[the Gaussian local construction, (2)](gaussian_local_charge_four_vacuum.md)
throughout the torus, using the cutoffs on the physical
rectangles and the original grid skeleton. Here no fixed
reflection collars are required. In either case allow
**each** link to vary by at most $c/N$ in fundamental chord
for sufficiently small fixed $c>0$, with no conditions between
the link changes. Denote the scaled Hermitian half overlap on
the smooth samples by $G_s$ and the changed one by $G$.
Let $B_N$ be the site corrector in that proof, identity in
the smooth case. It commutes with chirality and
$\|B_N-1\|=o(1)$. The relative estimate there and the noise
bound give
$$
       \|(G B_N-B_N G_s)f\|_2
       \le o(1)\|G_s f\|_2+(o(1)+C c)\|f\|_2 .                     \tag{2}
$$
Here the norm uses counting measure, and $o(1)$ is uniform
over the allowed patterns. The smooth count, positive fifth
scaled gap and index imply the changed field has exactly
four zero slots and the fifth gap is bounded below, by
min–max and the smallness in (2). The two kernel spaces
are within $o(1)+Cc$ in projection norm by applying (2) to
the pullbacks of changed kernel vectors. The local Wilson
energy at the dressed center has $\beta E_{\rm W}/V\to9/2$
by the cited microscopic loop calculation and the extra
noise changes this ratio by $o(1)$ by Cauchy–Schwarz.
On the smooth center this ratio tends to zero. All face
chords tend uniformly to zero in both cases.

By compactness in
[the smooth spectral proof](smooth_thermal_singular_values.md)
the four sampled smooth kernel columns times $\sqrt V$
converge along subsequences in physical $L^2$ to an
orthonormal continuum basis. Consequently their least
site singular value exceeds a fixed positive number on
a fixed positive fraction of sites inside the ball.
Indeed the limiting evaluated frame has a common lower
bound on a smaller ball, and the squared norm of the
matrix difference controls the measure of the sites
losing half the margin. Pair the nearby changed and smooth
frames by polar projection. Since the normalized spatial
mean of the squared difference of the rescaled columns is
at most $(o(1)+Cc)^2$ times a fixed constant, a small
enough $c$ preserves a positive fraction with positive
margin. There is just one quaternionic two-plane in this
case. Thus the charged spatial test holds and the original
two-chirality co-presence test is empty. The terminal
detection persists on the allowed patterns by the skeleton
transport bound there and the added path error $C c$.

## 3. Checking every link on those paths

First take a smooth sample on the thermal torus. The Wilson
form bound and curvature of order $N^{-2}$ in
[the smooth proof](smooth_thermal_singular_values.md) give
$$
             N\|\nabla_U f\|_2\le C(\|G_s f\|_2+\|f\|_2).
$$
For the scalar site norm $|f|$ the ordinary forward difference
is bounded by the norm of the covariant one on each edge.
Multilinear interpolation and the four-dimensional $H^1$
Sobolev inequality on the unit torus thus give
$$
       \|f\|_\infty\le \|f\|_4
                    \le C N^{-1}(\|G_s f\|_2+\|f\|_2)
$$
in unnormalized counting norms. The $N^{-1}$ follows
from the ratio of the fourth and second counting norms
to their physical norms, $N/N^2$. Apply this to $B_N^{-1}v$
and use (2). Taking $v=(1+G^2)^{-1/2}u$ yields
$$
           \|P_x(1+G^2)^{-1/2}\|\le C/N
$$
for every site. This proves the required site bound for
$J$ and, on summing the twelve-dimensional site traces,
$\operatorname{Tr}J^2\le C N^2$.

For the stronger site bound on $P$ we give the localization
details for a nontrivial bundle. In the rest of this paragraph
use normalized counting $L^p$. Use a fixed finite smooth
partition on charts with closures in larger charts, and
smooth local unitary frames there. Lift the seam as in
[the dressed quartet calculation (2)–(3)](gaussian_dressed_quartet_delocalization.md).
For a column $f$ supported by a partition cutoff and extended
by zero in that frame, its free scaled operator is $G_f$.
For $p=2,3,6$,
$$
 \|(G B_N-B_N G_f)f\|_p
        \le o(1)\sum_{\substack{\mu\\\mathrm{axes}}}
                        \|N\nabla_\mu f\|_p+C\|f\|_p .               \tag{3}
$$
Here the comparison is on the larger chart, with exterior errors
exponentially small in $N$ times $\|f\|_p$ by localization.
For detail, the difference kernel in the chart is at most
$C(N\epsilon_N+1)e^{-a d_N(x,y)}$ with
$\epsilon_N=C L_{\rm cell}^3 A/\sqrt\beta$ from the cited
Gaussian construction, $L_{\rm cell}\le\beta^{1/16}$ its
fast period and $A\le C(1+\sqrt{\log L_{\rm cell}})$ its
maximum log size. The row sum on constants is bounded by
$C[1+\epsilon_N(1+\beta^{1/4})]$. Indeed freeze the local
log array at the output as in (2) of that construction.
The constant-column frozen term vanishes. The cost of varying
the array and site corrector is
$C\epsilon_N(1+\beta^{1/4})$ after multiplication by $N$.
The smooth transport, bounded chart transition derivatives
and arbitrary $c/N$ link noise cost $C$ by the two-resolvent
kernel bound. The portion beyond a quarter of the wall
thickness is exponentially small in $N\beta^{-1/4}$.
On the smooth case take $\epsilon_N=0$. Subtract the output
site value inside the remaining row and telescope the
differences along shortest paths. The exponential first
moment gives (3) by translation and the $L^p$ triangle
inequality. The larger chart can use an extra cutoff
equal to one near the support, so this argument only
uses the frame inside its domain.

Let $w$ be a unit kernel column and apply (3) to each
partition cutoff times $B_N^{-1}w$. The term $G B_N f$
costs at most $C\|w\|_p$, since $G w=0$ and commuting
a fixed smooth cutoff past $G$ costs a bounded $L^p$
operator by the exponential kernel times $N$ and the
cutoff Lipschitz constant $C/N$. Use the free multiplier
inequality (2) of the dressed quartet calculation and absorb
the $o(1)$ term. This bounds the partitioned first difference
quotients in each $L^p$ by $C_p\|w\|_p$. The same
interpolation and Sobolev embeddings as there give successively
$$
         \|w\|_4\le C\|w\|_2,\qquad
         \|w\|_{12}\le C\|w\|_3,\qquad
         \|w\|_\infty\le C\|w\|_6.
$$
The finite atlas and the two bounded site multipliers only
change constants. Since $\|w\|_2=1/\sqrt V$ in these
normalized norms, $V\operatorname{Tr}(P_x P)\le C$ at every
site. The two site bounds summed against the fixed
exponentials give both link tests everywhere. The collar
test holds by the face bound. All prescribed paths therefore
qualify for (1).

These families are open after using strict link balls
and they have positive Haar volume at each sufficiently
large cutoff. Their source weights are measured against
the full $Z_0$ in (1). We have not shown they or the larger
test events exhaust the original gauge integral. In particular
neither a uniform bound for growing low rank nor a vacuum
estimate for fields failing the spatial or path conditions
follows from this calculation.

Signed by OpenAI Codex GPT-6 /root.
