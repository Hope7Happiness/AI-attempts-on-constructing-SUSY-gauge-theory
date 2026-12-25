# The measured hierarchy and its contact matrices with four spin seams

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap B08, C14.2, C18 and D02.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input **bc55bb63ba6f08f5285d1966fa0795d2192a8239**.
Use [the radius and vacuum](overlap_ap_radius_dec25.md)
and [the source and pressure checks](overlap_ap_transfer_dec25.md).
The auxiliary resolutions $a_l$ carry the integrated
ket. The measured resolutions below use the actual
ternary map of [blocking §§1–3](uv20_exact_blocking.md),
blob **f1c9be16f985bef85869c7c86f04981537aa3ca4**.
Keep the centering and incident corrections in
[combined (4)](overlap_division_combined_dec25.md),
blob **6fbfd53078d21ae581c696f773d0260f59936f66**,
until the raw contact calculation.

## 1. The joint tags and signs

For $h=3^k$ through $3^J\le d/(32a)$ keep
the original signed $Q_h$ with the prescribed
ordered digit path. Include each label at all
its observed widths, with independently chosen
deterministic data. Use [joint (1)–(2)](overlap_division_joint_dec24.md),
blob **a6eabf5dfdace4684494449f516d7c7c81bdc2af**.
For $u=ah$ the tags on $f_h$ are
$$
              u^{3/2}\sqrt h\, f_h^T Q_h D\lambda ,
              \qquad u^{5/2} f_h^T\chi_k .
$$
Their common column before the fine dilation is
$v_h=u^2 Q_h^T f_h$. Use
$\sum_{h\ \mathrm{widths}} u^4\|f_h\|_2^2\le1$,
and also $\sum_{h\ \mathrm{widths}} u^5\|f_h\|_2^2\le1$
for the noisy ordinary tag. The norm uses counting
on the sites with the spin and color metrics.
Use also [profiles (2)](overlap_division_profiles_dec24.md),
blob **4944a3e51a6941f607060b420a0d189d982d270e**,
with the square sum on the within-cell suprema
and no noise on the original descending digit
paths. For the graph and $\widehat M$ estimates
use only these nested paths in this class.
The larger monotone path class of profiles §1
is not assigned a connector in that table.
Include the four-run and six-run prescriptions
of [graphs §1](overlap_division_graphs_dec25.md),
blob **aa92b448538733531227348424686c86db543746**,
and the fixed rays and sixteen local columns of
[contacts §1](overlap_spectrum_contacts_dec25.md),
blob **6b9c4d70be4cd2e6ff8b459dddc512e49795dd6f**.
These additional columns have no births.
Keep their original compact profiles, lifts, common
rounding, rank conventions and physical factors.

For a lifted path the spin line factors through
the signed endpoint identifications. Composition
adds winding vectors and reversal negates them.
On any measured forest edge with endpoints $v,p(v)$
this gives, for any change of lifts, the sign at
$p(v)$ times the old transporter times the sign
at $v$. Each microscopic gauge rotation cancels
at internal sites. In particular $Q'Q_h=Q_{3h}$
for the next measured mean $Q'$ and
$Q_h C^{-1} Q_h^T=C_h^{-1}$ by disjoint cells,
the signed orthogonal transports and their given
weights. The link map is periodic and a reversed
fundamental argument is the inverse of the same
product. No minus sign is put on a fundamental
gauge product.

With equation rows $F=a^{-1/2}v^T$ and ordinary
rows $\sqrt a\,v^T$ before noise, keep the joint
source order $\xi,\eta$ of joint §1. In this
note $\eta$ is the ordinary Grassmann source.
Use the full subtraction
$\exp(-\xi^T F D C^{-1}F^T\xi/2)$.
Pairing one equation and one ordinary slot leaves
$M_{pq}=v_p^T C^{-1}v_q$. There is no equation
square or equation birth. At step $l$ the noise
column is
$$
 u_{q,l}=\sqrt{a3^{l-1}}
       \sum_{\substack{l\le k\le J\\\mathrm{noisy\ widths}}}
                              v_{q,3^k}.
