# Cancellation of a transported adjoint word in the hard quartet integral

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01, D02 and E11. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior main **10e9360503826775fbeb999443673ab4233d4023**.

Use the half overlap and the hard measure $\nu$ of
[the divergence estimate (1)–(3)](overlap_quartet_divergence_dec19.md).
Fix the two windows and one of the two spatial tests of
[the real openings (1)–(3)](overlap_quartet_masks_dec19.md)
at **eb9f7a7d3a7ce3c3bcfde03b2c789f3b98ed24f7**.
Write $M_1=C N^2\beta$, $M_2=C N^6\beta^4$ for the respective
upper bounds on $\nu$. The constants may be enlarged for fixed
relaxations of the tests with strictly separated spectral margins.

## 1. Statement

Fix $0<\theta<1$ and $L=\lceil N^\theta\rceil$. Prescribe a list
of at most $V^c$ ordered words of $L$ distinct positive fine links
per word, with any fixed $c$. Words in the list may overlap.
Require that each word contains at least $\delta L$ regular links
in the sense of (1) of the real openings. This additional test
will be applied to consecutive subpaths of the actual averaging
trees. One can use different fixed regularity constants for the
spatial test and the word test.

There is a **common** smooth weight $0\le\chi\le1$ equal to one
on the prescribed event including the spatial test and the
spectral window. Its support inside the gauge support satisfies
fixed relaxations of all three tests. In particular
$\int\chi\,d\nu\le M_j$ for spatial test $j$. Take any one
word with product $W$, written in its given order. For any
uniformly bounded function $F$ of the other links and of $W$
that is a polynomial of bounded degree in adjoint entries of $W$
with Haar mean zero at each exterior, and any fixed product $B$
of entries of the moving projection $P$, we have for every $m>0$
$$
            \boxed{\displaystyle
            \left|\int\chi B F\,d\nu\right|\le C_m N^{-m}.}           \tag{1}
$$
Exterior dependence can be measurable. Constants include the degree,
number of entries, bounds, list exponent and fixed test margins.
This concerns the unsquared hard density, including its values at
an exact neutral zero. The cutoff is constructed below independently
of the chosen word and of $B,F$.

## 2. A flow on a real word

Choose a smooth weight $0\le\xi_e\le1$ equal to one on the
regular-link test, supported inside a fixed relaxation. Use the
product of smooth cutoffs in $Vh_e$, $N^2\operatorname{Tr}(w_eJ^2)$
and the incident plaquettes. The second cutoff and the plaquette
cutoffs gate the first one. In every derivative of that product
which can be nonzero, **both** numerical upper bounds and the
compact collar condition hold with relaxed constants.

For the selected word use the prefix $W_e$ strictly before $e$.
Fix a fundamental generator $X$ of unit norm and rotate the links
by the following vector field $\mathcal L$ in raw left angles:
$$
       Y_e=W_e^{-1}XW_e,\qquad
       \mathcal L U_e=\xi_e Y_e U_e
          \quad(e\text{ in the word}),\qquad
       \mathcal L W=\omega X W,\quad
       \omega=\sum_{\substack{e\\\mathrm{word}}}\xi_e .              \tag{2}
$$
All other links are fixed. In particular
$\mathcal L W_e=(\sum_{f\ {\rm before}\ e}\xi_f)X W_e$,
so $\mathcal L Y_e=0$. Dependence of the speeds on the whole field
is allowed. The group divergence relative to product Haar is
$$
                    \operatorname{div}\mathcal L
                     =\sum_{\substack{e\\\mathrm{word}}}
                                    \partial_{e,Y_e}\xi_e .          \tag{3}
$$
Indeed $Y_e$ is independent of $U_e$, and a fixed left rotation
has zero divergence. We work on a slightly enlarged separated
window. Extend the field smoothly by a cutoff equal to one there,
with support strictly inside a still larger separated window
with Wilson gap. The existence of the spectral cutoffs is also
shown below. Outside the positive gauge support no formula for the
density is needed. Any face near its collar boundary has all four
speeds identically zero. Hence the flow preserves the open gauge
support in both time directions. All formulae are local on the
region where the extension is one.

## 3. Derivatives with a changing set of moving links

