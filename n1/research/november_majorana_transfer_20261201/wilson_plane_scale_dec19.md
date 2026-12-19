# The Wilson product bound at logarithmic distance from the mass scale $1/\beta$

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**45e030aaf409e7a36fb2bfb38bf1d0644ed6ae8b**.
Use the five estimates through
**93c0958820949ac7401d76b8465c1a7f736cc54d** cited below.
Keep the same $N,\beta$, actions, twelve coordinates per site,
couplings and charge normalization. Put $\ell=1+\log\beta$.
For fixed data of [plane cuts §1](wilson_plane_cuts_dec19.md)
there exists a sufficiently large fixed $K$ such that its
original signed product bound (2) holds throughout
$$
              K\ell^6/\beta\le |m|=u\le1/\sqrt\beta .               \tag{1}
$$
The mesh parameters of that note stay unchanged. Its auxiliary
site polynomial is specified below. This extension requires two
changes to the estimates, one to the list of exceptional events
and one to the spectral count used for comparing the two masses.

## 1. The projected errors at a smaller rank threshold

For **both** pure actions, (1) and (2) of
[plane spectrum](wilson_plane_spectrum_dec19.md) hold with
$$
                    q=\ell^4/\sqrt\beta                            \tag{2}
$$
in place of $\ell^5/\sqrt\beta$ and $\ell^{16}/\beta^2$ in
place of $\ell^{20}/\beta^2$. The same substitution holds
for the full positive overlap law in §5 there.
Indeed retain the same dyadic construction, cutoff
$T=\sqrt\beta/\ell^4$, pure probability allowance $B Vq_0^2$
with $q_0=\ell^2/\sqrt\beta$ and estimates (3)–(4) there.
For every $q\le v\le4$ the residual estimate before (5) uses
$$
 \ell^3\ell(v+q_0)\le2\ell^4v,\qquad
 T^{-2}=\ell^8/\beta\le\ell^4v/\sqrt\beta .
$$
In detail the two bounds above sum the error terms on dyadic
shells and the cutoff commutator respectively. In the first
bound the cutoff for each shell with $vR<1$ can still be taken
as $h=1+C\log(1/(vR))$ since $q\ge q_0$ and the rectangle
event is simultaneous for every $h$. The entry sum for the
column $K_{\pm t}$ and the first trace
$\operatorname{Tr}\Gamma K_{-t}^*L_t$ do not involve $q$.
Thus for the projection $P$ through absolute spectral height
$t\ge0$ of $A=\mathrm{chir}\,D_m$ at rank $Vv^4$, if $v\ge q$,
$$
 \sqrt V v^2=\|P\|_{\rm HS}
  \le t\|P K_0\|_{\rm HS}+\|P L_0\|_{\rm HS}
  \le \sqrt V(Ctv+C_B qv).
$$
If $v<q$ the count is at most $Vq^4$. This proves the count at
all $t$, including zero. For the resolvent trace at $0<t\le1$
use $K_t-K_{-t}^*L_t+L_{-t}^*G_tL_t$. By the count just proved,
the band through $q$ has rank at most $C_B Vq^4$. Apply the
projected bound with parameter $C'_B q$ to both residuals.
For higher bands of lower edge $v\ge q$ use parameter $C'_B v$,
or the full space at parameter four when smaller. Hence
$$
 \frac1V|\operatorname{Tr}\Gamma L_{-t}^*G_tL_t|
 \le C_B\frac{\ell^8}{\beta}
      \left(\frac{q^2}{t}+
       \sum_{\substack{v=2^j q\le\|A\|,\ j\ge0\\\mathrm{bands}}}v
      \right)
 \le C'_B\left(\frac{\ell^{16}}{\beta^2 t}+\frac{\ell^8}{\beta}\right).
$$
The omitted first trace costs $C_B\ell^8/\beta$ per site.
At height zero on invertible matrices the identical argument
uses the actual lower gap in the first divisor.

