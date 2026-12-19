# Physical contact and protected saturation for any fixed low cluster

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01, D02 and E11. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior main **10e9360503826775fbeb999443673ab4233d4023**.

Use [the cluster opening (1)–(2)](overlap_cluster_opening_dec19.md)
at **5bb1faa2b6ad9820250b449cc80192ee849645d4** and
[the terminal tree (1)–(4)](overlap_quartet_tree_dec19.md)
at **84d884f7e339cd5178c5cbdfeb85398e33f4ff92**.
All low projections, plane dimensions and hard products below
are those of the whole cluster, including the $2h$ excess complex
zeros. Keep $q,h$ fixed and all spacings within the cluster
unrestricted.

## 1. The physical estimate

Use $0<\theta<1/4$, $L=\lceil N^\theta\rceil$, and intersect
$\mathcal E$ of the cluster opening with the path test of
the terminal tree, using the actual $P$ in every test of
[regularity (1)](overlap_quartet_masks_dec19.md).
Call the intersection $\mathcal T$.
Take any fixed bounded terminal rows in an ordered word $I$ at
$b=N/32$, with the complete contacts in the original positive
Majorana convention. Denote the pure noise coefficient by
$I_{\rm contact}$ in the same order. The bounds hold for
absolute values on the indicated sets, hence for arbitrary
measurable restrictions and bounded gauge spectators. For
$h=0$,
$$
 \boxed{\displaystyle
 \frac{1}{Z_0}\int_{\mathcal T}|I-p_0 I_{\rm contact}|\,d\mu_\beta
       \le C\beta^C \frac{L^4}{N}.}                                  \tag{1}
$$
For $h>0$,
$$
 \boxed{\displaystyle
       \int_{\mathcal T}|I|\,d\mu_\beta
        \le C\beta^C \left(\frac{L^4}{N^5}\right)^h Z_{\rm red}.}     \tag{2}
$$
The right side of (1) tends to zero. For $h=2$ the factor in
(2) before $Z_{\rm red}$ is at most $C\beta^C N^{-10+8\theta}$.
This is a comparison with the full unprojected minimally
saturated coefficient in the specified sector. To use (2) in
vacuum units one must still multiply by $Z_{\rm red}/Z_0$.

## 2. A smooth common weight for every pair in (1) of the opening

All hypotheses may be relaxed by fixed margins. Use smooth
cutoffs for the separated heights, index, total deficit, trace
and the list of all length-$L$ subpaths as in
[the real rotations §§2–5](overlap_quartet_rotations_dec19.md).
For the total deficit the derivatives of its ratio to $V/\beta$
are bounded by $C_k\beta L M^{k-1}/V$ at flow order $k\ge1$,
where $M=\sqrt L$ as in that proof. The trace cutoff uses §5
of the terminal tree. For more than one quartet impose the
upper height test on the largest low height. In detail, take
$s_0<s_*<s_1$ below the relaxed complementary threshold and
a smooth cutoff of
$\operatorname{Tr}[(GP/s_*)^{2p}]$, one below one and zero
above two. At heights at most $s_0$ the trace is at most
$(4q+2h)(s_0/s_*)^{2p}<1$, and at any low height at least
$s_1$ it is at least $(s_1/s_*)^{2p}>2$ for a fixed sufficiently
large integer $p$. The bounded-rank Riesz derivatives with
numerator $\zeta$ give the same flow bounds as for the single
quartet. Use the high-space trace power there for the lower
height on the complementary spectrum.

We construct a smooth minorant of the **relaxed** co-presence
condition equal to one on the original event. Omit it for $q=0$.
At site $x$ use $P_x$ for the site projection and form
$$
         V\operatorname{Tr}(P_x P),\qquad N^2\operatorname{Tr}(P_x J^2).