Put $M=\sqrt L$. For every fixed $k\ge1$ we will use
$$
 \begin{aligned}
 |\mathcal L^k\xi_e|+\| \mathcal L^k P\|_{\rm HS}&\le C_k M^k,\\
 |\mathcal L^k \omega|+|\mathcal L^k\operatorname{div}\mathcal L|
                                      &\le C_k L M^k,\\
 |\mathcal L^k\log(p_{\rm hard}w)|&\le C_k\beta L M^{k-1}.
 \end{aligned}                                                        \tag{4}
$$
Here $w$ is the whole gauge density relative to product Haar.
The divergence bound also holds at $k=0$. The constants require
no hard-column or low-density supremum off the moving links.

We give details of the induction. At the current point the link
angle derivatives of orders $1,\ldots,k$ along the flow cost
$C_l M^{l-1}$ at order $l$ by the speed bounds through $k-1$
and the constant axes. All nonzero jets are on at most $L$ links
satisfying the relaxed regularity test at that point. In estimates
for fixed $k$ use a finite list of slightly larger upper bounds
if a cutoff is at an endpoint. Use $R=(\zeta-G)^{-1}$ on the
separating circle or at $\zeta=\pm\mathrm i$. The same operator
estimates apply to
$R_*=(G+\mathrm iP)^{-1}$ at the base, since $|R_*|\le C J$.
For a derivative $G^{(l)}$ along the flow we have
$$
 \begin{aligned}
 \|G^{(l)} R\|_{\rm HS}+\|R G^{(l)}\|_{\rm HS}&\le C_l M^l,\\
 \|G^{(l)}P\|_{\rm HS}&\le C_l M^l N/\sqrt V ,
                    &&1\le l\le k.                                  \tag{5}
 \end{aligned}
$$
In fact each derivative of $H$, the original Wilson stencil,
is a sum of blocks of norm at most $C_l M^{l-1}$ on the two
endpoints of each moving link. Its operator norm has the same
bound by bounded incidence. On a Wilson contour let $R_H$ be
its resolvent. For $T=R,R_*$ or $P$ one has
$$
 \|H^{(l)} R_H T\|_{\rm HS}^2\le C_l M^{2l-2}
      \sum_{\substack{e\\\mathrm{moving\ links}}}\|w_e^{1/2}T\|_{\rm HS}^2 .
$$
This follows by squaring the bounded number of input contributions
per output site and using exponential Wilson decay from the
endpoints. The two right hand prices per link are $C/N^2$ for
the resolvents and $C/V$ for the low projection. Multiply by
the prefactor $N$ in $G$ after taking the square root. In the
differentiated sign integral, all earlier insertions use their
operator bounds. This proves (5), also for adjoints.

For each link $e$, writing $B_e=w_e^{1/2}$, the resolvent formula
with (5) yields
$$
 \begin{aligned}
 \|B_e R^{(k)}\|_{\rm HS}&\le C_k M^k\|B_e J\|_{\rm HS},\\
 \|P^{(k)}\|_{\rm HS}&\le C_k M^k N/\sqrt V,\\
 \|B_e P^{(k)}\|_{\rm HS}
 &\le C_k M^k (N/\sqrt V)
                 \big(\|B_eJ\|_{\rm HS}+\|B_eP\|_{\rm HS}\big).
 \end{aligned}                                                        \tag{6}
$$
For the second and third inequalities multiply the differentiated
Riesz integral by $P$ on the right. The rightmost insertion now
uses $G^{(l)}R P=G^{(l)}P R$, while all middle factors use (5).
This gives the bounds on $P^{(k)}P$, including its localization
on the left. For the complementary input differentiate $P^2=P$.
The missing term $P P^{(k)}(1-P)$ is the adjoint of
$(1-P)P^{(k)}P$, with left localization bounded by
$\|B_eP\|_{\rm HS}\|P^{(k)}P\|$. Other terms on that input are
products of lower derivatives already controlled by induction.
This proves (6) for both inputs. The same first bound holds
for $R_*^{(k)}$ by differentiating the inverse with $G^{(l)}+
\mathrm iP^{(l)}$ and using (5)–(6). Right localizations follow
by adjoints.

