# Weighted exterior coefficients with both original auxiliary readouts

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **4bad2d64ec7c281518b6a2f71ac36542a392dacb**.

This verifies [the weighted-source proposal](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7680405250)
of Li Botao and ChatGPT GPT-6.2 at the input above,
including the polar estimate from their [Wilson source argument](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7680395734).
We give a fourth-power weight bound in addition to their
sum of squared weights. Only the exterior algebra and
the matrix inequalities are shared between routes.

## 1. The complete mixed block

Use [the spurion formula (1)–(4)](local_mass_spurion_full_sources.md)
**f147a4b3a61fe622be2d04e432dcf75577bb3149** at scalar mass
$0<m\le1/2$ on the thermal adjoint half overlap $D$.
Keep $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a
fixed compact positive interval, smooth gauge collar,
periodic gauge and spatial spin, antiperiodic time.
Keep the positive Berezin exponent with the original
charge $C$, auxiliary division by $\operatorname{Pf}(-C)$
and the ordered fields $\lambda,\chi$ before completion.
Use independent odd source tags on the left of the
two fields. Write $D_m=m+(1-m)D$, $A=\mathrm{chir}\,D_m$.

The full quadratic matrix and its inverse are

$$
 \boxed{\begin{aligned}
 {\cal D}
  &=\begin{pmatrix} C(D+m)&mC\\mC&(m-1)C\end{pmatrix},\\
 {\cal D}^{-1}
  &=\begin{pmatrix}
 (1-m)D_m^{-1}C^{-1}&mD_m^{-1}C^{-1}\\
 mD_m^{-1}C^{-1}&(m^2D_m^{-1}-1)C^{-1}/(1-m)
       \end{pmatrix}.
 \end{aligned}}                                                       \tag{1}
$$

Indeed factor $\operatorname{diag}(C,C)$ on the left.
The remaining matrix has commuting polynomial blocks
in $D$ with block determinant $-D_m$, so multiplication
in both orders gives (1), with $\operatorname{diag}(C^{-1},C^{-1})$
on the right. Its inverse exists even at $D$ with zero
quartets since $|D_m|\ge m$. The scalar after integration
and division is $p_m=\operatorname{Pf}(CD_m)$ by spurion
(3). The Gaussian in the tags $\eta$ divided by this
scalar is $\exp(\eta^T{\cal D}^{-1}\eta/2)$ by completing
the two odd fields, with their full mixed blocks.

The sum of the four blocks of (1) is
$(D_m^{-1}-1)C^{-1}/(1-m)$ for $\psi=\lambda+\chi$.
The raw physical field in spurion (4) is the first
field before completion multiplied by $(1-m)^{-1/2}$,
giving $D_m^{-1}C^{-1}$ for its inverse block. The
second field retains $-C^{-1}/(1-m)$ as a contact.
Any joint readout by these fixed sitewise combinations
has bounded operator norm on the stated interval.

## 2. Localization by diagonal weights

Use any sea mass in $[0,1]$ or a coefficient probability
through $j_{\rm f}(1/2)$ of
[ordered inverse (1)](overlap_ordered_inverse_dec13.md)
**c13de080bd9a1a0f36ef8389fa83779c8ed72e21**. These
probabilities are invariant under link translations.
The probe $m$ gives the original integrated source law
when used with its own sea. In the other probabilities
the normalized polynomial is a test of that gauge law.

Let $K$ be the square comparison of ordered inverse,
from [geometric transport §3](../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md)
**fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497**, or any
translation-covariant comparison with uniformly bounded
entries, keeping the spin seam. Put

$$
 X=A^{-1}-K,\qquad e_p=
  \left(V^{-1}\mathbb E\|X\|_p^p\right)^{1/p},\qquad p\ge1,
$$

where the matrix norm is Schatten, summing the $p$th
powers of singular values. In (1) replace $D_m^{-1}$
by $K\,\mathrm{chir}$ and leave the contact unchanged.
Denote the difference of the two inverse matrices by $Y$.
Its nonzero part is the tensor product of
$(1-m,m)^T(1-m,m)/(1-m)$ on the two readouts with
$X\,\mathrm{chir}\,C^{-1}$ on the original space.
Thus $\|Y\|_p\le C\|X\|_p$ uniformly, also after
the bounded readouts above.

Take deterministic real diagonal weights $W$ with
entries $w_i$ on all the tags under test and put

$$
 L=\sum_{i\ {\rm tags}}w_i^2,\qquad
 L_4=\left(\sum_{i\ {\rm tags}} w_i^4\right)^{1/2}\le L.
$$

For every $p\ge2$ we have

$$
 \boxed{\displaystyle
 (\mathbb E\|W Y W\|_{\rm HS}^p)^{1/p}
       \le C L_4 e_p,\qquad
       \mathbb E\|W Y W\|_{\rm tr}\le C L e_1.}                      \tag{2}
$$

Here the trace norm is the sum of singular values.
For the first bound use $2w_i^2w_j^2\le w_i^4+w_j^4$
in the squared Hilbert–Schmidt sum, obtaining

$$
 \|W Y W\|_{\rm HS}^2
 \le\tfrac12\operatorname{Tr}W^4(YY^\dagger+Y^\dagger Y).