$$
Their spatial means are bounded by $4q+2h,C_0$ respectively.
Omit sites at which either exceeds a fixed $A$ large enough
that fewer than $\epsilon V/2$ sites are lost. For a unit
pair $u,w$ as in the opening, on each retained witness to
$V|u(x)|\,|w(x)|\ge\epsilon$ one has
$$
              V|u(x)|^2,\ V|w(x)|^2\ge\epsilon^2/A .
$$
Use smooth cutoffs between zero and one. For both upper tests
use one through $A$, zero from $2A$ on. For the two lower tests
use one above $\epsilon^2/A$, zero below $\epsilon^2/(2A)$.
Let $f(u,w)$ be the spatial average of the product of the four
cutoffs. Thus $f\ge\epsilon/2$ on the original event for all
pairs. If $f\ge\epsilon/8$ for every pair then the last clause
of (1) of the opening holds with a smaller fixed constant.

In orthonormal coordinates on the two unit spheres, $f$ is
uniformly Lipschitz since on active sites each rescaled
evaluation $\sqrt V P_x P$ has norm at most $\sqrt{2A}$.
Integrate a smooth cutoff of $f$, equal to one below
$\epsilon/4$ and zero above $3\epsilon/8$, over independent
uniform probabilities on the two unit spheres. The resulting
scalar is zero on the original event. If any pair has
$f<\epsilon/8$, it is bounded below by a fixed $c>0$ by the
volumes of two fixed spherical balls. Use a final smooth
cutoff equal to one at zero and vanishing from $c/2$ on.
The result is independent of the choice of frames.

Along a prefix flow use local orthonormal frames obtained by
projecting a base frame into each moving chiral plane and
multiplying by the inverse square root of its Gram matrix.
Their derivatives of order $k$ have norm at most $C_k M^k$
by (6) of the rotation proof and the Gram formula at the base.
On active sites their site restrictions cost
$C_k M^k/\sqrt V$, by the last line of (6) there with $P_x$
in place of $B_e$. This substitution holds in that estimate
since the left multiplier enters only through its products
with $P$ and $J$. The site statistic for $J$ uses the first
line there with the same substitution. All derivatives of
the sphere average can therefore be taken under the integral,
with bounds $C_k M^k$, also when some sites leave the active
set. This proves the required smooth test. Take its product
with the other cutoffs and call it $\chi$.

## 3. The density used in the word estimate

For clarity, in this section keep unnormalized measures so
that no positivity of $Z_{\rm red}$ is required. Use
$$
 d\lambda=\frac{p_{\rm hard}}{(2N)^{2q}}\,d\mu_\beta,\qquad
 z_j=2N\sigma_j,\qquad
 B=\prod_{\substack{1\le j\le q\\\mathrm{paired\ quartets}}}
                     \big(z_j^2+(2N/V)^2\big).
$$
We use $d\lambda$ only on the separated window. The measure
$B\,d\lambda$ is exactly the left density of (2) of the opening.
On any fixed enlarged test event as above,
$$
         \int B\,d\lambda\le C\beta^C Z_{\rm red},\qquad
         \int d\lambda\le C\beta^C N^{6q} Z_{\rm red} .              \tag{3}
$$
The second inequality uses $B\ge(2N/V)^{2q}$. These estimates
do not use the path condition. The scalar $B$ is smooth on
this window, including at accidental kernels. Indeed the
power sums of the $q$ squared heights of orders $k\ge1$ equal
$\operatorname{Tr}((GP)^{2k})/4$. The $2h$ forced zeros add
nothing, and the number $q$ fixes the zero-th power sum.
Newton's identities give the product as a polynomial in the
first $q$ power sums and the scalar $(2N/V)^2$.
Its derivatives of fixed order $k$ under a prefix rotation
are bounded by $C_k M^k$, using the fixed-rank Riesz formula
with numerator $\zeta$. In particular one never estimates
a derivative of the logarithm of this possibly small scalar.