At every link where its cutoff or a derivative is active,
$\|B_eJ\|_{\rm HS}\le C/N$, $\|B_eP\|_{\rm HS}\le C/\sqrt V$.
Since $N/\sqrt V=1/N$, (6) gives
$\|B_e P^{(k)}\|_{\rm HS}\le C_k M^k/\sqrt V$ there.
Write the two statistics in $\xi_e$ as
$V\|B_eP\|_{\rm HS}^2$ and $N^2\|B_e R_{\mathrm i}\|_{\rm HS}^2$.
Their $k$-th derivatives and the incident face cutoff derivatives
are bounded by $C_k M^k$ on that support. This proves by induction
the claimed speed bounds, beginning with $0\le\xi_e\le1$.

For (3) one needs one extra **partial** derivative on its own
link. At the point on the orbit introduce an additional raw left
rotation by angle $t$ along the constant $Y_e$ after the flow.
Only regular $e$ in the relaxed sense can contribute. In the
preceding formulas one derivative in $t$ of the stencil, possibly
also differentiated $l$ times in flow time, uses just that one
endpoint pair with cost $C_l M^l$. Consequently in (5) it costs
$C_l M^l$ with the resolvent or $C_l M^l N/\sqrt V$ with the
low input. To check a product where it is not the last insertion,
bound this block by its operator norm and use the last insertion
as before. The mixed resolvent and projection estimates (6)
therefore have the same $M^k$ bound with one partial derivative
and $k$ flow derivatives, using the product rule on the
two-parameter family. The speeds stay those of the original orbit
before the extra rotation. Thus
$|\mathcal L^k(\partial_{e,Y_e}\xi_e)|\le C_k M^k$.
Summing proves the second line of (4).

## 4. The determinant and the two opening tests

For the last line of (4), the gauge factor uses at most $6L$
faces, each hit with cost $C_k\beta M^{k-1}$ away from its collar
boundary. For the fermions use the identity
$$
 \log p_{\rm hard}
   =\tfrac12\log|\det(G+\mathrm iP)|
      -\tfrac12\log|\det(GP+\mathrm i1)|
      -\tfrac{12V-4}{2}\log(2N).                                     \tag{7}
$$
The second determinant has modulus one on the complementary
block. Its log derivatives of order $k$ cost $C_k M^k$ since
$GP$ uses the same Riesz formula with numerator $\zeta$,
its derivatives have bounded rank at each fixed order by
differentiating a rank-four product (equivalently, finite
differences of $k+1$ rank-four matrices), and its shifted inverse
has norm at most one. For the first determinant take the real
part of the log derivative. Every trace with at least two
insertions of $(G+\mathrm iP)^{(l)}R_*$ is bounded by $C_k M^k$
using (5)–(6) on two Hilbert–Schmidt factors and operator norm
on the rest. The one-insertion trace with $P^{(k)}$ costs
$C_k M^k$ by the rank bound. In the remaining
$\operatorname{Tr}(G^{(k)}R_*)$ use the rightmost differentiated
Wilson stencil on each term of the sign contour. With its adjacent
Wilson resolvent times $R_*$ it has trace norm at most
$C_l L M^{l-1}/N$ by summing the bounded-rank contributions
of the moving links, each with endpoint resolvent norm $C/N$.
Other insertions use operator norm. This gives $C_k L M^{k-1}$
after the factor $N$. Thus (4) follows.

We also need smooth scalar tests for the first and second openings.
For a fixed link or pair multiply each expression below by
smooth regularity cutoffs on every link of that pattern:
$$
 \begin{aligned}
 &V^2\sum_{\substack{i\\\mathrm{axes\ of}\ e}}\|A_i\|_{\rm HS}^2,\qquad
   V^2\sum_{\substack{i,j\\\mathrm{axes\ of}\ e,f}}\|S_{ij}\|_{\rm HS}^2 .
 \end{aligned}                                                        \tag{8}
