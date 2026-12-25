# A bound uniform in the volume on the all-antiperiodic torus

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C18, D10.2 and D07.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 25 December 2026 UTC.
Input main **20d6a3b80e1c63d611327f0088f24740e35563da**.
Use [the all-antiperiodic hierarchy §1](overlap_antiperiodic_hierarchy_dec25.md),
[density (1)](overlap_mixed_density_dec25.md),
blob **d9614d156fe8705e2ec60d5159c7d216ebeb1789**,
[connected (1)–(3)](overlap_division_connected_dec24.md),
blob **410a60374454c009fc491f795d845805283f7f17**,
[tests §§1–3](overlap_division_tests_dec24.md),
blob **91e6fc7d795a6984db065e1c4855a78dffcd575b**,
[collision (3)–(11)](overlap_division_collision_dec24.md),
blob **ac6ed47efd644e24705294419e44df5f2dff848e**,
[scalar §§2–4](overlap_division_scalar_dec24.md),
blob **ada8435b94c8e452577f8dfbb943ba1707e3d01c**,
and [buffer §1](overlap_gram_buffer_dec25.md),
blob **14c4ebce9b5a33ac1f97f09c6948b71512718cbf**.

The packets bound a normalized local reading by $e^{CV}$.
On the torus with antiperiodic spin on **all** axes the
limiting form is reflection positive on all axes. We show
that these two facts give a bound independent of the volume,
for currents and pairs of either parity. One point needs an
argument. The estimate must be used with a group of marks in
**every** cell of the torus, and the published radii then give
a factorial in the number of marks. Section 2 removes it.

The conclusion is conditional on the packets cited and on
their November inputs. It concerns the all-antiperiodic
prescription, not the thermal one. No grade is changed here.

## 1. Cells and words

Take the selected periods $d=3^i$, with their one $w_0$, of the hierarchy
note. Fix a level $s\ge0$ and a side $\ell=3^k/2^q$ with $1\le q\le5$ and
$k\le i$. The number $M=d/\ell=2^q3^{i-k}$ of cells per axis is even. Put
the faces on the planes $x_\mu\in(k_\mu+\tfrac12)a_0+\ell\mathbb Z$ with
integers $k_\mu$. The spacing is $\ell$, which is a multiple of
$a_0=1/(32\cdot3^{j_0})$. They are link planes of every level.

Fix $\delta>0$ and the buffer $B$ of buffer §1. A **cell word** in a
cell $c$ is a gauge-invariant ordered product of

* $p$ physical marks, each a current or a bilinear, with $C^4$
  profiles supported in $c$ at distance at least $\delta$ from its faces;
* a finite combination, with bounded Borel coefficients of the
  level-$s$ links and tags, of products of centered level-$s$ slots,
  all reads at distance at least $Ba_s$ from the faces.

The word has **definite parity**: all terms of the second factor have the
same parity of slots. Write $Y$ for the second factor and $|Y|$ for its
operator norm at given links and tags. Take $\ell>4\max(\delta,Ba_s)$. Let
$\omega_d$ be the cutoff limit at period $d$ on products of cell words,
along one sequence for all $d$. It exists by density §§2–3. Item 4 of the
hierarchy note gives, for each axis and each pair of opposite face planes
$x_\mu=p$ and $x_\mu=p+d/2$,
$$
     \omega_d\big((\Theta F)F\big)\ge0                              \tag{1}
$$
for every finite sum $F$ of products of cell words in the half
$p<x_\mu<p+d/2$. In the other half (1) holds with $-\Theta$ in place of
$\Theta$ on odd words, since $(\Theta F)F=-F\,\Theta F$ for odd $F$.

An odd word $A$ in one cell has $\omega_d(A)=0$. Odd marks matter in even
words, and products of odd words occur in (6).

## 2. A group of marks in every cell