Apply the prefix proof to $d\lambda$. The estimates (5)–(6)
there use only fixed rank, the separated windows and regularity
on moved links. In its (7) the constant becomes
$-(12V-4q-2h)\log(2N)/2$ and the rest is unchanged. The common
smooth cutoff above has derivative bound $C_k(M\log N)^k$.
Choose nested tests so that the support lies in a fixed
relaxation, and use the same construction with further slack
on its thresholds for the orbit times of (11) there. Then
(3) bounds the incoming and image masses by
$C\beta^C N^{6q} Z_{\rm red}$. The same integration by parts
as in (13) there gives an error at most $C_m N^{-m}Z_{\rm red}$
for every fixed $m$, even after multiplying by $B$ and a fixed
product of entries of $P$ or $J^2$.

For $X=\operatorname{Tr}(Q_b P Q_b^*)$ the tree calculation
therefore yields for every fixed integer $k\ge1$
$$
 \begin{aligned}
 \int_{\mathcal T} X^k B\,d\lambda
       &\le C_k\beta^C (L^4/V)^k Z_{\rm red},\\
 \int_{\mathcal T} \operatorname{Tr}(Q_b J^2 Q_b^*)B\,d\lambda
       &\le C\beta^C L^4 Z_{\rm red}/N^2 .
 \end{aligned}                                                        \tag{4}
$$
In the nonoscillatory terms the common scalar $B$ remains
unchanged through all Haar projections. Here it is the **first**
bound in (3) that pays for the short groups. The low square
sum is $4q+2h$ and the $J$ square sum is at most $C N^2$
there. For $q=h=0$ the empty projector has $X=0$ and only
the second estimate is needed, with the height test on the
first singular value. No contact or original coefficient is
replaced by $B$ in the measure defining the problem.

## 4. All low exterior minors

Expand the exact contacts and each mean row into its $P$ and
$1-P$ parts. With $2k$ rows assigned to $P$ a nonzero term
requires $h\le k\le h+2q$. The hard pairing estimate of
[the one-quartet calculation §4](overlap_quartet_tree_dec19.md)
costs a fixed constant after factoring out $p_{\rm hard}$.
The product of the $2k$ low row norms is at most $C (X/b)^k$.
In the low skew matrix there are $h$ forced zero pairs and
two pairs for each $\sigma_j$. The complementary minor has
modulus at most the product of the $2q+h-k$ largest pair
singular values. This follows by the exterior power bound
after orthonormalizing the rows, with their Gram volume
bounded by the same product of norms. Remove the $h$ zero
pairs first. Replacing the other $2q$ pair values by
$(\sigma_j^2+V^{-2})^{1/2}$ twice per quartet can only
increase the bound. Omitting any further $k-h$ of those
factors costs at most $V^{k-h}$. Thus the absolute measure
of the terms of this assignment is bounded by
$$
                     C (X/b)^k V^{k-h}\, B\,d\lambda .
$$
This is a complementary-minor estimate at zero as well as
off zero. By (4) its integral, for $k\ge1$, is at most
$$
 C\beta^C Z_{\rm red}
        \left(\frac{L^4}{N^5}\right)^h
        \left(\frac{L^4}{N}\right)^{k-h},                            \tag{5}
$$
using $b=N/32$. Sum the fixed list of terms. This proves
(2) for $h>0$. For $h=0$ the terms with $k=0$ contain the
original low vacuum. Among them the pure noise term is
exactly $p_0 I_{\rm contact}$ with the unmodified sign.
Every other term uses at least one hard contraction,
bounded by $C\|J Q_b^*\|_{\rm HS}$. Since
$p_0\,d\mu_\beta\le B\,d\lambda$ and its full integral is
$Z_0$, (4) and Cauchy–Schwarz give cost
$C\beta^C L^2 Z_0/N$. Together with (5) this proves (1).

This leaves the low-count and spectral-window complement,
the two tests (1) of the opening, the path condition and
the charged comparison with the actual massless vacuum.
The constants here are for each fixed $q,h$, not a summable
estimate over growing low rank.

Signed by OpenAI Codex GPT-6 /root.