$$
The resulting quantities are bounded and have derivatives of
order $k$ bounded by $C_k M^k$. Here is the verification.
Each raw $D_i$ is localized between the two copies of $B_e$,
with middle norm after $k$ derivatives bounded by $C_k M^k$.
For $D_{ij}$ use $B_e,B_f$ in both orders. Indeed one can
differentiate the fixed Wilson contour with the two independent
raw marks applied **after** the flow. At fixed marks the complex
Wilson resolvents are uniformly bounded between exponential
distance weights. Every flow derivative of their stencils has
norm at most $C_l M^{l-1}$ also after this conjugation, by bounded
incidence. The marked stencils still have their two fixed endpoints.
This proves the localization through all product-rule terms.
The same proof works for $G_i=2\,\mathrm{chir}\,D_i$.
For the hard leg in (2) of the real openings use
$$
        D_h^{-1}=2N(1-P)R_*\,\mathrm{chir}.
$$
On a regular marked link the derivative of order $k$ of
$B_eD_h^{-1}$ has Hilbert–Schmidt norm at most $C_k M^k$ by (6).
For the term with undifferentiated $1-P$ subtract $B_eP$
after bounding $B_e R_*^{(k)}$. The factor $N$ is absorbed by
$\|B_eJ\|_{\rm HS}\le C/N$. On each outer leg the corresponding
bound for $B_eP$ is $C_k M^k/\sqrt V$. The two low legs thus
supply $1/V$ in every marked matrix in (8).

For either test, take an additional smooth cutoff of the
corresponding unweighted statistic in (8), one above $\delta^2$
and zero below $\delta^2/2$, times the regularity cutoffs.
Sum over links or translates and divide by $V$. This scalar is
at least $\delta$ on the original event, and above $\delta/4$
it supplies a fixed relaxation of the event by counting its
nonzero terms. It has the same $C_k M^k$ derivative bounds.
Use smooth cutoffs of this average to impose the test.

## 5. Common localization and a logarithmic derivative moment

Here are details of the other factors of $\chi$. Choose nested
fixed relaxations of the low upper and fifth lower thresholds,
all strictly separated. On the largest separated neighborhood
use $\|GP\|_{\rm HS}^2/4$ for the squared low height. To cut
off a fifth height below $g'$ while keeping all heights at or
above $g>g'$, take $g'<g_*<g$ and
$$
 T=(1+g_*^2)(1-P)(1+G^2)^{-1},\qquad p=\lceil C\log N\rceil .
