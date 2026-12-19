# Complete low minors and the one-quartet fourth trace

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **25a5c5338536ca36d70a1e318499826213f64ad5**.

Use the original thermal adjoint overlap with $V=N^4$,
$b=N/32=3^j$, the positive Majorana exponent and the whole
terminal source of [the contact calculation §1](overlap_collective_contact_dec19.md)
at **b960f11728c10922ed71f299c65adae9f3c64b62**.
Keep the fixed low ranks $q,q+h$, $2h$ forced complex zeros
and event $\mathcal A$ of [weighted words §1](overlap_collective_words_dec19.md).
Use [the averaged moment (1)–(3)](overlap_collective_origins_dec19.md)
at **d7b2f7a439c0b5e8f878b372aad7cb603b4e617b**.
The event $\mathcal A_{p,\eta}$ imposes that one global
moment of $d_e$ in addition to $\mathcal A$.

## 1. All assignments of the mean rows

For any fixed ordered word $I$ including contacts and bounded
spectator, let $I_l$ denote the sum of its terms with $2l$
mean rows in $P$ and the remaining mean rows in $1-P$.
Use $I_0$ for the hard reading, denoted $I_h$ in the contact
calculation. The allowed assignments satisfy $h\le l\le h+2q$.
With $\rho>0$ arbitrary, for $l\ge1$,
$$
 \boxed{\displaystyle
    \int_{\mathcal A_{p,\eta}} |I_l|\,d\mu_\beta
           \le C_\rho H N^{\,l-2h-\Gamma_l(p,\eta)+\rho}.}          \tag{1}
$$
Here $H=Z_0$ in the neutral sector. For $h=2k>0$ take
$H=N^{(10-\delta)k}Z_0$ with the two-plane test, coupling
and strict saving of [the charged comparison](overlap_charge_vacuum_dec19.md).
Alternatively take $H=Z_{\rm red}$ without those extra
hypotheses. The constants include the fixed row count,
ranks and margins. All estimates hold for arbitrary measurable
subsets since the absolute integration precedes restriction.

Indeed, split the original skew form at its reducing
orthogonal projection $P$, preserving its antiunitary pairs
and the original orientation, as in
[the cluster minor calculation §4](overlap_cluster_tree_dec19.md).
Each hard mean pair costs a constant using the physical gap
and $1/b$. Each low row costs at most $C\sqrt{X_P/b}$
with $X_P=\operatorname{Tr}(Q_b P Q_b^*)$. After extracting the
row Gram volume by Gram–Schmidt, the low complementary
Pfaffian on the unsaturated coordinates has modulus at most
the product of the $2q+h-l$ largest skew pair singular values.
This follows by squaring and using the exterior power norm.
If the rows are dependent the term vanishes. If $l<h$ at least
one forced zero remains. Otherwise delete the $h$ forced zero
pairs first. Increase each remaining paired value to
$(\sigma_j^2+V^{-1})^{1/2}$ twice per quartet. Deleting
$l-h$ further values now costs at most $V^{(l-h)/2}$
relative to the full increased product. Thus in the notation
of weighted words (1) we have the pointwise measure bound
$$
     |I_l|\,d\mu_\beta
        \le C (X_P/b)^l V^{(l-h)/2} B\,d\lambda
        = C\,32^l X_P^l N^{\,l-2h} B\,d\lambda .                    \tag{2}
$$
This includes a fully saturated kernel. At no stage is (2)
obtained by dividing by the original vacuum. Applying the
averaged moment proves (1). The power in (2) improves by
$2(l-h)$ relative to the $V^{l-h}$ price of the earlier
cluster calculation.

## 2. Neutral physical coefficients

For $h=0$ define
$$
                \gamma_*=\min\left\{\frac19,\
             \min_{\substack{1\le l\le 2q\\\mathrm{low\ pair\ counts}}}
                            [\Gamma_l(p,\eta)-l]\right\}
$$
with the empty minimum omitted. Whenever $\gamma_*>0$,
for every $0<\gamma<\gamma_*$,
$$
 \boxed{\displaystyle
    \frac1{Z_0}\int_{\mathcal A_{p,\eta}}
             |I-p_0 I_{\rm contact}|\,d\mu_\beta
                         \le C_\gamma N^{-\gamma}.}                  \tag{3}
$$
Use (1) and contact (1). This estimates every ordered coefficient,
including the entire terminal top, with no restriction on low
spacings, individual tree paths or the position of the exceptional
links.

