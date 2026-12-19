# Thermal contact estimates without any test on the tree paths

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **25a5c5338536ca36d70a1e318499826213f64ad5**.

Use [weighted words (1)–(5)](overlap_collective_words_dec19.md)
at **40ff49004786869a5071c29f8765cf6e4eabd328** for the original
thermal adjoint half overlap. Here $Q_b$ includes the full tree
transports at any fixed origin, $N=32b$, $b=3^j$, $V=N^4$,
$G=2N\,\mathrm{chir}\,D$, $J=(1+G^2)^{-1/2}$.
Use $\beta/\log N$ in a compact positive interval.
For each field let $I$ be any ordered coefficient with at most
$2l$ bounded terminal rows and a bounded gauge spectator, $l$
fixed. Let $I_{\rm contact}$ be the same coefficient with just
the noise contractions of covariance $-c_b C_{\rm terminal}^{-1}$,
$c_b=(1-b^{-1})/2$. Thus the spectator also occurs there.
The bounds hold under a supremum over unit rows and spectators
inside the integral.

## 1. Two path-independent results

First, on the neutral fixed-cluster event $\mathcal A$ of
weighted words §1, let $I_h$ have **all mean rows** in the
complement of $P$, with the original vacuum on $P$.
For any fixed $0<\gamma<1/9$,
$$
 \boxed{\displaystyle
    \frac1{Z_0}\int_{\mathcal A}
           |I_h-p_0 I_{\rm contact}|\,d\mu_\beta
                    \le C_{l,\gamma} N^{-\gamma} .}                  \tag{1}
$$
This applies at all low spacings, including zero. The term $I_h$
is zero there. No individual link, segment or collar test is
present in (1). The other mean rows in the full word still
require a low-mode estimate.

Second, on **all invertible fields** use just the two global
spectral inequalities
$$
          \operatorname{Tr}G^{-2}\le C_0 N^{2+\alpha},\qquad
          \|G^{-1}\|\le C_0 N^\kappa,\qquad
                         0\le\alpha<2/5,\quad\kappa\ge0 .            \tag{2}
$$
Denote their intersection by $\mathcal S$. There is no upper
bound on the number of modes in a physical interval and no
spatial, energy or path restriction. For $0<\epsilon<\theta<1$
we have the full-word estimate
$$
 \boxed{\displaystyle
    \frac1{Z_0}\int_{\mathcal S}|I-p_0 I_{\rm contact}|\,d\mu_\beta
      \le C_l\left[
        N^{-1+\alpha/2+2\theta}
        +N^{l\kappa}\big(N^{\alpha+\epsilon-\theta}
                             +N^{(\epsilon-\theta)/4}\big)
            \right]}                                                 \tag{3}
$$
when $2\theta<1-\alpha/2$. The constant also depends on the
fixed exponents, bounds and resolution. Thus for $\alpha=0$
one gets a strictly decreasing power whenever $l\kappa<1/8$,
by taking $4l\kappa+\epsilon<\theta<1/2$.
For $\kappa=0$ one can take any $\alpha<2/5$ by choosing
$\alpha+\epsilon<\theta<1/2-\alpha/4$. At $\alpha=\kappa=0$
one may take any rate in (1). This extends the earlier
fixed-height calculation to a shrinking lower spectral
threshold and growing low counts. It supplies no estimate
on the complement of (2) by itself. In particular the
vacuum-null sector is not dropped from the problem of
bounding the complete source.

## 2. Using the actual inverse in the metric

For (1) keep the metric and $T=J^2$ of weighted words.
For (3) one can dispense with the low rank and the separating
contour altogether. On the open invertible set put
$$
 T=G^{-2},\qquad
 D_e=1+N^2\|B_eG^{-1}\|_{\rm HS}^2,\qquad
 d_e=D_e+\beta+
           \sum_{\substack{f\ni e\\\mathrm{incident\ faces}}}s_f^{-4}
$$
using exactly the margins of [the metric proof (1)](overlap_collective_metric_dec19.md).
Set $d\lambda=p_0\,d\mu_\beta$, $B=B_0=1$, $H=Z_0$.
We verify the use of weighted words (5) with just a smooth
cutoff $\chi$ of $\operatorname{Tr}T/(C_0 N^{2+\alpha})$,
one up to one and zero above two. No differentiability of
the spectral norm in (2) is needed.