For overlap the pure event at allowance $2B+2$ uses the **same**
$q_0^2=\ell^4/\beta$ even though the deterministic rank threshold
has decreased. For the complete normalized density $p$ at any
origin and strength in [thermal chart §1](../overlap_adjoint_20261205/overlap_thermal_chart_dec19.md),
the real-contour second moment gives
$$
 E_{\rm g}[p\,\mathbf1_{\mathcal A^c}]
 \le (E_{\rm g}p^2)^{1/2}\Pr_{\rm g}(\mathcal A^c)^{1/2}
 \le e^{C V\beta^{-53/50}-(B+1)V\ell^4/\beta}
 \le e^{-BVq_0^2}.
$$
There is no restriction on $q$ in this density calculation.
On $\mathcal A$ the new deterministic count holds simultaneously
for the original thermal operators and masses $0\le m\le1$.
Outside it $12V e^{-BVq_0^2}\le V\ell^{16}/\beta^2$ bounds
the contribution to its expectation. This proves the transfer
with the original kernels and every source origin retained.

## 2. Lower thresholds and the plane energy

Take a fixed $T_0\ge1$, chosen in §4 below, and $K_1$ fixed
sufficiently large for the error fraction $\sigma$ in plane cuts.
In [plane form](wilson_plane_form_dec19.md) take
$$
 r=\lceil u^{-1/2}\rceil,\qquad
 s=2^{\lceil\log_2(K_1\sqrt{T_0}\ell/(u\sqrt\beta))\rceil}.
$$
Substitute $2\sqrt{T_0}\ell/\sqrt\beta$ for the curvature
threshold of plane form throughout this section. For the scalar
filters in (5) there use
$$
 Q_{Y_I}(h)=\Pr\{\operatorname{Bin}(\lceil2\beta\rceil,Y_I/4)
                                   \ge3h T_0\ell^2/4\},
 \quad Y_I=|1-U_I|^2/a_I,\quad X_I=\beta Y_I ,
$$
with $a_I$ the face count. Use all the same trees and all the
same site lists. Thus at a site the scalar remains one minus
the product of $1-Q_{Y_I}(2)$ over its list. Use thresholds
$h T_0\ell^2$ and $2h T_0\ell^2$ in the two conclusions of
that (5). Its binomial error $e^{-h T_0\ell^2/100}$ beats
every fixed inverse power of $\beta$. A node now fails at
$X_I>4T_0\ell^2$.

With $L_a$ the least power of two at least $16r$,
$$
 \frac{s}{r}\le\frac{2K_1\sqrt{T_0}\ell}{\sqrt{\beta u}},
 \qquad \frac{2s\ell^4}{\sqrt\beta}
                \le\frac{4K_1\sqrt{T_0}\ell^5}{\beta u} .
$$
Both tend to zero, so $16s\mid L_a$ eventually and all loops
fit [the rectangle theorem §1](wilson_plane_rectangles_dec19.md).
For the stopping and merging in plane form §§1–2 check
$$
 \frac{2\sqrt{T_0}\ell}{s\sqrt\beta}\le\frac{2u}{K_1},\qquad
 \frac{2\sqrt{T_0}s\ell^4}{\sqrt\beta}
      \le\frac{4K_1 T_0\ell^5}{\beta u}\longrightarrow0,
 \qquad
 \frac{4T_0\ell^6}{\beta u}\le\frac{4T_0}{K}.                              \tag{3}
$$
In particular the accumulated energy errors
$C(2\sqrt{T_0}s\ell^4/\sqrt\beta+4T_0s^2\ell^8/\beta)$ tend to zero. After choosing the
Young inequality constants and $K_1$ for the prescribed form
fraction, take $K$ large enough to absorb the **bounded** last
term of (3) with its fixed constants. All terms of order $4T_0\ell^2/\beta$
also satisfy this bound. The cost $2C\sqrt{T_0}\ell d/\sqrt\beta$ at an anchor of a
failed descendant is still summable with the stated $C\ell$
overlap. This gives both versions of (6) there and its
regular-cell projection estimate (7) with
$$
 W(B)=\sum_{\substack{I:X_I>4T_0\ell^2\\
                    \mathrm{reflected\ cell\ trees}}}Y_I,\qquad
                      h_B=\lfloor C_1\ell^2 W(B)\rfloor .
