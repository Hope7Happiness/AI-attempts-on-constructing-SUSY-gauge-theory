# Two specified sets of low marks in the physical overlap test

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **f073dbaf3f3caefe03f11efa0e5420c6e93fbf92**.

## 1. Conditional probability

Keep [conditional low marks §§1–4](overlap_conditional_low_marks_dec13.md)
**489b35a2e13f97e638ec64b01c4f20374acca464** and
[ordered pressure §§1–3](overlap_ordered_pressure_dec13.md)
**b30da85504cc1ef6536556dc39f2144760a0b0b0**.
Use the complete thermal adjoint half overlap $D$ with the
original positive exponent, smooth gauge collar $d\mu_\beta$,
auxiliary division, periodic gauge and spatial spin and
antiperiodic time. Take $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$
in a compact positive interval and $\eta=\beta^{-1/220}$.
Order the $3V$ quartet singular values $s_i=\sqrt{v_i}$
increasingly. Ties can be ordered arbitrarily since the
probabilities of their individual marks agree.

Let $m_0$ be the [calibrated sea mass (1)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**.
In the original probability with density $p_{m_0}/Z_{m_0}$
against $d\mu_\beta$, mark quartets independently conditional
on the links with probabilities
$m_0^2(1-v_i)/(v_i+m_0^2(1-v_i))$. The mean total count is
$1/2$, $V m_0^2\le C$ and $Z_{m_0}/Z_0\le2$.
Let $S$ be the set of marked labels at $s_i\le h$,
$C_0\sqrt{\log\beta/\beta}\le h\le h_0$ with the constants
of conditional low marks. Take either of these laws.

* Use this probability with no restriction on high marks.
* Require exactly $j$ marks in total, with $j$ specified below.
  This gives the coefficient law $\pi_j$ by expansion of the
  homogeneous mass polynomial.

For any ternary width $b\le N/32$ test $k$ deterministic
sites with rows $Q$ of rank $4l$, $l=3k$. Use $p_{2j,h}$ for
the undivided homogeneous mass coefficient marking $j$ low
quartets only. Keep the high vacuum product. Its compression
$p^Q_{2j,h}$ uses $mQ^TQ$ as in conditional low marks §3.
Let $Y_j=p^Q_{2j,h}/p_{2j,h}$, zero at a zero denominator.

Take fixed $0<\epsilon<4$ and integers
$1\le j\le l\le K\le N^{4-\epsilon}/4$. For either law define

$$
     a_{i,j}=\Pr(S=\{i,\ldots,i+j-1\}\mid |S|=j).
$$

No restriction on unobserved high marks is added to that law.
We have, uniformly for sufficiently large $N$,

$$
 \boxed{\begin{aligned}
 \mathbb E(Y_j\mid |S|=j)
    &\le\binom lj\left(C_\epsilon j\eta\,a_{1,j}+a_{K+1,j}\right),\\
 a_{K+1,j}&\le\min\left(a_{1,j},\binom{K+j}{j}^{-1}\right).
 \end{aligned}}                                                       \tag{1}
$$

The probability of the **single most likely ordered set** enters
the first term. No sum over all possible low selections appears.
At fixed $k,j$ the second term alone costs at most
$C_{k,j} N^{-(4-\epsilon)j}$ at the largest $K$.

## 2. Proof including zero modes and conditioning

For $R_{i,j}$ of ordered pressure put
$R_{i,j,h}=R_{i,j}\mathbf1_{\{s_{i+j-1}\le h\}}$.
Write $f=1$ for the coefficient law and otherwise

$$
        f=\prod_{\substack{i\ {\rm quartets}\\s_i>h}}
                   (1+m_0^2(v_i^{-1}-1))^{-1}.
$$

Then $1\le f^{-1}\le e^{C\beta}$ at every field.
Let $\int$ denote integration against $d\mu_\beta$.
Conditional on $|S|=j$, the link density is the
normalization of $f^{-1}p_{2j,h}$. In fact the
contribution from all high selections multiplies
the product of high $v_i$ by $f^{-1}$ in the first
law. In the second only the empty selection occurs.
The factor $m_0^{2j}$ is common. Thus

$$
 a_{i,j}=\frac{\int f^{-1}R_{i,j,h}}{\int f^{-1}p_{2j,h}},
 \qquad
 \mathbb E(Y_j\mid |S|=j)=
               \frac{\int f^{-1}p^Q_{2j,h}}{\int f^{-1}p_{2j,h}} .     \tag{2}
$$

All zeros are forced before these divisions. If $s_{K+j}\le h$,
every size-$j$ subset of the first $K+j$ contributes at
least $R_{K+1,j,h}$ by exchanging a larger marked position
with a smaller unmarked one. Otherwise $R_{K+1,j,h}=0$.
This proves the second line of (1).

Use $X_b=\operatorname{Tr}_{4K}\overline P_b/(12(N/b)^4)$ of
ordered pressure §2, the normalized leading trace of the
full grid projection averaged over origins. At each field

$$
 \left\langle p^Q_{2j,h}\right\rangle
 \le\binom lj\left(2j X_b R_{1,j,h}+R_{K+1,j,h}\right).              \tag{3}
$$

Here angle brackets average origins. For an invertible field
apply the pair-subset proof of ordered pressure (3) with
$w_i=(1-v_i)/v_i$ set to zero above $h$. This is the original
exact split with $D$ replaced by one on the high subspace
in the source quadratic and with all high vacuum factors
retained. Use the same fine pair basis even where the new
frequencies coincide. Products using one of the first $K$
labels cost at most $6k X_b\binom{l-1}{j-1}R_{1,j,h}$,
and $6k/l=2$. All other products cost at most the last
term in (3). For $z$ exact zero quartets, $1\le z\le j$,
the singular estimate there gives at most
$(3k/z)X_b\binom{l-z}{j-z}R_{1,j,h}$, within (3).
If $z>j$ both sides vanish. This argument includes a
rank-deficient kernel image and any chiral imbalance.

It remains to integrate $X_b$ under the **first specified
selection**. In the homogeneous coefficient law with
density $p_{2j}/P_{2j}$, $P_{2j}=\int p_{2j}$, ordered
pressure §3 gives
$\|X_b\|_{L^{r_b}}\le C_\epsilon\eta$ at
$r_b=\lceil V\eta/b\rceil$.
The [low-count lower bound (4)](overlap_conditional_low_marks_dec13.md)
gives
$\int p_{2j,h}\ge P_{2j}(c h^2)^j/2$ since
$j\le c_0 Vh^4$ eventually. Pointwise

$$
     R_{1,j,h}\le p_{2j,h}\le\binom{3V}j R_{1,j,h}.
$$

In particular the first selection and the conditioning
event have positive probabilities. The normalized density
of $f^{-1}R_{1,j,h}$ relative to $p_{2j}/P_{2j}$ is at most

$$
              2 e^{C\beta}\binom{3V}j(c h^2)^{-j}.
$$

The logarithm of this bound divided by $r_b$ tends to zero
uniformly, by $r_b\ge N^3\eta$ and
$j\log(3V)/r_b\le C(j/V)^{3/4}\log(3V)/\eta$.
Hölder as in ordered pressure §3 now gives

$$
                \int f^{-1}X_bR_{1,j,h}
                  \le C_\epsilon\eta\int f^{-1}R_{1,j,h}.
$$

The scalar $f$ is invariant under signed translations.
Consequently in (2) one may average the projected numerator
over the fine origins. Use (3) to conclude (1).

## 3. Physical strength at terminal period 32

Use the first law and a fixed sufficiently small $h>0$.
Take $b=N/32$ and all $k=32^4$ sites. Put
$x_b=2/(b+1)$, $u=m_0/x_b$ and $K=\lfloor N^{4-\epsilon}/4\rfloor$
with $0<\epsilon<2$. By [calibrated low counts (4)](overlap_calibrated_low_counts_dec13.md)
**8f56c0eebdf766bea37861d15dbafed382ff3941** and
its fixed-$h$ extension in conditional low marks §4,
a sufficient condition for uniform bounds on the
whole terminal algebra with bounded gauge spectators is

$$
 \boxed{\displaystyle
 \eta\Pr(S=\{1,\ldots,j\})+
        \Pr(S=\{K+1,\ldots,K+j\})\le C_j u^{2j}
        \qquad(1\le j\le 3\cdot32^4).}                              \tag{4}
$$

Indeed multiply (1) by $\Pr(|S|=j)$.
If every left side divided by $u^{2j}$ tends to zero,
the absolute contact error tends to zero.
In particular, if $K u^2\to\infty$ the second probability
already has this property, since
$\binom{K+j}j^{-1}\le j!/K^j$.
For example $m_0\ge c N^{-3+\delta}$ with fixed
$0<\delta\le1$ and $0<\epsilon<2\delta$ suffices for
this last step. No such lower bound is assumed in (1)–(4).

Conversely, if the original integrated excess over the
contact stays bounded below by a positive constant on a
subsequence, then along a further subsequence for at least
one fixed $j$ the left side of (4) divided by $u^{2j}$ stays
bounded below by a positive constant. Otherwise every
ratio tends to zero, which forces convergence to contact.
Under $Ku^2\to\infty$ this requires the first probability
alone to be at least $c_j u^{2j}\beta^{1/220}$ there.

The estimates do not give the actual probabilities in (4)
or prove convergence to an interacting hierarchy.
[Exact checks](check_overlap_two_ordered_events_dec13.py)
test both conditional laws, ordered sets, the hit
coefficient and the power range.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
