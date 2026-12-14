# Anisotropic weights and exact saturation of independent fine overlap tags

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and exact diagnostics. 14 December 2026, Los Angeles.
Input main **7a038c7d8093a3654e7c7b6b8106b8771df52725**.

## 1. The complete independent source

Li Botao and ChatGPT GPT-6.2 proposed
[site weights on the two independent lists](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7695098966).
We give the pair version in any deterministic real
orthogonal frame on site and adjoint color with spin
identity, and an exact extraction of all fully occupied
centered pairs with the other contacts retained.

Use the original thermal half overlap $D$ with charge $C$,
$N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a compact
positive interval, $N$ sufficiently large. Keep periodic
links and spatial spin, antiperiodic spin time and the
smooth collar $d\mu_\beta$. At physical mass zero use all
$24V$ independent left tags $\eta,\zeta$ of
[massless exterior §1](overlap_massless_exterior_dec13.md)
**7ea31675f758fb8adeeb19253ff631513f9a35c9**.
There are $6V$ charge pairs per list, each comprising
two spin coordinates of one chirality. For nonnegative
diagonal squared weights $S,H$ constant on each pair
write

$$
 \Phi(S,H)=\int\frac{d\lambda\,d\chi}{\operatorname{Pf}(-C)}
  \exp\left(\tfrac12\lambda^T CD\lambda-\tfrac12\chi^TC\chi+
       \eta^T S^{1/2}\lambda+\zeta^T H^{1/2}\chi\right).
$$

