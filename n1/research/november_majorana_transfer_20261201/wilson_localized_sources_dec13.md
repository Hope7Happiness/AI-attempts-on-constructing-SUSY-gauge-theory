# Localized sources in the signed Wilson exterior algebra

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**c040d31fd42843efd3d67bb01fd0ac1a5bdc8e87**.

We prove the [proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7680395734)
without its coordinate size restriction and allow
measurable rectangular substitutions under the same
deterministic bound.

## 1. The original law and the comparison

Use the [full remainder (1)–(2)](wilson_exterior_remainder_dec13.md)
**7da3123227c4ac05c641441b8b5232e962a77e7d**.
Thus $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a fixed
compact positive interval, periodic links and spatial spin,
antiperiodic time spin. Take $0<c<c'<\alpha_*=2G_0+4I_W$
fixed and $-cg^2<m\le1/2592$. For odd tags on the left use

$$
 Z(\eta;U)=\int\frac{d\lambda}{\operatorname{Pf}(C)}
      e^{-\lambda^T C D_W(m)\lambda/2+\eta^T\lambda},
 \quad P_m=Z(0;U),\quad Z_m=\int P_m\,d\mu_\beta,\quad
 d\mu_\beta=e^{-S_W/g^2}dU .
$$

Here $C$ in the integrand is the charge matrix and $dU$
is product Haar probability. Let $K$ be the full transported
thermal free kernel of [geometric transport §3](wilson_geometric_transport_dec13.md)
**fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497**, with the actual
spin seam. Use the coefficient norm of the full remainder
at squared radius $t$,

$$
 \|F\|_t^2=\sum_{I\ {\rm tag\ subsets}}t^{|I|}|F_I|^2 .
$$

For any real diagonal $W$ on the $12V$ original rows with
entries $w_i$, let $L=\sum_{i\ {\rm coordinates}}w_i^2$.
Define

$$
 {\cal F}_W=P_m\exp[-\eta^T W K\,\mathrm{chir}\,C^{-1} W\eta/2],
$$

where $\mathrm{chir}$ is spin chirality. The exterior
expression takes both orders even if the matrix before
antisymmetrization is not skew. For deterministic $W$,

$$
 \boxed{\begin{aligned}
 \frac1{Z_m}\int\|Z(W\eta;U)-{\cal F}_W\|_1\,d\mu_\beta
     &\le C e^{CL^2}\left(\frac{L}{\sqrt\beta}
                                      +Ve^{-\kappa/g^4}\right),\\
 \frac1{Z_m}\int\|Z(W\eta;U)\|_1\,d\mu_\beta
     &\le e^{CL^2}(1+Ve^{-\kappa/g^4}).
 \end{aligned}}                                                     \tag{1}
$$

Both bounds hold on replacing $W\eta$ in both arguments
by $T\eta$ with any finite number of tags, for measurable
complex $T$ satisfying $TT^\dagger\le W^2$ field by field.
The left factor in the quadratic form then uses $T^T$.
Indeed each zero row of $W$ has a zero row of $T$. Divide
the other rows by $w_i$ to get $T=WU'$ with $U'$ a contraction
by the assumed inequality. Its transpose is a contraction
and all its exterior powers are contractions by singular
value decomposition. This proves the extension from (1).

## 2. Two exterior inequalities

The coefficient of $FH$ on $I$ sums over $J\subseteq I$
with permutation signs. Cauchy–Schwarz on those choices
and enlargement from disjoint to arbitrary pairs give

$$
 \|FH\|_1^2\le
 \sum_{I\ {\rm tag\ subsets}}2^{|I|}
 \sum_{\substack{J\subseteq I\\{\rm subwords}}}
 |F_J|^2|H_{I\setminus J}|^2\le\|F\|_2^2\|H\|_2^2 .
$$

For a two-form $B$ with skew pair sizes $s_j$, unitary
skew congruence as in full remainder (2) gives

$$
 \|e^B\|_t^2=\prod_{j\ {\rm pairs}}(1+t^2 s_j^2)
 \le e^{t^2\|B\|_1^2},\qquad
 \|B\|_1^2=\sum_{j\ {\rm pairs}}s_j^2 .
$$

For $B=-\eta^T M\eta/2$ this last quantity is
$\|(M-M^T)/2\|_{\rm HS}^2/2$ with the Hilbert–Schmidt
matrix norm. Since two-forms commute, integration along
the segment from $B'$ to $B$ gives

