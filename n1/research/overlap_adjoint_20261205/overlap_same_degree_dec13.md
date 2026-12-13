# Degree-preserving domination by physical massive words of the same width

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **9f54d94d48165dce1e401854e8ceed08beee650b**.

## 1. One basis for the whole massless source hierarchy

Take the [original simultaneous overlap words, §§1–2](overlap_all_width_pair_bounds_dec13.md)
**ed8b2fed9f908ecaa777d16fec991c3a02b2cdbd**.
Use $N=32b$, $b=3^j$, periodic links and space,
antiperiodic time spin, the original gauge collar
$d\mu_\beta$ and positive Majorana exponent. For the
thermal adjoint half overlap $D$ set $D_m=D+m(1-D)$,
$p_m=\operatorname{Pf}(CD_m)$, $Z_m=\int p_m\,d\mu_\beta$,
with $Z_0>0$. At one observed ternary width $d$ from
one to $b$ use the original transported coisometry
$Q_d$, $R=6(N/d)^4$, $s_d=(1+d^{-1})/2$ and $x_d=2/(d+1)$.
Let $F_m(U;E)$ be the undivided ordered word on the
rows of $E$ including its full blocking noise. Write

$$
     L_h(m;U)=\sup_{2h\ {\rm unit\ rows}\ E}|F_m(U;E)|,
      \qquad 0\le h\le R,\qquad L_0(m;U)=|p_m|.
$$

At every field $U$ there is **one ordered orthonormal
basis** of the width-$d$ row space with the following
properties. Let $E_h$ consist of its first $2h$ rows.
Simultaneously for all $h$ and all $0\le m\le m'\le1$,

$$
 \boxed{\displaystyle
 L_h(0;U)=|F_0(U;E_h)|\le |F_m(U;E_h)|
                   \le |F_{m'}(U;E_h)|\le L_h(m';U).}              \tag{1}
$$

The choice can depend on the links and is held fixed
in the mass. There is no degree or rank factor in
(1). No assertion about an arbitrary fixed list or
the monotonicity of $L_h$ between two positive masses
is required. The physical mass in (1) acts on every
fine coordinate, including the complement of all rows.

## 2. Monotonicity for charge-invariant row spaces

Keep the [original charge convention, §§1–2](measure_and_chiral.md)
**1fd51842e3580d4434ec28a75565c891257b1d13**.
In either space the antiunitary map
$v\mapsto C^{-1}\overline v$ squares to minus one.
Take any row isometry $E$ with $2h$ rows such that
the range of $E^\dagger$ is invariant under this
antiunitary on the output. Then $E C^{-1}E^T$ is
unitary and skew, since $C^{-1} E^T$ is another
orthonormal basis of the same range. In particular
$C^{-1} E^T=E^\dagger E C^{-1} E^T$.

