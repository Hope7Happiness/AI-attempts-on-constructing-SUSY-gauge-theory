# Transport of low derivative weights in the original thermal law

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at B08.5, D01 and D02.
Li Botao, operator. OpenAI Codex GPT-6 /root, 21 December 2026 UTC.
Input main **b8c532040053065ea2f7ac75730d706403520c14**.

## 1. Measured distances

Use $\mathcal W,G,J,P,q,h,B_0,H,d_e,d\lambda,Z_{\rm red}$ of
[low derivatives §1](overlap_low_derivatives_dec21.md) at
**be922047015c9b7e7fec8e3e7df603d1331f013a**. In particular
the rank $4q+2h$ is fixed. Work in one signed index sector
on the original open gauge support. Take $N=32b$, $b=3^i$,
$V=N^4$ and $\beta/\log N$ in a fixed compact positive interval.
For $0<\epsilon<1$ take $R=N^\epsilon$, $0<\eta<\epsilon/8$,
$A>0$ and $K\eta>A+2$. Put
$$
                 \mathcal E=\mathcal W\cap\{H\ge N^{-A}\}.
$$
Use the actual thermal tree and coisometry $Q_b$ at any fixed
origin. Give each tree link length $d_e^{-1}$ and write
$\omega(x,y)$ for the length of the unique path, infinite
between different trees. For $T=P$ or $J^2$ put
$$
 \begin{aligned}
 p_T(x)&=\|P_x T^{1/2}\|_{\rm HS},\qquad
 X_T=\operatorname{Tr}(Q_b T Q_b^*),\\
 Y_T(u)&=V^{-1}\!
      \sum_{\substack{x,y\ \mathrm{sites}\\\omega(x,y)\le u}}
                                        p_T(x)p_T(y)
 \end{aligned}