$$

For $L_4>0$, divide by $L_4^2$ and use convexity of
the power $p/2$ on the diagonal mixture and on each
diagonal spectral measure. This leaves the analogous
weighted mean of the diagonals of $|Y^\dagger|^p,|Y|^p$.
The expectation of each diagonal is bounded by the
expectation of the whole site trace, equal to
$\mathbb E\|Y\|_p^p/V$ by translation. The signed
translations are unitary and preserve site traces.
This proves the first claim. It also implies the
proposal with $L$, whose direct entrywise inequality
follows by polar Cauchy–Schwarz
$|Y^i{}_{j}|^2\le (|Y^\dagger|)^i{}_{i}(|Y|)^j{}_{j}$
for fixed matrix entries without summing.
For the second claim factor the polar decomposition
into half powers and use the Hilbert–Schmidt product:

$$
 \|W Y W\|_{\rm tr}\le
    \sqrt{\operatorname{Tr}W^2|Y^\dagger|}
    \sqrt{\operatorname{Tr}W^2|Y|}.
$$

Cauchy–Schwarz in the probability and the same site
trace argument give (2). At $L_4=0$ both bounds vanish.

## 3. Every fixed source degree

Use the [exterior coefficient norm](../stage35_20261124/sources/full_block_source_probe.md)
**ff60d94a8f9a5c9ef51224e83d31c4b307867a80**:
$\|F\|_t^2=\sum_{I\ {\rm increasing\ subsets}} t^{|I|}|F_I|^2$.
Let $B,B'$ be the actual and comparison two-forms,
respectively, on weighted tags $W\eta$, and denote
the degree $2k$ components of their exponentials by
$F_{2k},F^{\rm f}_{2k}$. The coefficients of a two-form
with matrix $M$ and prefactor $1/2$ are
$(M^i{}_{j}-M^j{}_{i})/2$ on $i<j$, so
$\|B-B'\|_1\le\|W Y W\|_{\rm HS}$. Both orderings
are used even when $K$ does not obey charge transpose.
The free $r^{-3}$ entry bound of ordered inverse §3,
$r=1+d(x,y)$, and contractive transports give
$\|B'\|_1\le C L$ on every field, including the contact.

For forms of degrees $d,e$ each coefficient of the
product sums at most $\binom{d+e}d$ disjoint splits,
with their Grassmann signs. Cauchy–Schwarz gives
$\|G H\|_1\le\binom{d+e}d^{1/2}\|G\|_1\|H\|_1$.
Use commutation of the even forms in

$$
 k!(F_{2k}-F^{\rm f}_{2k})
    =(B-B')\sum_{\substack{0\le a<k\\{\rm power\ splits}}}
                      B^a(B')^{k-1-a}.
$$

Putting $d_*= \|B-B'\|_1$ gives the pointwise bound
$C_k[(C L)^{k-1}d_*+d_*^k]$. Integrating and using
(2) yields

$$
 \boxed{\begin{aligned}
 \mathbb E\|F_2-F^{\rm f}_2\|_1 &\le C L e_1,\\
 \mathbb E\|F_{2k}-F^{\rm f}_{2k}\|_1
    &\le C_k[L^{k-1}L_4 e_k+ L_4^k e_k^k]\qquad(k\ge2).
 \end{aligned}}                                                      \tag{3}
$$

One may also use $C L_4 e_2$ in the first line.
In the equal sea the expectation integrates against
$p_m\,d\mu_\beta/Z_m$ with $Z_m=\int p_m\,d\mu_\beta$.
Thus (3) bounds the absolute error against every
possibly link-dependent unit dual exterior tensor,
with the complete original scalar retained on both
sides. No independence is asserted between any source
and the gauge field.

## 4. The proposed ranges

At $q=(\log\beta)/\sqrt\beta$, $u=\max(q,m)$,
ordered inverse (1) at the original square $K$ gives

$$
 \begin{aligned}
 e_1&\le C(\beta^{-1/2}+q^4/m),\\
 e_2^2&\le C(q^4/m^2+\beta^{-1}\log^3(2+1/u)),\\
 e_3^3&\le C(q^4/m^3+\beta^{-3/2} u^{-2}\log^3(2+1/u)).
 \end{aligned}
$$

These vanish at $m=q$: in the third bound each term
costs at most $C q$. For $k\ge4$ the same input gives
$e_k^k\le C_k(q^4/m^k)[1+\mathbf1_{k=4}\log(m/q)]$
when $m\ge q$. Thus for bounded $L$ the conclusion
of (3) vanishes at fixed $k\ge4$ when
$m/q^{4/k}\to\infty$ for $k>4$, and when $m/q\to\infty$ at
$k=4$. A mass decreasing more slowly than any fixed
positive power of $q$ works at every fixed degree.

These statements keep both doubled fields but do
not send the probe to zero at fixed cutoff. In particular
the normalized Gaussian at another mass does not give
the vacuum-null saturated coefficient of the massless
measure. No continuum source normalization is claimed.

[Exact checks](check_overlap_weighted_exterior_dec13.py)
test the full mixed contact, Grassmann signs, exterior
norm bounds and the weight inequality.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