If $\|z\|_{d(U)}\le1$ in the metric proof, the last-stencil
estimate there gives $\|G^{(k)}G^{-1}\|_{\rm HS}\le C_k$
for each fixed $k\ge1$. Indeed the endpoint cost is now
$N\|B_eG^{-1}\|_{\rm HS}$ itself. Therefore
$$
   \|B_i(G^{-1})^{(k)}\|_{\rm HS}\le C_k\|B_i G^{-1}\|_{\rm HS}
$$
by the inverse formula, also for $B_i=1$. This gives all
the speed and trace-cutoff bounds there. The log density
uses $\log p_0=\tfrac12\log|\det G|-6V\log(2N)$.
The single-insertion proof in §2 there applies with this
$D_e$ and $G^{-1}$ itself on the last endpoint. The traces
with at least two insertions use the Hilbert–Schmidt bounds
above. Thus the bounds for all log derivatives of order at
least two are uniform even as the least singular value decreases.

The displacement estimate on the same product geodesic is
$$
             \|(G(t)-G(0))G(0)^{-1}\|\le C\|z\|_{d(U)}
                                      \qquad (0\le t\le1)
$$
for sufficiently small norm. This follows by the same
finite-difference Wilson identity as in metric §3 and bounded
incidence. Hence the image is invertible, with the trace
enlarged by at most a fixed factor, and the local inverse
bounds compare at both endpoints by Neumann inversion.
The gauge part of the proof stays unchanged. Use (4)–(9)
there with the trace cutoff inside successive relaxations.
Finally on its support $\|T^{(k)}\|\le C_k N^{2+\alpha}$
by the inverse calculation. In (3) of weighted words first
divide each such entry by $N^{2+\alpha}$ and restore the
fixed polynomial price by increasing the integration order.
The proof of (5) there now holds with this $T$ and any fixed
moment. Both versions use the original vacuum once.

## 3. An averaged collar estimate

Let $\Pr_0$ denote the probability with density
$p_0\,d\mu_\beta/Z_0$. For the $s_f$ of the metric proof,
$$
                      \sup_{N,f}\mathbb E_0[s_f^{-1}]<\infty         \tag{4}