$$
with $P_x$ site evaluation. For each fixed integer $l\ge1$ and
any $B>0$,
$$
 \boxed{\displaystyle
     \int_{\mathcal E} X_T^l H\,d\lambda
        \le C_l\int_{\mathcal E'}Y_T(12lR)^l H\,d\lambda
                                     + C_{l,B}N^{-B} Z_{\rm red}.}    \tag{1}
$$
Here $\mathcal E'$ has relaxed fixed spectral constants and
$H\ge N^{-A}/2$. Its $H\,d\lambda$ mass is at most $C Z_{\rm red}$
by low derivatives (1) with $A$ increased slightly. Allow
any fixed-factor relaxation of the numerical threshold instead,
with $K\eta>A+2$ strict. A real diagonal site mask on both sides
of $T$ in $X_T$ multiplies $p_T$ on the right by its absolute
value. The allowed masks below have bounded fixed-order
derivatives in the link metric. We may add a restriction on the
left by a smooth cutoff equal to one there and supported on
its relaxation on the right, if it has such derivative bounds.

## 2. Proof of (1)

Use [real rotations (3)–(9)](overlap_collective_metric_dec19.md)
at **84e6309a52b9ce89bab7563304943c0e86a13125**, with
[cubic weights (3)](overlap_collar_rotations_dec20.md) at
**2e36d0760e17253db78b3e45d2556e96522a0d2a**. For any word of
distinct positive links write $\omega$ for their total length.
Use (5) of real rotations with *incoming* velocities
$d_e^{-1}/\sqrt{1+\omega}$ in the corresponding prefix axes.
Each product geodesic then has initial weighted speed at most
one. Use nested relaxations, the innermost containing the
support of a cutoff $\chi$ equal to one on $\mathcal E$.
Take the last relaxation within $\mathcal E'$, leaving fixed
slack between successive spectral tests and fixed ratios
between successive thresholds for $H$.

For $t_0=cN^{-2\eta}$ all displacements of initial norm at most
$C t_0$ from an inner set stay in the next one, for large $N$
and fixed $C$. Indeed real rotations §3 applies to the spectral
and metric tests. Integrate low derivatives (7) for $\log H$
up to first exit, at cost at most $C' N^\eta t_0$ by metric
comparison. This goes to zero. Real rotations §5 therefore
gives the same injectivity and coverage with these nested sets,
including the balls used to solve the inverse equation.
Use the spectral cutoff of
[weighted words §1](overlap_collective_words_dec19.md) at
**40ff49004786869a5071c29f8765cf6e4eabd328** and a smooth
function of $N^A H$ constant away from its transition.
All fixed derivatives of order $j$ of $\chi H$ on these
geodesics cost at most $C_j N^{j\eta}$ by low derivatives
(3),(7), absorbing the spectral logarithms into the same
bound on the spectral factor. There is no differentiation
of an individual low height.

Use the Jacobian and density ratio $R_t$ in real rotations §6.
The linear term of its logarithm can be unbounded. At the
shrinking time the precise substitute for (9) there is
$$
 |R_t^{(j)}|\le C_j t_0^{-j}(R_{t_0}+R_{-t_0}),
                         \qquad |t|\le t_0/2 .                       \tag{2}
$$
Indeed if $v$ is the linear term's coefficient,
$(1+|v|)^j e^{tv}\le C_j t_0^{-j}e^{t_0|v|}$ on this interval,
and the higher log derivatives have uniform bounds. Each
endpoint integral against $d\lambda$ on the incoming domain
is bounded by $\int_{\mathcal E'}d\lambda\le C N^A Z_{\rm red}$
by change of variables and the lower threshold on $H$.

Use (4) of weighted words with its centered polynomial of
the word product, the amplitude $\chi H$, fixed products of
entries of $P,J^2$, and smooth masks as in §1. In particular
smooth steps in any other word length divided by $R$ are
allowed, with both tails constant, since the derivatives of
each reciprocal weight are bounded by its constant multiples.
For an amplitude supported at $\omega\ge R$ the incoming
frequency has magnitude at least $c'\sqrt R$ when the
amplitude or its derivatives contribute. The angular phase
is linear in the same $t$ because all velocities are frozen.
Integrate against a smooth probability bump supported in
$(-t_0/2,t_0/2)$ obtained by rescaling a fixed bump. Using
(2), $j$ integrations by parts cost in total
$$
                     C_j N^{A+j(2\eta-\epsilon/2)}Z_{\rm red}.
$$
Here each derivative on the bump costs $t_0^{-1}$ in its
integrated norm, and the fixed-velocity derivatives of entries
use real rotations (2). Thus one can absorb any fixed power
of $N$ by choosing $j$ large, independently of $K$.
Low derivatives (7) allows $j>K$.

Apply the segment replacement and adjoint color average
of weighted words §3 to the expansion of the nonnegative
integrand with $\chi$. There are at most $6l$ segments per
list of $2l$ marked sites and at most $V^{2l}$ lists. Keep
a segment with a smooth weight vanishing above length $2R$,
one below $R$, and integrate its product against independent
Haar with the complementary weight. All scalar weights and
entries of $T$ stay on the original field. The just proved
centered bound controls the telescoping difference. A kept
component with one mark vanishes by adjoint invariance. For
a surviving group of $j\ge2$ marks, each pair has distance
at most $12lR$. Summing the cyclic pair constraints costs
at most $(VY_T(12lR))^{j/2}$ by the symmetric matrix
Hilbert–Schmidt bound there. This includes coincident marks.
The site weights give $b^{-4l}=32^{4l}V^{-l}$. These
calculations prove (1).

## 3. A suffix bound without a global trace test

Let $L=\lceil N^\theta\rceil$ with $\epsilon<\theta<1$.
Call a site bad if its last $L$ links from the root exist
and have total metric length below $32lR$. On the part
$\mathcal T$ of $\mathcal E$ satisfying
$$
                   \sum_{\substack{x\\\mathrm{bad\ sites}}}
                                      p_P(x)\le C L^2
$$
we have
$$
 \boxed{\displaystyle
       \int_{\mathcal T} X_P^l H\,d\lambda
                     \le C_l (L^4/V)^l Z_{\rm red}.}                 \tag{3}
$$
Use the diagonal mask $M_L$ of
[contact §4](overlap_collective_contact_dec19.md) at
**b960f11728c10922ed71f299c65adae9f3c64b62**, zero below
$16lR$ and one from $32lR$ on the last $L$ links, one on
shorter paths. In (1) two positive marks in a pair at
distance at most $12lR$ have ordinary graph distance at
most $2L$. Otherwise one of their descending branches
contains the entire final $L$ links and costs at least
$16lR$. Each mark thus has at most $CL^4$ partners. Use
$2p_P(x)p_P(y)\le p_P(x)^2+p_P(y)^2$ and the site square
sum $4q+2h$ on the right. On the left the omitted part of
$\sqrt{X_P}$ costs at most
$b^{-2}\sum_{x\ {\rm bad\ sites}}p_P(x)\le C b^{-2} L^2$
by the triangle inequality at the actual field on $\mathcal T$.
Apply low derivatives (1) once more. This proves (3) without
a derivative of the exceptional-site set. A fixed positive
fraction of regular links on a suffix as in
[opposite sources §1](overlap_opposite_sources_dec21.md)
at **37f352bac67bcaae89c34bc2a8f5293a2c230d32** gives length
at least $cL/(1+\beta)>32lR$ for large $N$.

## 4. Removing all individual path tests

Now take $h=0$. Restrict $\mathcal E$ just by
$\operatorname{Tr}J^2\le C_0 N^{2+\alpha}$, $0\le\alpha<1$,
and denote the result by $\mathcal S$. With $p=7/18$ put
$$
 \Gamma_1=4\min\left(\frac{1-\alpha}{5},\frac p{4+p}\right),
 \qquad
 \Gamma_l=\frac43\min(1-\alpha,p)\quad(l\ge2).
$$
Given any $\rho>0$, choose $\epsilon>0$ sufficiently small
and $0<\eta<\epsilon/8$ as above. Then
$$
 \boxed{\displaystyle
          \int_{\mathcal S} X_P^l H\,d\lambda
                    \le C_{l,\rho} N^{-\Gamma_l+\rho} Z_0.}          \tag{4}
$$
The same powers apply for all $0\le\alpha\le2/5$, namely
$28/79$ at $l=1$ and $14/27$ at $l\ge2$.

To prove this, use separately the two sums
$$
 \sum_{\substack{e\\\mathrm{positive\ links}}}
                 (1+N^2\|B_eJ\|_{\rm HS}^2+\beta)
           \le C V N^\alpha(1+\log N),
 \qquad
 \sum_{\substack{f\\\mathrm{faces}}}s_f^{-7/6}
           \le C V(1+\log N)^{10/3}.                                \tag{5}
$$
The first follows by exponential summability of the endpoint
weights. The second follows from
[unrestricted collar (7)](overlap_unrestricted_collar_dec20.md)
at **824a2a9b7b92c0524ac8191635166e04f9d9e1b3** with
$z=(1+\log N)^2$, $m=0$ and $4q$ deleted slots. Its exception
has integral against $p_{\rm hard}\,d\mu_\beta$ on this window
at most $e^{-z}Z_0$ because the deleted product equals
$p_{\rm hard}$ there. It contributes less than every inverse
power in (4) by $H\le C$ and $X_P\le4q$. Use smooth cutoffs
on both sums on the remaining set in (1), with transition
up to twice each bound. Their derivatives are bounded by
the relative derivatives of the summands in real rotations
§2 and cubic weights §2. For the second use
$|s_f^{(j)}|\le C_j s_f^{3j/2}$ at unit metric speed.
The first sum can also use the relative trace cutoff.
All sums and $H$ are translation invariant. Indeed moving
the spin seam conjugates by site signs. Rotation axes
translate with the links. Under fixed gauge changes the
three raw axes at a link rotate by a fixed orthogonal
matrix, so repeated ordered positions in $h_r$ also preserve
their squared sum.

For clarity, write the counting step with both different
powers. Average the left side before estimating, over all
translations of the root origin $s$ uniform on
$\{0,\ldots,b-1\}^4$. This leaves its integral unchanged.
For each direction $i$ take the maximum ternary length
$m_i(s)$ from [origins §2](overlap_collective_origins_dec19.md)
at **d7b2f7a439c0b5e8f878b372aad7cb603b4e617b**, using
radius $12lR$. A witness of length $r$ has at least $r/2$
links of $d_e\ge r/(24lR)$. Each such link has either first
summand of (5) at least $r/(48lR)$ or incident cubic margin
sum at least that value. The $p$-th powers of the latter
sum to at most a constant times the second sum in (5).
For different transverse residues modulo $r$ the chosen
strings are disjoint. Thus on the relaxed support, for
ternary $1<r\le b$,
$$
 \Pr_s\{m_i\ge r\}
 \le\min\left(1,C_l(1+\log N)^{10/3}
       \left[\frac{N^{4+\alpha}R}{r^5}
                 +\frac{N^4 R^p}{r^{4+p}}\right]\right).           \tag{6}
$$
Here one divides first by $r/2$, then by $r^3$ for the
residue triples. A longer witness contains such a string.

For a term with power $v$ and excess $u$ equal to
$(v,u)=(1,\alpha)$ or $(p,0)$, split the sum of
$r^{3l}\Pr_s(m_i\ge r)$ at $r=N^{(4+u+v\epsilon)/(4+v)}$.
Use $\min(1,x+y)\le\min(1,x)+\min(1,y)$.
For $l=1$ the lower endpoint of the upper geometric series
dominates, giving $N^{3(4+u+v\epsilon)/(4+v)}$ up to log
powers. For $l\ge2$ its upper endpoint dominates, giving
$N^{3l-v+u+v\epsilon}$ up to log powers. Use
$\epsilon<1-\alpha$ here. Every short ball has at most
$C\prod_{i\ {\rm axes}}m_i(s)$ sites by origins (4).
Consequently $Y_P(12lR)\le C V^{-1}\prod_{i\ {\rm axes}}m_i(s)$.
Each $m_i$ ignores its own origin coordinate, so the mean
of the $l$-th power of the product is at most the product
of the four $(\mathbb E_s m_i^{3l})^{1/3}$ by origins (7).
Apply (1), use the common relaxed mass bound, and absorb
the log powers and the small $\epsilon$ loss into $N^\rho$.
This proves (4).

[Exact checks](check_overlap_derivative_words_dec21.py) test
the shrinking-time derivative cost, transverse residues,
two separate weight tails, origin average, suffix masks
and the rational powers.

Signed by OpenAI Codex GPT-6 /root.