Let the labels be $(\nu,c)$, $1\le\nu\le p$, with $c$ running over all $M^4$
cells and $\|f_{\nu,c}\|_{C^4}\le1$. Give **every** label the same radius $r$.
Collision (1) uses radii $rq_j$ with $\sum_jq_j\le1$. Here their sum is
$pM^4r$. In collision the condition enters only through its
(3), (5), (8) and (9). Birth (2) and matching (3), (5), (7) also use it, but
here only for the existence of the limit at fixed $d$, where the published
radii suffice.

Evaluate all arrays on these fixed profiles. The operations of
connected §2 act on the slots, so they commute with this. By tests
§1 an entry of support $X$ reads the profiles only on the
microscopic descendants of $X$. Hence

> an evaluated entry vanishes unless the descendants of $X$
> meet $\operatorname{supp}f_{\nu,c}$ for each of its labels.

The rule passes to parents, mergers, changes of mask and
anchor, and extracted scalars, since the output support contains
every input support. Descendants of a support of cover $n$ at level $s$
stay within $C(1+n)b_sa_s\le C'(1+n)$ of its root. Write $|G|^{\rm ev}_s$ for
connected (1) of the evaluated arrays at radii $rL^{\alpha s}$. In
this norm the sum over label sets is inside the supremum over roots.

*Degree one.* The entry $J_s^o$ reads only the cell below $o$, so at
most $16p$ labels occur at a root. By collision (3) with $q_j=1$,
$|J_s|^{\rm ev}_s\le C_prL^{-9s/100}$.

*Degree two.* For one pair of labels collision (9) holds at any fixed larger
cover exponent. If one label lies in a cell at distance $R$ from the root, a
nonzero entry has $n\ge cR-C$. One spare factor $e^{-n}$ sums over all
pairs, and $|H_s|^{\rm ev}_s\le C_{p,\ell}\,r^2L^{-2\gamma s}$. The
numerical coordinates $z_s,v_s$ of collision (4)–(8) are nonzero for remote
pairs too, but enter only through $D_sz_s$ and $D_sv_s$. These evaluate both
profiles at one site and vanish for labels of different cells.

*Higher degrees.* Collision (10) uses only the two rough bounds
connected (2). They hold for any radii and any number of labels, with
independent sums over label sets at each factor. The smallness
condition there is per root. So the proof of collision (11) gives
$$
 |G_s|^{\rm ev}_s\le K_{p,\ell}\,r\,L^{-\gamma s},\qquad
 |G_s-J_s|^{\rm ev}_s\le K_{p,\ell}\,r^2L^{-\gamma s},
        \qquad 0<r\le r_{p,\ell},                                   \tag{2}
$$
independently of $d$, the cutoff and the number of labels.

*Scalars.* The degree-one scalars are subtracted. Scalar (3) tests $W_s$
also on Taylor polynomials of the profiles, which (2) does not control. For
a label set in one cell we therefore apply the unevaluated collision (11)
and scalar (5) to the $p$ labels of that cell, by the compatibility under
restriction noted in collision §3. Their radii have sum $pr$, so take
$r\le r_0/p$. Each of the $M^4$ cells costs $C_\ell(pr)^2$. A label set
meeting two cells has no subtraction, since scalar (3) is made at one site.
The descendants of its support meet two sets at distance at least $2\delta$,
so $1\le(C(1+n)\rho_s/\delta)^4$, also without a short lift. This factor
replaces the Taylor gain of scalar (4). With (2), the $V_j$ roots and the
fixed physical radii $r/8$ it gives the exponent
$4-\tfrac{36}{10}-\tfrac45-\tfrac1{25}=-\tfrac{11}{25}$ of scalar (5). In
both cases
$$
 \sum_{\substack{0\le j<N\\\mathrm{steps}}}\|W_j-W_j^{\rm loc}\|_{\rm phys}
                        \le C_{p,\ell,\delta}\,r^2\,d^4 .           \tag{3}