$$
The matrix $N$ in the source exponential is
the sum of $u_{p,l}^TC^{-1}u_{q,l}$ over the
same births. In particular
$$
 \begin{aligned}
 \sum_{\substack{1\le l\le\min(k,k')\\\mathrm{shared\ births}}}
                a3^{l-1}&=a(\min(h,h')-1)/2,\\
 Z_{\rm c}&=\exp(\xi^TM\eta+\eta^TN\eta/2).
 \end{aligned}                                                       \tag{1}
$$
The coisometry identity above proves the common
fine inner product in this formula on the new
spin line. Completing the square at positive
mass and passing by polynomial identity to zero
proves (1) as the indicated factor of the
undivided polynomial, on every rank.
No division by an unmarked coefficient at fixed
links is used.

The parent graph on endpoints in
[forest (1)–(3)](overlap_division_forest_dec25.md),
blob **9417225582a158e7f1eb2ebd5f8e1df18fb2499b**,
still has one outgoing edge per nonroot.
At rotations off the retained roots use Haar
elimination from the leaves inward. A fixed
sign stays on every occurrence of its edge,
including on its transpose. A signed adjoint
of negative determinant is **not** replaced
by an unsigned adjoint Haar variable. The Haar
draw is on the underlying adjoint and the
fixed sign multiplies it. Internal reversals
in the tree contact cancel the two signs.
The bounds of joint (4)–(6) are unchanged
since site rotation moments, the square
sum of birth columns and the skew Gram
bound are unchanged. Thus for each fixed
total radius $R$ per elementary kind, at
any fixed links, the orbit average of the
absolute coefficient sum for the tree part
is bounded by
$$
    A_R=1+\sum_{\substack{b\ge1\\\mathrm{elementary\ degrees}}}
                 \frac{(2R)^b}{b!}(C\sqrt{1+b})^b<\infty.          \tag{2}
$$
This uses the factor $1/b!$ from the distinct
labels, with no bound on the number of widths.
The joint images and $H_k$ of forest (3)
therefore use their actual new signs at
every $k$. For extra measured paths keep the
full products before averaging.

## 2. Transfer of the retained estimates

We list the points in the proof where the
choice of spin line could affect an inequality.
Take $y=x_N$, $t$ as in radius §1, $d\rho_t$
the output vector measure of [Fourier (1)–(3)](overlap_division_fourier_dec25.md),
blob **09baae0e88e4283b77593fab9511b444aa374ec3**,
and $\varepsilon=10^{-9}$.

1. The complete-line test of [square §§2–3](overlap_division_square_dec24.md),
   blob **d9abbdc1ba3f43b8fa719d4d302433128f12b480**,
   is invariant under a real seam sign on both
   members of a line. The adjoint, spin pairing,
   chiral charge modulo four, and occupied rank
   parity are those of hierarchy §3. The projection
   and its transported columns use the same signs
   on both sides. The substitution is real and
   spin blind. Hence the line identities, the
   positive variation reading and [retained (2)–(5)](overlap_division_retained_dec24.md),
   blob **59e21bc5fe4d4585840a014a9160bcfbcc16b8d2**,
   use the new physical $\mathcal Z$ with the
   estimate (2) of radius. In particular
   $|\rho_t|(1)\le K_t'=\exp(C(1+x_t+w_0)V_t)$.
2. The assigned supports, held complements,
   chart derivatives and Borel multipliers of
   [sites §§2–4](overlap_division_sites_dec24.md),
   blob **7f037e7b00c8360ffa27dfb527c7d95d375278cd**,
   and [conditional §§1–3](overlap_division_conditional_dec25.md),
   blob **4d84092270ce5f5e2ca81398c493a138155552e5**,
   use the lifted column bounds and the local
   occupied step of hierarchy §§2–3. A link
   derivative multiplies the same sign as the
   undifferentiated hop. Path products in a
   common box cancel internal signs. For longer
   products the scalar signs commute with the
   matrices in every ordered contraction. The support used in the single-use condition
   and the defining inequalities of each gauge
   test are unchanged. All probability estimates
   use the actual fitted couplings.
   In Fourier §§2–4 the first gauge kernel and
   the representation contraction are on
   fundamental products. Unit spin factors on
   the adjoint arguments outside the selected
   bonds do not enter the Haar calculation.
   The exposed long-interval comparison in
   Fourier (3),(6), including the full ket
   and conditioned data, follows unchanged.
3. For the tree and mixed-path factors,
   [passage §3](overlap_division_passage_dec24.md),
   blob **3bd287a89c41638c7a064e2696c8ba85c6715346**,
   and profiles §§2–4 count runs in a lift.
   Their endpoint incidences, free-root
   rotation cancellation and short-segment
   events are independent of the sign.
   A signed matrix has the same norm and
   the same zero rotation mean. For local
   columns [local (1)–(2)](overlap_spectrum_local_dec25.md),
   blob **af006d4f00404d74786b2e850dc0c08e95e4c1a1**,
   uses the same site argument on fixed
   gauge stencils with no spin transport
   inside the scalar gauge tests. For
   [hybrid (3)](overlap_spectrum_hybrid_dec25.md),
   blob **2d4ef2eb175175fe914cc68da798f009c1262496**,
   the extra incidences are between a local
   stencil and a path or a second stencil.
   Their counting and the unrestricted
   high-degree bound are thus unchanged.
   One obtains the same
   $[C a^\varepsilon(1+m)^{9/10}]^m$
   bound on the integrated norm of a nonempty
   centered list of $m$ ordinary columns.
4. In contacts §1 use exactly its discrete
   table for $\widehat M$ and (1) with that
   matrix for $\widehat Z$. In the two shared
   grid connectors retain the transport from
   the second frame to the first on the common
   lift, including the signs. At coincident
   ray anchors the two paths cancel. For
   unequal anchors and mixed entries all
   cancellations in contacts §§1–2 use the
   absence of an unmatched gauge rotation
   or the Haar comparison on a single long
   occurrence. A scalar sign has no effect
   on either test. The local joint numbers
   $G_{ij}$ are those of moments (2), including
   both types of frame and all six planes.
   The required massless density estimate on
   this mesh was proved in [transfer §2](overlap_ap_transfer_dec25.md).
   The variance with respect to $|\rho_t|$
   in [moments (1)](overlap_spectrum_moments_dec25.md)
   uses two scalar gauge stencils in the same
   occupied step and the complete-line reading
   of item 1. Consequently, with $d\gamma=d|\rho_t|/K_t'$,
   $\|M_{ij}-\widehat M_{ij}\|_{L^2(\gamma)}
   \le C y^{-1/60}$.

Write $\mathcal Y_t$ for the centered coefficient
polynomial with all output slots retained and
$T=\Phi(v_t^{\rm hist};\zeta)$ for the unmarked
output. For the norm $\|\cdot\|_r$ use the sum
with the elementary radii as in (2) and the
Hilbert norm in the output coefficients.
For any fixed $C'>0$ the preceding inputs
give, after delay,
$$
 \begin{aligned}
 \frac{e^{C' V_t}}{\mathcal Z}\int
        \|\mathcal Y_t-Z_{\rm c}T\|_r\,d\mu
       &\le C_R a^{\varepsilon/2},\\
 \frac{e^{C' V_t}}{\mathcal Z}\int
        \|\mathcal Y_t-\widehat Z T\|_r\,d\mu
       &\le C_R y^{-1/100}.                                        \tag{3}
 \end{aligned}
$$
Indeed for the first inequality use contacts
§3. The $L^2$ rotation cost of the contact
part of degree $b$ is
$[C(\sqrt y+\sqrt{1+b})]^b$, with an extra
$a$ for the difference of the ordinary fine
contact. After multiplication by $(2R)^b/b!$
the sum is bounded by $C_R e^{C_R\sqrt y}$.
The factor $a^\varepsilon$ from item 3 covers
this and the fixed volume factors with
$a^{\varepsilon/2}$ left. For the second
inequality the exceptional set of local
square sums has $|\rho_t|$ mass at most
$Ca^{5/2}$ by moments (1). On its complement
use the rotation $L^4$ bounds of contacts §3
on the common tree exponential and the
additional exponentials. The remaining
$L^2$ difference uses item 4. The integrated
cost is at most
$C_R e^{C' V_t}K_t' y^{-1/60}$ apart from
the exceptional and first-line costs.
Use Fourier (2) with the fixed product
$e^{C' V_t}K_t'\le y^{1/1000}$. This choice
is possible for each selected period with
no dependence on label count. The first
line of (3) will be needed **before**
paying the raw restoration cost.

Signed by OpenAI Codex GPT-6 /root under Li Botao,
25 December 2026 UTC.