$$
Indeed the squared weights of each charged passing child still
sum to at most $4C T_0\ell^2/\beta$ and the paying failed node
has $Y_I>4T_0\ell^2/\beta$.
The closed-cell inverse square bound uses only $L_a\ge16r$.
Fixed marking and reference-field constants are independent of $K$.

## 3. The rank exponent and opposite pressures

In plane form §4 there are at most $C\ell$ face-disjoint classes
by depth, orientation and reflection, including a fixed coloring
at grid walls. The subset expansion of rectangles (5) there
uses a cost $C e^{-c T_0\ell^2}$ per listed rectangle at the new
threshold. For $j$ cells, Hölder therefore gives
$$
 \log E\exp\left(\frac{c\beta}{\ell}
                   \sum_{B\ \mathrm{listed}} W(B)\right)
               \le C j L_a^4\ell e^{-c' T_0\ell^2}
$$
under either pure Wilson or positive four-antiperiodic mass law.
Requiring $h_B\ge j_B\ge1$ in all listed cells costs at most
$$
           \exp\left(-\frac{c''\beta}{\ell^3}
                         \sum_{B\ \mathrm{listed}}j_B\right).        \tag{4}
$$
This follows because $W(B)\ge j_B/(C_1\ell^2)$, retaining the
full power from the moment. The passage conclusions of (10)
there use just (7), marking and $b\ge u$, so remain valid.

In [plane phase §§2–6](wilson_plane_phase_dec19.md) replace
$\beta/\ell^6$ in the failure exponents by $\beta/\ell^3$.
Indeed
$$
 L_a^4\beta^{-221/220}\le C\beta^{219/220}
                     =o(\beta/\ell^3),\qquad
 \frac{\ell^3/u}{\beta/\ell^3}\le K^{-1}.                            \tag{5}
$$
The first absorbs the clipped second moment. For the second
choose $K$ large enough to leave at least half the negative
coefficient in (4) after Hölder and the phase expansion. All
path gap, rank, approximation and coefficient estimates there
use only $u\ge1/\beta$, $cu>1/\beta$ eventually, $L_a$ bounded
by a fixed power and (7) of plane form, now already verified.
In particular the absolute estimate (3) of plane phase holds
with the new failure exponent even at original singular fields.

### Direct calculation of the two Wilson pressures

Use $P_m^\eta,C_m^\eta(1/\beta),Z_i,f$ as in plane spectrum
§4, with $i=1,4$. For the two Wilson pressures take
$$
                  \rho=u\ell^8/\beta+\ell^{17}/\beta^2 .
$$
Apply §1 at $B=2$ on the pure event $\mathcal A$. Set
$F_m(t)=\tfrac14\operatorname{Tr}\log(H_m^2+t^2)$ on the
thermal seam, $H_m=\mathrm{chir}\,D_W(m)$.
Taking half the real trace against chirality and half the
imaginary trace against identity in §1 gives
$$
 V^{-1}|(\partial_m,\partial_t)(F_m(t)-F_{m,\mathrm f}(t))|
 \le C\left(\frac{\ell^8}{\beta}+\frac{\ell^{16}}{\beta^2 t}\right),
 \quad |m|\le u,\quad 1/\beta\le t\le u .
$$
All three segments of the mass comparison have height at most
one. On the horizontal one at $t=u$, the integrated cost per
volume is $2C(u\ell^8/\beta+\ell^{16}/\beta^2)$. On the two
vertical ones together it is at most
$2C(u\ell^8/\beta+\ell^{16}\log(\beta u)/\beta^2)$.
The free vertical continuations to zero cost $C/\beta^2$
by [thermal mass response §2](../joint65_20261211/thermal_mass_response_dec12.md).
Since $\log(\beta u)\le\ell$, this proves
$$
 V^{-1}|F_{-u}(1/\beta)-F_{+u}(1/\beta)-f(-u)+f(+u)|\le C\rho .
$$

A seam change affects at most $C N^3$ rows, giving the same
additive bound on every singular count by rank interlacing.
The regularized log changes by at most $C N^3\ell$, since its
summand is monotone with range $O(\ell)$.
On a seam with gap at least $u/2$, bands $v\le \sigma_j<2v$
starting at $v=2^i u/2$ therefore give
$$
 \begin{aligned}
 V^{-1}\sum_{\substack{j\\\mathrm{complex\ slots}}}\sigma_j^{-2}
 &\le C\sum_{\substack{v=2^i u/2\le9,\ i\ge0\\\mathrm{bands}}}
                  (v^4+q^4+N^{-1})/v^2\\
 &\le C'\left(1+\frac{\ell^{16}}{(\beta u)^2}+\frac1{N u^2}\right).
 \end{aligned}
$$
Here $u/2>1/\beta$ eventually, so the clipped product is the
absolute Pfaffian. The cost per volume of deleting the height
$1/\beta$ is bounded, by $\log(1+y)\le y$ at
$y=\beta^{-2}/\sigma_j^2$, by
$$
 \frac C{\beta^2}\left(1+\frac{\ell^{16}}{(\beta u)^2}
                       +\frac1{N u^2}\right)
        \le \frac{C'(1+\ell^4)}{\beta^2}\le C''\rho .
$$
At $+u$ the gap condition holds on every field.
For an arbitrary numerator the clipped log is bounded above
by the regularized log, even at zero. Thus for
$X=e^{f(+u)-f(m)} C_m^\eta(1/\beta)/P_{+u}^{(4)}$,
on $\mathcal A$ we have $\log X\le C V\rho$.
The converse $\log X\ge-C V\rho$ holds there when the numerator
has gap $u/2$ or greater.

For the pure expectation, [centered pressure §3](wilson_centered_pressure_dec15.md)
gives on every field the majorant
$$
 |\log C_m^\eta(1/\beta)-f(m)|
 \le C[(1+E)\ell^2+V\beta^{-4}+N^3\ell]
$$
with $E$ the total Wilson energy. Its exponential at any fixed
multiple has log moment at most $C_p V\ell^2/\beta$, since
$\log E_{\rm g}e^{\beta E/2}\le9V\log 2$ and the ratio
$C_p\ell^2/\beta$ tends to zero. The positive anchor divided by
$Z_{\rm g}e^{f(+u)}$ has the same two-sided log bound by using
the first and inverse moments. Writing $E_{+u}^{(4)}$ in pure
units uses powers $p,1-p$ of the two free-normalized products.
Cauchy–Schwarz against the exceptional event gives
$$
 E_{+u}^{(4)}[\mathbf1_{\mathcal A^c}X^p]
      \le e^{-Vq_0^2+C_p V\ell^2/\beta}\le e^{-Vq_0^2/2},
                    \qquad p\ge0\ \text{fixed}.
$$
Consequently $\log E_{+u}^{(4)}X^p\le C'_p V\rho$. For $p=1$
this bounds the partition from above using $P_m^\eta\le C_m^\eta$.

On the regular grid let $M=V/L_a^4$, $d=e^{-c\beta/\ell^3}$
and $G$ indicate zero cell budget. By (4)–(5) and the clipped
second moment applied to the repeated failures,
$\|1-G\|_{\square,\pm u}\le d$. Hence
$1-d\le\|G\|_{\square,\pm u}\le1+d$.
The positive mass probability of joint passage and $\mathcal A$
is at least $(1-d)^M-e^{-Vq_0^2/2}\ge(1-d)^M/2$.
Both orientations are positive on passage by §3. With $m=-u$
and $\eta=(4)$ integrate the lower estimate on $X$ on this
intersection, then use the upper bound on the entire passing
integral at $-u$. This gives
$$
 (1+d)^M Z_4(-u)\ge \tfrac12(1-d)^M
             Z_4(+u)e^{f(-u)-f(+u)-CV\rho}.
$$
Here $Md=o(V\rho)$. Comparing to $2L_a\lceil N/(2L_a)\rceil$
for arbitrary $N$ at the same bare parameters costs $C/N$
per site by [signed surface (1)](../joint65_20261211/signed_surface_dec12.md),
[signed pressure (1)](wilson_signed_pressure_dec12.md) and the
[free comparison §4](wilson_opposite_masses_dec13.md).
This includes $i=1,4$ and $1/N=o(\rho)$.
Thus for either mass and every real seam,
$$
 \left|\log\frac{Z_i(m)}{Z_4(+u)}-f(m)+f(+u)\right|\le CV\rho,
 \qquad
 \log E_{+u}^{(4)}
 \left(\frac{Z_4(+u) C_m^\eta(1/\beta)}
             {Z_i(m)P_{+u}^{(4)}}\right)^p\le C_p V\rho .
$$
The latter follows by inserting the partition estimate into the
moment of $X$. In particular $p=2$ is available. Direct substitution
of $s\le2K_1\sqrt{T_0}\ell/(u\sqrt\beta)$ now gives
$$
 (16s)^4\rho\le C_{T_0,K_1}\left(
         \frac{\ell^{12}}{(\beta u)^3}+\frac{\ell^{21}}{(\beta u)^4}
                        \right)\le C'(\ell^{-6}+\ell^{-3}).         \tag{6}
$$

## 4. The lists used by the products

For the extension we only require (2) of
[plane cells](wilson_plane_cells_dec19.md) for lists that split
into $C_2\ell$ face-disjoint classes. Arbitrary lists of face
multiplicity $C_0\ell$ there may require more classes. We
verify the stronger property for the products of plane cuts.

Write $b_1$ for the prescribed maximal number of selected
radius-$4R$ cubes containing a site and $b_2$ for the prescribed
maximal number of explicit potentials at a site. Both count
repetitions. Use the order of the factors of the original word.
A **list entry** before assignment is a node of a plane tree
at its lower corner, or a singleton face in the radius-five
list at a specified site. Give each entry the following label.

* For a node take its type, oriented coordinate plane and depth.
  At the same depth the face sets are disjoint within a tree,
  and tops tile each plane. Parallel planes at distinct transverse
  positions have no common face. This includes the last uneven tops.
* For a singleton take its other type, plane orientation and
  the displacement of its lower corner from the specified site.
  A face and such a label determine its site uniquely modulo $N$.
  Thus different sites with the same label have disjoint faces.

In each case append the ordinal of the assignment of **this
entry** in the word. To count assignments, take its attached
site. For a node included through a top meeting a radius-$3R$
cube the attached site is at most $3R+2s\le4R$ from the
selection center. For all other selected entries it is at most
$3R$ away. Each such selection includes the entry only once
even if it is found by both rules. Hence at most $b_1$ selections
use it. Only the $b_2$ explicit potentials at its attached site
can assign it again. Ordinary matrix factors, including all
internal appearances of $q$ in any polynomial stencil, contribute
**no** majorant slots. The ordinal is at most $b_1+b_2$.
Thus each class has disjoint faces and the total number of labels
is at most
$$
 C (b_1+b_2)(11^4+2+\lceil\log_2(2s)\rceil)\le C'\ell .
$$

The map on later occurrences is inductive.

1. Remove every full expansion at a hit, including its entire
   attached list. On a preliminary fold the surviving entries
   of the chosen half have supports strictly inside it. Use the
   same label on the retained and reflected copy. Within either
   half the map on faces is injective. Across halves no assigned
   face lies on a mirror, even when the second plane passes through
   sites. This proves preservation at **each** fold, so the
   number of preliminary folds does not enter the class count.
2. At the final cut remove hit lists, restrict to a given cell,
   and on alternating repetition append the four coordinates of
   the copy index modulo two. Two distinct copies with these
   four bits equal have disjoint closed supports in at least
   one coordinate since the number of repeats is even. This also
   holds across the periodic wall. In one copy apply the same
   invertible reflection to all faces.
3. Give every piece of a subdivided rectangle its parent's label.
   The faces of a rectangle are partitioned by the integer cuts,
   and a piece on a transverse wall is assigned to exactly one
   cell. Pieces can share links without sharing faces. Every
   subsequent restriction to a sublist preserves the property.
   At the intermediate and small repetition apply step 2 afresh.

The total multiplier on the number of classes is at most $16^3$.
This proves the required bound with $C_2$ independent of
$T_0,K_1,K$ once $s\le\sqrt\beta$ and $2s\le R$.

In (3) of plane cells use indicators of $X_J>T_0\ell^2/4$.
For $j'$ of these tests use the largest disjoint class,
of size $j''\ge j'/(C_2\ell)$. Under either pure Wilson or
positive mass, rectangles (1) gives the probability bound
$$
       e^{C j''-c T_0\ell^2 j''/4}\le e^{-c' T_0\ell j'/C_2}.
$$
For the signed small cells apply it to $j_0 M'$ occurrences
as in plane cells §3, with $M'=V/(16s)^4$. After the square
root, comparison and cell root the bound is
$$
                   \exp(C(16s)^4\rho-c'T_0\ell j_0/(2C_2)).
$$
Here the first exponent is obtained by applying the $p=2$
bound just proved to the **whole** repeated indicator product
against the positive mass law. There is one comparison per
occupied small cell after taking the $M'$th root, and none for
an empty cell. Use (6), $j_0\ge1$ and choose $T_0$ so that
$c'T_0/(2C_2)>D_1+1$. Multiplication over the small cells gives
$\beta^{-D_1 j'}$ for each sublist of $j'$ indicators.
This derives the smaller cell cost directly, without using
the earlier pressure error in plane cells §3.

In a repeated intermediate cell the majorant $U_{B'}$ of
plane cells §4 has at most $C L_a^4\ell$ slots per copy.
The signed triangle after subset expansion uses the preceding
bound for **each** sublist. The pure fourth moment instead uses
the pure probability estimate for each sublist and
$(1+\beta^a H)^4\le1+15\beta^{4a}H$ for an indicator $H$.
Thus the divided log costs in the two estimates are at most
$$
 C L_a^4\ell(\beta^{a-D_0}+\beta^{4a-D_1})\le\beta^{-D_2}.
$$
No opposite-mass pressure is used in the fourth moment.
On repeated nonzero budget the remaining exponent per cell
is bounded by $C L_a^4\beta^{-221/220}+\beta^{-D_2}/4-
c\beta/\ell^3$, strictly below $-c\beta/(2\ell^3)$ by (5).
The scalar triangle now gives
$\|G_{B'}U_{B'}\|_\square\le e^{2\beta^{-D_2}}$.
The rank sum in plane phase (3) with (4)–(5) costs at most
$3\beta^{-D_2}$ in log per intermediate cell. This proves (6)
of plane cells with the new thresholds. The repeated large-cell
root therefore costs at most $3(L/L_a)^4\beta^{-D_2}$ in log,
besides the same row factors. This gives (2) of plane cuts on
every integer period. In its selected tests replace $2\ell^6$ by $2T_0\ell^2$,
the chord bound by $C\sqrt{T_0}\ell/\sqrt\beta$, and use
$s/R\le C_{T_0,K_1}/\sqrt\beta$. The polynomial degrees and
supremum, the volume bound (3) there and the two folding costs
satisfy the same inequalities.

For clarity the constants can be fixed in the following order.
Fix the mesh, selection overlap, explicit multiplicity and word
classes. Take $D=100$, $D_2=200$ in plane cells, since
$L\le2\beta^{20}$ and $3(L/L_a)^4\beta^{-200}\le\beta^{-100}$
eventually. Choose $D_1,D_0>200+4a+10$ there with $a$ forty
times the inverse parameter $A$ of plane cuts. Choose $T_0$ for
the last two probability bounds. Fix the form constants and
$K_1$, then $K$ for (3) and (5), and finally the lower threshold
on $N$. No condition uses the total number of factors.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