$$
The pending scalars at a level $j<s$ cost $C_{p,\ell}(r+r^2)V_j$ by the
count of birth §3, applied to the labels meeting each root.

*The density.* Use (2), (3) in the proof of the first line of density
(1). Each label occurs once in the coefficient, so its extraction
costs one inverse radius per label. For marks of any parity and cutoffs
beyond the onset of [target (2)](overlap_division_target_dec24.md),
divided by the original vacuum,
$$
 \boxed{\displaystyle
 \Big\|\mathcal H_s\big((f_{\nu,c})_{\nu,c}\big)\Big\|_\infty
   \le\Big(\frac8r\Big)^{pM^4}
     \exp\{C_{p,\ell,\delta}\,r^2d^4+k_{s,p,\ell}V_s\}},
 \qquad k_{s,p,\ell}=C_{p,\ell}(1+x_s)+w_0L^{-4s} .                  \tag{4}
$$
There is no factorial. For even marks alone (4), with other
constants, also follows from the published bound (2) of density:
the form is then symmetric, and one polarizes it over bounded
amplitudes of the cells.

*A filled torus.* Pair (4) with one factor $Y_c$ per cell and integrate over
Haar links and the tag law. The reads of different cells are at distance at
least $2Ba_s$. They use different links, and this exceeds the dependence
range of the tags, by the choice of $B$ in buffer §2. By the **joint**
independence in [repair §1](overlap_occupied_repair_dec24.md) the integral
of $\prod_c|Y_c|$ is the product of the integrals. Since $d^4/M^4=\ell^4$
and $V_s/M^4=(n_0L^s\ell)^4$, one finds for all selected $d$
$$
 \Big|\omega_d\Big(\prod_{\substack{c\\\mathrm{cells}}}A_c\Big)\Big|
   \le\kappa^{M^4}\prod_{\substack{c\\\mathrm{cells}}}\|Y_c\|_{L^1},\qquad
 \kappa=\Big(\frac8r\Big)^p
     e^{C_{p,\ell,\delta}r^2\ell^4+k_{s,p,\ell}(n_0L^s\ell)^4}.        \tag{5}
$$
Here $\|Y\|_{L^1}$ is the integral of $|Y|$. The number $\kappa$ does not depend
on $d$. Equation (5) does not use reflection.

## 3. Reflecting the cells