$$
along the given coupling sequence. To see this, the
[convolution bound (1)](sewn_gauge_surface_probability.md)
and the simple zero of $s_f$ at the angular boundary give
$w(U_f)\le C\exp(-c/s_f)$, with $w$ here just the original
single-face convolution. Take $0<c'<c$.
The vacuum Pfaffian is at most one. In the numerator of
the exponential moment of $c'\sum_f s_f^{-1}$ bound the
modified convolution by $C$ per face, then integrate the
shifted Wilson weights of just the temporal faces except
the seam. By [the pressure calculation (1)](massless_vacuum_pressure.md)
this gives
$$
  \mathbb E_0\exp\left(c'\!
     \sum_{\substack{f\\\mathrm{faces}}}s_f^{-1}\right)
  \le \frac{e^{6\beta V} C^{6V}
                [12/(1+\beta)^{3/2}]^{3(V-N^3)}}{Z_0}
  \le e^{C' V}.
$$
For the second inequality use its lower bound with
$\rho=2^{-22}/\sqrt{1+\beta}$, so the uncancelled logarithmic
loss is at most $C(V+N^3\log(1+\beta))\le C' V$.
Jensen gives an expectation at most $CV$ for the sum.
All $V$ translates of any specified face have the same
expectation, proving (4). Translating the thermal seam is
implemented by the original site signs.

## 4. The last part of each transport

Let $R=N^\epsilon$, $L=\lceil N^\theta\rceil$.
For each marked site use the last $\min(L,\text{path length})$
links on its root path and their sum $\omega$ of $d_e^{-1}$.
Use a smooth mask $m_x$ between zero and one, zero below
$16lR$ and one above $32lR$ in this sum. If the path has
length less than $L$, instead put $m_x=1$. These choices are
allowed by weighted words §2. Write $M$ for the real diagonal
matrix of this mask on sites, constant on each spin-color
fiber, and put
$$
             F=\frac1V\sum_{\substack{x\\\mathrm{sites}}}(1-m_x)^2,
             \qquad X=\operatorname{Tr}(Q_b M T M Q_b^*).
$$
Any two sites of positive mask in the same tree at
$\omega(x,y)\le12l R$ have ordinary graph distance at most
$2L$. Indeed if a branch from the last common vertex to a
mark has length at least $L$, its final $L$ links alone have
weight at least $16l R$, a contradiction. For every integer
$1\le j\le l$, (5) of weighted words with the mask therefore
gives, on the appropriate original event $\mathcal E$,
$$
              \mathbb E_0[\mathbf1_{\mathcal E} X^j]
                   \le C_j(L^4 N^{-2+\alpha})^j .                   \tag{5}
$$
Use $\mathcal E=\mathcal A$, $\alpha=0$ for (1). Here choose
$B_0$ in the word estimate. Use just the trace inequality of
(2) for (3). In both cases each site has at most $C L^4$
partners and $2p_T(x)p_T(y)\le p_T(x)^2+p_T(y)^2$, with
site square sum $\operatorname{Tr}T\le C N^{2+\alpha}$
on the smooth support. This proves (5) after absorbing
any inverse-power error.

Every site where $m_x<1$ has at least $L/2$ links of
$d_e\ge L/(64lR)$ on its last $L$ steps. For any fixed link,
since $L/R$ grows by a power, at such a value of $d_e$
either $N^2\|B_e T^{1/2}\|_{\rm HS}^2\ge c L/R$ or one
incident $s_f^{-4}\ge c L/R$, for large $N$.
The first statistic summed over all positive links on
$\mathcal E$ is at most $C N^{4+\alpha}$ by exponential
summability. The event and statistics are invariant or
covariant under translations, including the thermal sign.
Thus its first moment on $\mathcal E$ for each link is at
most $C N^\alpha$. By Markov and (4),
$$
 \Pr_0\{\mathcal E,\ d_e\ge L/(64lR)\}
                          \le C (N^\alpha R/L+(R/L)^{1/4}) .
$$
Apply the count on the last $L$ steps of each fixed path
and sum over sites. No independence or union over all
paths is needed. This gives
$$
          \mathbb E_0[\mathbf1_{\mathcal E} F]
                     \le C_l (N^\alpha R/L+(R/L)^{1/4}).             \tag{6}
$$
The event used here has no tree restriction, a necessary
point for the translation argument.

## 5. Recovering the ordered coefficient

After factoring $p_0$ the complementary contraction in (1)
uses $b^{-1}D_h^{-1}$ and the full mean contraction in (3)
uses $b^{-1}D^{-1}$, with the original unitary charge matrix
and the two terminal transports. For (1),
$|D_h^{-1}|=|(D_h^{-1})^*|\le C N J$ by normality and
the complementary gap. For (3),
$|D^{-1}|=|(D^{-1})^*|=2N T^{1/2}$. The site mask commutes
with charge, and the transported adjoint matrices and thermal
signs are real. Thus any term with $M$ on at least one end
costs at most $C\sqrt X$ by the coisometry on the other end,
with $N/b=32$. A term with $1-M$ on both ends costs at most
$C N^\kappa F$ on the stated event, since
$$
       \|Q_b(1-M)\|^2\le b^{-4}
          \sum_{\substack{x\\\mathrm{sites}}}(1-m_x)^2=32^4 F .
$$
Use $\kappa=0$ for (1). In that case at an accidental zero
the mean-only hard reading still contains the full low
vacuum and is zero, so no division there is used.

After subtracting the noise word each remaining pairing
has $1\le j\le l$ mean contractions. Its modulus after
factoring the vacuum is at most
$C_l(X^{j/2}+N^{j\kappa}F^j)$, since the other contractions
are bounded. Apply Cauchy–Schwarz with (5) and $F^j\le F$
in (6). For $2\theta<1-\alpha/2$ the sum over $j$ costs
at most the right hand side of (3). This proves (3).
Taking $\theta=4/9$, $\alpha=\kappa=0$ and $\epsilon$
sufficiently small proves (1). Both estimates hold on
arbitrary measurable subsets by the absolute values.
The calculation concerns the original terminal mean and
noise, with no change of physical smearing.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