$$
 \|e^B-e^{B'}\|_1\le 2\|B-B'\|_1
          e^{2\max(\|B\|_1^2,\|B'\|_1^2)}.                          \tag{2}
$$

For the exact multiplier $R_S$ of the full remainder on
the sector $\Omega_S$ of bad boxes $S$, use its fixed
squared radius $t_0>0$. Every tag occurs at most once.
Therefore, for arbitrary weights, even field dependent,

$$
 \|R_S(W\eta)\|_2\le\|R_S\|_{t_0}
       \prod_{\substack{i\ {\rm coordinates}\\2w_i^2>t_0}}
          \sqrt{2/t_0}|w_i|
 \le \|R_S\|_{t_0}\exp\left(C\sum_{i\ {\rm coordinates}}w_i^4\right).
                                                                    \tag{3}
$$

Indeed $\log x\le x^2$ on $x\ge1$, applied to $2w_i^2/t_0$.
The last sum is at most $L^2$.

## 3. Localizing the undivided error

Let $J_2$ be the undivided ordered pair matrix of
[inverse moments (2)](wilson_inverse_moments_dec13.md)
**fda4b2906c2c1e2b73718868e30acaf7fb063b7d**
and put $Y=(J_2 C\,\mathrm{chir}-P_m K)\mathrm{chir}\,C^{-1}$.
The last two factors are unitary. Use $|Y|=(Y^\dagger Y)^{1/2}$
and the trace norm $\|\cdot\|_{\rm tr}$. Polar factorization
of $Y$ between $|Y^\dagger|^{1/2}$ and $|Y|^{1/2}$ gives

$$
 \|WYW\|_{\rm tr}
 \le [\operatorname{Tr}(W^2|Y^\dagger|)
                      \operatorname{Tr}(W^2|Y|)]^{1/2}.
$$

Translate all links. Each spinor translation has the
antiperiodic sign on crossing time. The translated $J_2$
and $K$ are conjugated by the same real signed permutation,
by the ordered coordinate definition and the centered path
and cutoff prescription. The sign in $P_m$ is unchanged
since each site has twelve slots. Hence the integral of
each diagonal site trace of either absolute matrix is
$1/V$ times the integral of its trace. This step uses the
whole field space and no translation property of a box
tiling. Each weighted site trace is bounded by the largest
squared weight there times the site trace, by positivity.
The sum of those maxima is at most $L$. Cauchy–Schwarz in
the positive measure $d\mu_\beta/Z_m$ now gives

$$
 \frac1{Z_m}\int\|WYW\|_{\rm tr}d\mu_\beta
 \le\frac{L}{V Z_m}\int\|Y\|_{\rm tr}d\mu_\beta
 \le C L/\sqrt\beta .                                               \tag{4}
$$

The last step uses inverse moments (2) at $p=1$, since
$(\log\beta)^2/\beta\le C/\sqrt\beta$.

## 4. All sectors

By [residual inverse (1)–(2)](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**,
each shifted $G_S=(D_W(m)+c'g^2P_S)^{-1}C^{-1}$ on
$\Omega_S$ has bounded entries, with $P_S$ the covering
projection. Above the residual endpoint use accretivity
with $S=\varnothing$. The same entry bound holds for
$K\,\mathrm{chir}\,C^{-1}$ by geometric §3. Thus both
weighted two-forms have norm at most $CL$ by summing
$C w_i^2 w_j^2$ over both coordinates.

On $G=\Omega_\varnothing$ the original source is the
Gaussian with $G_\varnothing$ times $P_m>0$. The two-form
difference times $P_m$ has norm at most $\|WYW\|_{\rm tr}$
by §2. Apply (2) and (4). On every other sector the exact
identity with $p_S=\operatorname{Pf}(-C(D_W(m)+c'g^2P_S))/
\operatorname{Pf}(C)$ gives

$$
 Z(W\eta;U)=p_S R_S(W\eta)\exp[-\eta^T W G_S W\eta/2],
 \qquad |P_m|\le |p_S|\|R_S\|_{t_0}.
$$

The product bound and (3) majorize the norm of either
polynomial by $|p_S|\|R_S\|_{t_0} e^{C L^2}$. Integrate by
full remainder (1) on the nonempty sectors and on the
whole space, decreasing $\kappa$ to absorb constants.
This proves (1), including fields with singular $D_W(m)$.

A measurable dual coefficient test of norm at most one
costs nothing further by Cauchy–Schwarz. Bounded $L$
gives a vanishing comparison error at every degree together.
The mass band and this norm do not establish physical
critical tuning or continuum source normalization.

[Exact checks](check_wilson_localized_sources_dec13.py)
test exterior products, the radius change, singular
weights, a rectangular substitution and polar localization.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