All operators and coordinates use that frame.
Use the Hilbert norm $\|F\|_1^2=\sum_{I\ {\rm increasing\ tag\ sets}}|F_I|^2$.
Write $p(M)$ for the untagged polynomial with mass insertion
$\tfrac12(\lambda+\chi)^TCM(\lambda+\chi)$ of
[complex profiles §1](overlap_complex_profiles_dec13.md)
**b8801bf3fe7797648958d08e70afbd4595ad6c47**,
$p_m=p(m1)$ and $Z_m=\int p_m\,d\mu_\beta$.
Use the unique $m_0$ of
[calibrated sea (1)–(3)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**.
Its mean total mass degree equals one, $Vm_0^2\le C$
and $1\le Z_{m_0}/Z_0\le2$.
Evenness here uses the untwisted [index law](nonabelian_center_index.md)
**2d17682fdcb527df320e3797973cdd1b4a13802c**.
Constants called $C$ in estimates are distinct from
the charge matrix.

Put $s_0=m_0/\sqrt{1-m_0^2}$. For $w_i,v_i\ge1$ take
$S_i=s_0 w_i$, $H_i=s_0 v_i$, writing $\Phi_{w,v}$
for the resulting polynomial and $\Phi_1$ at all ones.
Products indexed by $i$ here run over all charge pairs
of a single list. Put

$$
 \begin{aligned}
 r_i&=\sqrt{\frac{1+s_0^2 w_i^2}{1+s_0^2}},\qquad
 R=\prod_i r_i\sqrt{\frac{1+s_0^2 v_i^2}{1+s_0^2}},
       \qquad B=\prod_i(w_i/r_i),\qquad L=\prod_i(w_i v_i),\\
 E&=R\left(1+\frac{B-1}{6V}\right)-1,\qquad
 K_0=(1+s_0^2)^{6V}Z_{m_0}/Z_0\le C .
 \end{aligned}
$$

For deterministic weights in a deterministic frame,

$$
 \boxed{\begin{aligned}
 0\le \frac1{Z_0}\int(\|\Phi_{w,v}\|_1-\|\Phi_1\|_1)\,d\mu_\beta
        &\le K_0 E ,\\
 \frac1{Z_0}\int\|\Phi_{w,v}-\Phi_1\|_1\,d\mu_\beta
        &\le K_0\sqrt{\frac{L-1}{L+1} E(2+E)} .
 \end{aligned}}                                                     \tag{1}
$$

In particular for equal boosts on all twelve pairs of
both lists together at each site $x$, write $w_x$ for
the common multiplier. For $0\le\rho\le1$,

$$
 \prod_{x\ {\rm sites}}w_x^6\le1+\rho V
 \quad\Longrightarrow\quad E\le C\rho .                              \tag{2}
$$

Indeed $B\le1+\rho V$ and

$$
 \log R\le6s_0^2\sum_{x\ {\rm sites}}(w_x^2-1)
 \le6s_0^2[(1+\rho V)^{1/3}-1]\le2s_0^2\rho V .
$$

This proves the proposed norm and absolute increment
bounds. In particular one site admits $(1+\rho V)^{1/6}$.
If just one physical pair is boosted, it admits
$w_i=\sqrt{1+\rho V}$ with $E\le C\rho$ since
$r_i^2-1=m_0^2\rho V$ and $w_i-1\le\rho V/2$.
This last conclusion allows a delocalized deterministic row.

## 2. An independent variable for the contact

At each field and for any such real frame, including
a measurable frame depending on the field, introduce
a diagonal nonnegative contact $U$ on the physical list.
Its entries are constant per pair. Use the invertible
source multiplication

$$
 F(U,S,H)=\exp\!\left(\tfrac12\eta^T(U-S)C^{-1}\eta\right)\Phi(S,H).
$$

The original case is $U=S$. Put $M_i=S_i/(1+iU_i)$
on positive chirality pairs and its complex conjugate
on negative chirality pairs, with $i$ in the denominator
denoting the imaginary unit. Then

$$
 \boxed{\displaystyle
 \|F(U,S,H)\|_1=
       \prod_i\sqrt{(1+U_i^2)(1+H_i^2)}\,|p(M)| .}                  \tag{3}
$$

For invertible $D$, $D^{-1}-1$ is anti-Hermitian by the
[November polarity identities, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86**,
since $2D-1$ is unitary. In the physical Gaussian
the matrix before $C^{-1}$ is

$$
       U+S^{1/2}(D^{-1}-1)S^{1/2}.
$$

The independent auxiliary Gaussian has matrix $-HC^{-1}$.
Its norm contributes exactly $\prod_i\sqrt{1+H_i^2}$.
In [complex contact (1),(2)](overlap_joint_complex_contact_dec14.md)
**3747304b6640e4e8f13cf361193d6b7e5b6367ec**
take $A=S^{1/2}$ and the displayed $U$. The two-copy
rotation and rectangular determinant interchange there
use only that $U$ is Hermitian and the second summand
anti-Hermitian. They give $L_\pm=S(1\pm iU)^{-1}$.
Multiplying both block columns by $D$ gives, after
dividing out the contact norms, the fourth power

$$
       \left|\det\begin{pmatrix}
         D&L_+(1-D)\\ L_-(1-D)&D
       \end{pmatrix}\right| .
$$

This holds through zeros by the invertible angles
$(1+e^{i\theta}(2D-1))/2$ there. The source multiplier
is independent of the angle, all coefficients undivided.
At the original $D$ both $L_\pm$ commute with chirality,
so the unitary copy exchanges of that proof give blocks
$D+M(1-D)$ and $D+\overline M(1-D)$.
Their determinants are $p(M)^2$ and its conjugate.
This proves (3) with the original orientation and
independent auxiliary divisor.

Use [occupation (1)](chiral_occupation_source_integral.md)
**dee919763e5ed617ab148b797c2ae71b0ec7711c**.
All coefficients of $p$ are nonnegative. A mass monomial
marks precisely empty positive and occupied negative
lines of the positive Wilson projection measurement.
The difference of its positive and negative mark counts
is fixed at each field, the number of positive chirality
lines minus the rank in quaternionic lines. Hence a common
phase and its conjugate on opposite chiralities preserve
the modulus. In particular

$$
 \|\Phi_1\|_1=(1+s_0^2)^{6V}p_{m_0},\qquad
 \|\Phi_{w,v}\|_1\le(1+s_0^2)^{6V} R\,p((m_0 w_i/r_i)_i).
                                                                         \tag{4}
$$

## 3. A deterministic direction costs one mean pair share

Give the gauge field and marked set probability equal
to the corresponding term in $p_{m_0}d\mu_\beta/Z_{m_0}$.
For a specified pair $i$ let $a_i$ be its conditional
mark probability given the field. In a deterministic
frame,

$$
                          \mathbb E a_i=1/(6V).                      \tag{5}
$$

Indeed the first variation at $m_0$ along a pair projection
$P_i$ is linear in that projection. Explicitly,

$$
 a_i=\frac{m_0}{2}\operatorname{Tr}\big[
      P_i(1-D)(D+m_0(1-D))^{-1}\big]
$$

by differentiating the determinant in §2. The inverse
exists at $m_0>0$ including at massless zeros. The
matrix following $P_i$ is gauge covariant. Its mean
in the homogeneous law vanishes between distinct sites
by independent site rotations in the adjoint, and is
scalar on color at a common site by irreducibility.
Signed translations give identical diagonal blocks.
Thus every real unit site and color vector gives the
same answer within one chirality. The
[axis reflection and spin lift](e01_symmetry_audit.md)
**a0ca962a332b4d341d1352ea2f06fbb30d8a1c9a**
exchange chiralities while preserving the thermal
law. In fact a spatial reflection reverses the
Hermitian kernel and chirality under conjugation,
so $D$ transforms by conjugation and the homogeneous
positive Pfaffian is invariant. This gives equality
over both chiralities. The sum of expectations is one.

Each $w_i/r_i\ge1$. Expand the product over marked
pairs of $1+(w_i/r_i-1)$. Every nonempty subset has
joint mark probability at most $1/(6V)$ by (5).
Thus the integrated scalar ratio in (4) to the
homogeneous mass integral is at most $1+(B-1)/(6V)$.
This is the pair form of the convexity argument in
complex profiles (6). It proves the upper norm bound
of (1). The lower bound follows from the nondecreasing
moduli of all original coefficients. Their individual
factors $c_I$ lie in $[1,L]$. Consequently

$$
 \|\Phi_{w,v}-\Phi_1\|_1^2
 \le\frac{L-1}{L+1}
             (\|\Phi_{w,v}\|_1^2-\|\Phi_1\|_1^2)
$$

by $(c_I-1)/(c_I+1)\le(L-1)/(L+1)$.
Factor the last difference and apply integral
Cauchy–Schwarz to obtain the second line of (1).

## 4. Exact extraction on any set of pairs

At a fixed field let $A$ be any set of physical pairs.
In $\Phi_1$ remove precisely their physical contacts
by multiplying by $\exp(-s_0\eta^T P_A C^{-1}\eta/2)$,
where $P_A$ is their projection. Take the coefficient
containing **both** tags of each pair in $A$, as a
polynomial in all remaining tags. Call this coefficient
$F_A$, with the same order throughout. Then exactly

$$
 \boxed{\displaystyle
        \|F_A\|_1=\|\Phi_1\|_1
             \Pr(A\ \text{all marked}\mid{\rm field}).}              \tag{6}
$$

Use (3) with $U=s_0(1-P_A)$, $H=s_0 1$ and $S=s_0$
off $A$, $S=s_0 t$ on $A$. The left side divided by
$t^{|A|}$ tends to $\|F_A\|_1$ as $t\to\infty$.
Indeed the removed-contact polynomial simply scales
each of those tags by $\sqrt t$. On the right only
monomials marking all of $A$ survive. Their remaining
phase is common since the marked chirality difference
on $A$ is fixed. Each forced mass contributes
$s_0/m_0=\sqrt{1+s_0^2}$ relative to its calibrated
value, exactly canceling its missing contact factor.
This proves (6) without dividing by the massless vacuum.

For nonempty deterministic $A$ in a deterministic
frame the normalized integral of (6) is at most
$K_0/(6V)$, with equality for one pair. For one
unsubtracted physical pair, the fractions of the
**squared** full norm at zero, one and two of its
tags are respectively

$$
 \frac{(1-a_i)^2}{1+s_0^2},\qquad
 \frac{2a_i(1-a_i)}{1+s_0^2},\qquad
 \frac{a_i^2+s_0^2}{1+s_0^2}.                                       \tag{7}
$$

To see this multiply just its squared weight by $t$.
By (3) and the common phase at $t=1$, the squared
norm ratio is $[(1-a_i+t a_i)^2+s_0^2t^2]/(1+s_0^2)$.
Its three coefficients give (7).

For transported terminal lines in a completed frame,
(6) and (7) still hold conditionally. For example, if
$A$ includes one such pair at width $b$ and $n=N/b$,
the normalized integral of (6) is bounded by
$C K_0\min(n^{-4},\beta^{-1/220}(\log\beta)^4)$
by complex profiles (1) for the containing site.
Here (5) cannot be applied to a field-dependent row.
No lower bound of polynomial order on $m_0$ or
uniform bound on the full physical terminal mass
integral follows. The original independent contacts
are all present in (1)–(4) at $U=S$ and in (7).

[Exact checks](check_overlap_anisotropic_contact_dec14.py)
include the full physical and auxiliary lists on
finite projections, singular sectors, pair extraction
and the increments.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