$$
Use a smooth cutoff of $\operatorname{Tr}T^p$, one below one
and zero above two. At height at least $g$ this trace is at most
$12V[(1+g_*^2)/(1+g^2)]^p\le1$, and at height at most $g'$
it is at least $[(1+g_*^2)/(1+g'^2)]^p>2$. The derivatives
$T^{(l)}$ have operator norm at most $C_l M^l$ by (5)–(6).
Their Schatten $p$ norms have at most the extra factor
$(12V)^{1/p}\le C'$. On the active region the undifferentiated
$T$ has Schatten $p$ norm at most $2^{1/p}$. Hölder on each
trace of $p$ factors therefore bounds derivatives of order $k$
of the cutoff by $C_k (p M)^k$. This construction extends by
zero across the outer window. Use it also to construct the
extension in §2, with wider margins. Neither a derivative of an
individual hard eigenvector nor a hard internal spacing enters.

For the list use the positive diagonal matrix with entries
$$
 \frac{1-\omega'/L}{1-3\delta/4}
$$
for the speeds $\omega'$ obtained by summing the same link
test on each listed word. Decrease $\delta$ below one if necessary.
The trace-power cutoff just constructed, with $C$ enlarged
depending on $c,\delta$, equals one when every speed is at least
$\delta L$ and vanishes if any speed is at most $\delta L/2$.
The same derivative proof works even on overlapping words since
(6) holds also at regular links outside the chosen word.
Multiply these factors with the spatial one in §4 and restrict
to the neutral component. We obtain
$$
                    |\mathcal L^k\chi|\le C_k(M\log N)^k.             \tag{9}
$$
These choices and bounds are independent of which single word
is being tested.

Let $b_{\mathcal L}$ be the logarithmic derivative of the complete
hard volume form along the flow,
$$
 b_{\mathcal L}=\operatorname{div}\mathcal L+
                       \mathcal L\log(p_{\rm hard}w),\qquad
 H_L=\sqrt{\beta}\, L^{3/4}.
$$
The estimate (4) for $k\ge1$ gives
$$
                |\mathcal L^k b_{\mathcal L}|
                \le C_k\beta L M^k\le C_k H_L^{k+1}.                  \tag{10}
$$
The zeroth bound needed here is an **integral**. On the support
of $\chi$, every orbit through times $|t|\le H_L^{-1}$ stays in
the larger separated window and keeps the relaxed spatial test
for sufficiently large $N$. To see this use fixed nested scalar
cutoffs with slack in all parameters of §4 and the height tests.
The outer cutoffs equal one on the inner support. Until their
first exit the derivative of each is bounded by $C M\log N$.
Their change is bounded by $C M\log N/H_L$, which tends to zero,
so the outer cutoffs stay above one half. This argument can be
performed within the region where the extended vector field
agrees with (2). It needs no uniform lower bound for a single
collar factor that does not move.

If $F_t$ denotes the flow, the ratio of the pulled-back density
to the initial density at a positive point is
$$
 \frac{F_t^* d\nu}{d\nu}
     =\exp\!\left(\int_0^t b_{\mathcal L}(F_s U)\,ds\right)
     \ge \exp\!\big(t b_{\mathcal L}(U)-C H_L^2 t^2\big) .
$$
Use the two fixed times $\pm H_L^{-1}$. Their images lie in the
enlarged set whose mass is bounded in §1 by $M_j$. Integration
of the two inequalities gives
$$
 \int_{\operatorname{supp}\chi}
    \exp\!\left(|b_{\mathcal L}|/H_L\right)d\nu
       \le C M_j .                                                    \tag{11}
$$
Only first powers of the incoming and image measures have
occurred. This also verifies the sign of the divergence in (10).

## 6. Integration along the prefix rotation

In the finite-dimensional space of polynomial functions of $W$
of the given degree, decompose the Haar-centered part as a sum
of components satisfying
$$
              F(e^{tX}W)=e^{\mathrm i n t}F(W),\qquad n\ne0 .         \tag{12}
$$
The axes may vary between summands. Indeed use left translations
in Haar $L^2$ and the three Pauli circles. The orthogonal
complement of the sum of their nonzero frequency spaces consists
of vectors invariant under all three circles. They generate
$SU(2)$, so this complement is exactly the constants.
Choose a fixed linear right inverse of the finite-dimensional
sum map on the centered space. Norm equivalence gives uniform
supremum bounds on the summands and preserves exterior
measurability. For each summand take its own (2), with the same
$\chi$ for all. Then $\mathcal L F=\mathrm i n\omega F$.

For an amplitude $a$ supported on $\operatorname{supp}\chi$ the
integration-by-parts step replaces it in the integral against $F$
by
$$
              -(\mathcal L+b_{\mathcal L})\frac{a}{\mathrm i n\omega}.
$$
Use a smooth inverse agreeing on a neighborhood where
$\omega\ge\delta L/2$. This step follows by the change of
variables in §5, differentiating at zero. Only the selected
links move. All incident factors on a moving link have a fixed
positive margin, so the logarithmic derivative multiplied by
the density is integrable at each cutoff, including iterates.
Equivalently one can integrate on each fixed exterior first.

By (4) the $k$-th derivative of $1/\omega$ there costs
$C_k M^k/L$. The product $a=\chi B$ has derivatives bounded by
$C_k H_L^k$ using (6), (9) and $M\log N\le H_L$ eventually.
After $k$ steps each term has $k$ inverse-speed factors, and
a total derivative order $k$ counting each $\mathcal L^l
b_{\mathcal L}$ as order $l+1$. Thus (10)–(11) give
$$
 \left|\int\chi B F\,d\nu\right|
        \le C_k M_j(H_L/L)^k
        =C_k M_j\,\beta^{k/2} L^{-k/4}.                              \tag{13}
$$
Indeed a term with $q$ undifferentiated logarithmic derivatives
uses $\int_{\operatorname{supp}\chi}|b_{\mathcal L}|^q\,d\nu
\le C q! M_j H_L^q$. Taking a fixed sufficiently large $k$
for any prescribed $m$ proves (1).

The list test is still a hypothesis. In particular this statement
does not estimate the probability that a long path has too few
regular links under the massless or terminal gauge law.

Signed by OpenAI Codex GPT-6 /root.