For a cell word $A_c$ let $A_c^{(c')}$ be its image in the cell $c'$ under
the group generated by the reflections in the faces. Only the identity of
that group fixes a cell. By §4 of the hierarchy note the maps on words
satisfy the relations of that group up to a sign on odd words, and a
translation by a period gives an odd word a minus. A product over cells of
words of definite parity is thus defined up to a sign, as is a change of the
order of odd factors. We estimate absolute values.

**Chessboard estimate.**
$$
 \Big|\omega_d\Big(\prod_{\substack{c\\\mathrm{cells}}}A_c\Big)\Big|
   \le\prod_{\substack{c\\\mathrm{cells}}}
     \Big|\omega_d\Big(\prod_{\substack{c'\\\mathrm{cells}}}
                        A_c^{(c')}\Big)\Big|^{1/M^4}.                \tag{6}
$$
We give the proof for even $M$, since no power of two is available. In one
axis let $\Phi(\mathbf a)$ be the absolute value for an assignment
$\mathbf a$ of finitely many given words to the $M$ slabs. A product in one
half is $\Theta G$ up to a phase, for a product $G$ of reflected words in
the other. By (1) and Cauchy–Schwarz
$\Phi(\mathbf a)^2\le\Phi(\mathbf a')\Phi(\mathbf a'')$, where
$\mathbf a',\mathbf a''$ repeat by reflection the two halves of $\mathbf a$.
Both arguments of the form are taken in one half, and words of opposite
parity pair to zero, so the sign rule after (1) does not matter. Scale each
word so that its constant assignment has $\Phi\le1$, by an arbitrarily large
factor if that value is zero. Suppose the maximum of $\Phi$ exceeds one.
Among the maximizers choose one with the longest run of a repeated word. If
the run is shorter than $M$, reflect the half which contains the run and has
a face at its end, or $M/2$ slabs of the run if it is that long. By the
inequality the result is again a maximizer, with a longer run. So a constant
assignment is a maximizer, a contradiction. If a constant value is zero the
scale was arbitrary, so $\Phi(\mathbf a)=0$ whenever that word occurs. This
proves the one-axis bound. A product over a row of cells is a word for the
slabs of the next axis. Four applications give (6). $\square$

Put one word $A$ in one cell and the identity in the others. The right side
of (6) is one filled value to the power $M^{-4}$, since $\omega_d(1)=1$.
Reflections preserve $\delta$, the buffer, $\|Y\|_{L^1}$ and the maximum
$C^4$ norm. By (5),
$$
 \boxed{\displaystyle
  |\omega_d(A)|\ \le\ \kappa\,\|Y\|_{L^1}
      \prod_{\substack{1\le\nu\le p\\\mathrm{marks}}}\|f_\nu\|_{C^4}
      \qquad\text{for all selected }d\ge2\ell,}                       \tag{7}
$$
with $\kappa=\kappa(s,p,\ell,\delta)$ independent of $d$. The quotient is by the
original vacuum of the same torus. Its extensive cost appears only
to the power $M^{-4}$.

## 4. A four-space limit

Take $q=1$ and $k$ large. Any compact set lies in one cell at a positive
margin after a choice of the faces. Extend the map $Y\mapsto\omega_d(OY)$
from gauge-invariant $Y$ of each parity to all $Y$ by gauge averaging, which
does not increase $\|Y\|_{L^1}$. By (7) and $L^\infty=(L^1)^*$ it is given
by a density on the level-$s$ links and tags of the cell, bounded by
$\kappa$ in the dual norm. Choose countable dense sets of profiles and of
integrable $Y$, for all $s,k,p$, rational $\delta$ and all faces. A diagonal
over the selected periods and (7) give **one** subsequence and a functional
$\omega_\infty$ on the words of compact support at each level $s$. A
level-$s$ word equals its conditional transfer to a finer level, by buffer
(1), and the enlarged reads stay in the cell. This relation is linear and
exact at every $d,N$. The transfer depends on $d,N$ only through the fitted
$\beta_j,z_j$ of finitely many levels, which are bounded uniformly in $d,N$
by [trajectory §§2 and 4](overlap_occupied_trajectory_dec24.md). Take them
convergent in the same diagonal. The kernel
[density (3)](overlap_mixed_density_dec25.md) on the finitely many bonds and
choices of a cell is bounded and continuous in these numbers, so the
transfer is bounded on $L^1$ and the transferred words converge in $L^1$.
Then (7) at the finer level passes the relation to the limit. So the
functionals at different $s$ are consistent, and a word reading several
levels is defined at its finest one. The cell does not enter the definition
of $\omega_d(A)$, only $\kappa$. We have
$$
  \omega_\infty(A)=\lim_{d\to\infty}\ \lim_{N\to\infty}\omega_{d,N}(A).
$$
The order is cutoff first, then volume. The bound (7) passes to the limit.
So does (1), in the half above each plane $x_\mu\in(\mathbb Z+\tfrac12)a_0$
and both parities, since the opposite plane leaves every compact set.
Translations by $a_0\mathbb Z^4$ and the **proper** signed permutations
about the points of $((\mathbb Z+\tfrac12)a_0)^4$ are exact symmetries at
each period, by §4 of the hierarchy note, and pass as well.

We do not obtain uniqueness, clustering, continuous translations or
rotations, a lower bound showing that $\omega_\infty$ is not trivial or
Gaussian, or a bound uniform as $s\to\infty$ or in $p$. The four-space
functional has not been compared with one obtained from thermal boxes.

## 5. The thermal prescription on spatial axes

The proof of (1) does not cover an axis with periodic spin. For **free**
massless gluinos at trivial holonomy the form there is negative on some
words. Reflect a periodic axis of length $D$. Let
$S(\tau,x)$ be the real vector in the free propagator $S_\mu\gamma_\mu$, with
$\tau$ along that axis. It is odd and has period $D$ in $\tau$. For a normal
ordered charged bilinear $O$ the two contractions give
$$
 \langle\Theta(O(\tau',x'))\,O(\tau,x)\rangle
             =c\,|S(\tau+\tau',x-x')|^2,\qquad c>0 .                  \tag{8}
$$
Oddness and periodicity give $S(D/2,0)=0$. The function
$S(D/2,\cdot)$ is not zero, since its Fourier coefficient at transverse
momentum $q\neq0$ is a nonzero multiple of $q/(|q|\sinh(D|q|/2))$. Choose
$x_0$ with $S(D/2,x_0)\ne0$. Then
$$
 F=O(D/4,0)-O(D/4,x_0)\quad\text{has}\quad
 \langle\Theta(F)F\rangle=-2c\,|S(D/2,x_0)|^2<0 .                    \tag{9}
$$
The sign persists for smooth profiles near the two points, also with
$\tau$ moved slightly off $D/4$.

**Equation (9) does not decide the interacting case.** The torus integral
includes flat holonomies along the reflected axis. A holonomy $\theta$ gives
the two charged colors a phase, and their contribution at $\tau+\tau'=D/2$,
$x=x'$ is $c'|S_\theta(D/2,0)|^2$, which need not vanish. The reviewer of this
note tested this numerically for free fields on a cubic torus with
antiperiodic time, periodic space and trivial holonomy on the other axes.
Averaging $\theta$ with weight Haar times the free fermion factor made the
form of $F$ positive. The signer recomputed it at six displacements $x_0$.
The form was at most zero at trivial holonomy and positive after the average
at each of them. This covers bilinears and one holonomy only and is not in
the checker. We claim neither (1) nor its failure for the thermal
ensemble on spatial axes. Its time reflection alone gives (6) on one axis.
The filled words then cost $e^{CV_s/M}$, still exponential in $d^3$.

## 6. Relation to the gates

For the all-antiperiodic prescription, (7) addresses the third clause of
[C18](../../milestones/catalog.md#c18), on exponential volume losses. It
addresses the second clause only in the volume and on this dictionary. It
also gives the volume-uniform estimate of
[D10](../../milestones/catalog.md#d10) on this dictionary. Section 4
addresses the reflected form of [D07](../../milestones/catalog.md#d07) on
the same functional. The hypotheses recorded there for this route specify
periodic spatial and antiperiodic temporal spin. A change of the
finite-volume prescription is therefore a **scope decision**. Three further
points are unmet requirements and not questions of scope: the separated Ward
reading that fixes the renormalization scale, the elementary fields and
measured tags, and center flux sectors other than the trivial one. **No
grade change is requested.** The gates stay partial.

## 7. Finite check

    python3 -I -B -W error check_overlap_antiperiodic_dec25.py

Besides the items of the hierarchy note the
[checker](check_overlap_antiperiodic_dec25.py) tests (6) in one axis for
random operators with $M=2,4,6$, and in two successive axes on a small
ferromagnet. For the free comparison state it tests (6) with the actual
reflections and seam signs, for odd and even words, on four axes with $M=2$
and on one axis with $M=4$. It confirms the sign rule after (1) on
one-fermion words, and that the bound fails on a periodic axis at trivial
holonomy. It tests the exponent in (3), the divisibility in §1, and (8)–(9)
with a finite momentum cutoff, where $\Theta$ and $c>0$ are inputs. It does
not test (1), (4), the overlap ensemble or any uniform estimate.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