For now assume $D$ invertible. Write
$K_0=D^{-1}-1$, $K_m=(1-D)D_m^{-1}$.
The [overlap circle and charge transpose (2)](overlap_zero_centered_disk_dec13.md)
**b46233a76f1928e085a4d9e824a73237405caea2**
give $K_0^\dagger=-K_0$ and $K_0^T C=C K_0$.
In particular $D_m=D(1+m K_0)$ is invertible
throughout the real interval. The ordered covariance
of [the exact blocking, §§2–3](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4** is

$$
             -s_d[1+(1-m)x_d Q_d K_m Q_d^T]C^{-1}.
$$

Put $P=Q_d^T E^\dagger E Q_d$, an orthogonal projection
on the fine space, and $Y_m=m1+(1-m)x_d P$. We have

$$
 \boxed{\begin{aligned}
 s_d^{-2h}|F_m(U;E)|^2
   &=|\det D_m|\,
      |\det[1+(1-m)x_d E Q_d K_m Q_d^T E^\dagger]|\\
   &=|\det[D+(1-D)Y_m]|\\
   &=|\det D|\,|\det[1+Y_m^{1/2}K_0Y_m^{1/2}]|.
 \end{aligned}}                                                       \tag{2}
$$

In fact squaring the ordered Pfaffian removes its
sign. Move the charge factor inside the row space
as above and remove its determinant of modulus one.
Exchange the rectangular products in the determinant
and multiply by $D_m$, using $D_m K_m=1-D$.
The last step factors $D$ and exchanges the square
root factors. This calculation allows complex $P$
with no requirement of commutation with chirality.
$Y_m$ is used only in this modulus identity.

Since $0<x_d\le1$, we have $0\le Y_m\le Y_{m'}\le1$.
For $m'>0$ the matrix $A=Y_m^{1/2}Y_{m'}^{-1/2}$ is
a contraction. Thus

$$
    Y_m^{1/2}K_0Y_m^{1/2}
             =A(Y_{m'}^{1/2}K_0Y_{m'}^{1/2})A^\dagger .
$$

Every singular value on the left is bounded by the
corresponding one inside the congruence by min–max.
For an anti-Hermitian matrix $B$ with singular values
$l_i$ including full multiplicities,

$$
            |\det(1+B)|=\prod_{i\ {\rm singular\ slots}}
                                        (1+l_i^2)^{1/2}.
$$

Apply this to the last line of (2). This proves the
middle comparison in (1) for **every** such row space.

## 3. Simultaneous attainment, including singular fields

At zero mass $B=Q_d K_0 Q_d^T$ is anti-Hermitian and
$B^T C=C B$. For an eigenvector $v$ with eigenvalue
$i\eta$, $\eta$ real,

$$
       B C^{-1}\overline v
        = C^{-1}\overline{B^\dagger v}
        = i\eta C^{-1}\overline v .
$$

Thus each eigenspace has an orthonormal basis of
antiunitary pairs. A unit vector and its image are
orthogonal by skewness, and their orthogonal complement
is invariant. List these pairs in decreasing order
of $|1+i x_d\eta|$ and take their adjoints as rows.
Every prefix of complete pairs has the property
in §2. For the eigenvalues $i\eta_i$ counted once
per pair, (2) at zero gives

$$
       |F_0(U;E_h)|=|p_0|\,s_d^h
                          \prod_{i=1}^h|1+i x_d\eta_i| .
$$

These are precisely the largest covariance singular
amplitudes once per pair, multiplied by $|p_0|$.
No other $2h$ unit rows can do better. Their Gram
determinant is at most one and the determinant on
orthonormal rows is at most the product of the first
$2h$ singular values. Squaring the Pfaffian gives
the claim. This completes (1) at invertible $D$.

For singular $D$ use [the phase limit in the exterior identity, §2](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**.
Take $D_\theta=[1+e^{i\theta}(2D-1)]/2$ along real
angles tending to zero with $D_\theta$ invertible.
Only finitely many phases are excluded. Unitarity
of $2D_\theta-1$ and the charge transpose persist.
The proof for invertible matrices used exactly these
relations and the modulus of the ordered coefficient.
The entire basis matrices have a convergent subsequence
by compactness. The limit preserves the charge-invariant
prefixes. All undivided words are jointly polynomial
in matrix entries, rows and mass, so convergence is
uniform on the compact lists and $[0,1]$, including
the maxima at zero. The same limit basis works for
the entire interval. This includes saturation where
$L_0(0;U)=0$.

To use a measurable basis, the graph of admissible
choices on the closed gauge support is closed. This
follows from continuity of the undivided words and
suprema, and intersection over $h,m,m'$ of closed
equalities and inequalities. Test intersection of
each fiber of this graph with any closed set of bases
by projecting the compact intersection onto the field
space. The test is measurable. Successively intersect
with the first closed ball meeting the preceding
intersection in finite covers of the unitary group
of radii $2^{-k}$, $k\ge1$. The resulting nested
compact sets have diameters tending to zero. The
selected centers converge measurably to a basis
as required.

## 4. Any simultaneous set of widths

Use $L_h$ now on the direct sum of any nonempty set
of observed widths in increasing order, including the
case $2h$ exceeds the dimension of the smallest-width
space. For all $0\le m\le1$,

$$
 \boxed{\displaystyle
     L_h(0;U)\le(2+\sqrt3)^{2h} L_h(m;U).}                           \tag{3}
$$

To prove this, subtract from each observed field after
the first the mean given the preceding observed field.
For successive observed widths $d_i<d_{i+1}$ this
mean map is $\sqrt{d_i/d_{i+1}}\, Q_{d_{i+1}}Q_{d_i}^T$
by the actual nested paths. Write $S=1-T$ for this
triangular change with $T$ the first block subdiagonal
of those maps. Then $\|T\|\le1/\sqrt3$,
$\|S\|\le1+1/\sqrt3$ and $\|S^{-1}\|\le(1-1/\sqrt3)^{-1}$.

The transformed ordered covariance is block diagonal
with the first observed covariance unchanged and each
later block $-(1-d_i/d_{i+1})C^{-1}/2$. Indeed the
later residuals use the independent normalized noise
kernels on disjoint intervals of blocking steps.
Their amplitudes are
$\sum_{\substack{1\le k\le l\\{\rm noise\ steps}}}3^{-k}
=(1-3^{-l})/2$ when $d_{i+1}/d_i=3^l$.
This subtraction accounts for every mixed contact
when transformed back.

At invertible $D$ the maximal word in the transformed
coordinates is $|p_m|$ times the product of the
largest $h$ skew pair amplitudes by the unitary skew
congruence of the exterior proof. It is the maximum
over all allocations of $h$ pairs of the first-block
maximum times the assigned noise amplitudes. The
first-block maximum already contains $|p_m|$,
including for an allocation of zero pairs to that
block. Consequently (1) gives domination with factor
one in these coordinates. The phase limit extends
this comparison to singular $D$. Each of $2h$ unit
rows costs at most $\|S^{-1}\|$ changing to these
coordinates at zero, and at most $\|S\|$ changing
back at mass $m$. Since their norm product is at
most $2+\sqrt3$, this proves (3).

## 5. A positive physical test without a rank loss

Let $M_h(m)=\int L_h(m;U)\,d\mu_\beta/Z_m$ for real
nonnegative masses. Use the [homogeneous calibration (1)–(3)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**
at mass $m_0$, giving $Z_{m_0}\le2Z_0$ and $m_0<1$
at large $N$ for $\beta/\log N$ in a compact positive
interval. Since the vacuum coefficients are nonnegative,
for every $0\le m\le m_0$ we obtain

$$
       M_h(0)\le
       \begin{cases}
           2 M_h(m) & \text{one width},\\
           2(2+\sqrt3)^{2h} M_h(m)&\text{any selected widths}.
       \end{cases}                                                   \tag{4}
$$

Both sides can be restricted to the same measurable
gauge event, with the same unrestricted denominators.
For one width the positive input can even be restricted
to the charge-invariant lists of §2. These comparisons
do not require a bound on the calibrated argument
$\sigma$ or a count-dependent mass reduction. A uniform
bound on the actual positive inputs at $m_0$ remains
a sufficient estimate to prove.

[Exact checks](check_overlap_same_degree_dec13.py)
test the projection determinant, charge pairs, singular
limits, rank-independent comparisons and nested noise.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