For $q=1$, any $p>3/2$ admits $\eta>0$ sufficiently small.
Indeed for $3/2<p\le2$ at $\eta=0$,
$$
              \Gamma_1=\frac{4p}{p+4},\qquad
              \Gamma_2=\frac{4p}{3} .
$$
Both powers exceed the corresponding low pair counts.
For $p>2$ reduce the hypothesis to a smaller moment by
Hölder. In particular at $p=2$,
$$
            \Gamma_1=\frac{4-2\eta}{3},\qquad
            \Gamma_2=\frac{8-4\eta}{3} .
$$
A sufficient test **in place of** (1) of the origin calculation
for this case is
$$
       \operatorname{Tr}J^4\le C N^\eta,\qquad
       \frac1V\sum_{\substack{f\\\mathrm{faces}}}s_f^{-8}
                              \le C N^\eta,\qquad 0<\eta<1/2.        \tag{4}
$$
In fact $\|B_eJ\|_{\rm HS}^4=(\operatorname{Tr}B_e^2J^2)^2
\le\operatorname{Tr}(B_e^2)\operatorname{Tr}(B_e^2J^4)$
by Hilbert–Schmidt Cauchy–Schwarz. Sum using
$\sum_{e\ \mathrm{links}} B_e^2\le C1$, $N^4=V$ and
bounded face incidence. The remaining term $(1+\beta)^2$
is at most $C_\eta N^\eta$. This gives the required moment.
The original trace test $\operatorname{Tr}J^2\le C_0 N^2$
in $\mathcal A$ is retained. The first moment of $s_f^{-1}$
proved in the contact calculation alone does not imply (4).

For arbitrary fixed $q$, (3) holds whenever
$p+1>4(4+\eta)/3$, since
$\Gamma_l\ge4l(1-c)$ in origin (2). No power growing with
the neutral rank is required in that sufficient test.

## 3. Protected saturation

At $h=2k>0$ let $p+1>8(4+\eta)/\delta$ and
$0<\delta<6-3A_*/\pi^2$ as in the charged comparison,
decreasing $\delta$ below one if needed.
Then $c=(4+\eta)/(p+1)<\delta/8$. Equations (1)–(2) give
$$
 \boxed{\displaystyle
       \frac1{Z_0}\int_{\mathcal A_{p,\eta}}|I|\,d\mu_\beta
                \le C_\rho N^{-(\delta-8c)k+\rho}.}                 \tag{5}
$$
Indeed at $l=2k+j$ the exponent is at most
$$
        (10-\delta)k+l-4k-4l(1-c)
                 =-(\delta-8c)k-(3-4c)j .
$$
There is no term with no low rows. This is a sufficient
spatial moment, with original massless normalization on
a charged sector.

## 4. A bound without the extra spatial moment

On the same $\mathcal A$ alone the following integrated
projection estimates hold for all $\rho>0$:
$$
 \boxed{\displaystyle
   \int_{\mathcal A}X_P^l B\,d\lambda\le C_{l,\rho} H
    \begin{cases}
        N^{-4/17+\rho}& l=1,\\
        N^{-1/3+\rho}& l\ge2 .
    \end{cases}}                                                     \tag{6}
$$
Here use $H$ in original $Z_0$ units, including the charged
tests when $h>0$. To verify that no unproved collar moment
is used, take $p=1/4$, $\eta=0$. The trace condition controls
the fourth roots of the resolvent part of $d_e$ in spatial
mean by Jensen. The $\beta^{1/4}$ term requires a small
adjustment. Allow any fixed $\eta>0$ smaller than $1/4$,
then pass to the exponents at zero with a fixed part of
the slack $\rho$. For the collar part it suffices to assume
$\sum_{f\ \mathrm{faces}} s_f^{-1}\le C V$ and account for
the remaining fields in the integral. The exponential-moment
calculation of [contact §3](overlap_collective_contact_dec19.md)
bounds their contribution by $e^{-V}Z_0$ for sufficiently
large fixed $C$, even after replacing $p_0$ by any density
bounded by one. Indeed its numerator used only that upper
bound. On the window the lifted product
$B p_{\rm hard}/(2N)^{2q}$ is at most one eventually, and
$X_P\le4q+2h$. Thus the omitted integral is absorbed. In
origin (2), $p=1/4$ and $\eta=0$ give $a=16/17$, $c=1$,
yielding the two powers in (6).

The decay of (6) by itself need not cover the factor $N^{l-2h}$
in (2) or the charged comparison cost. Bounds (3) and (5)
still require their indicated link moments or another estimate
of the residual integral. Neither fixed-rank test exhausts
the physical gauge law.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
