# Averaging the signed curvature before counting near-zero fermion modes

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Input main **b9704aa5c4f0916506e6bb999584323ffc5ae4c4**.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026.
The [same-mass comparison](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/03f8830384eb6d0e47555ed9737eca7ab4a9c1fe)
is used only to restore each original denominator.

## 1. Simultaneous count in original vacuum units

Keep $N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a compact positive
interval and both thermal laws of [the pressure comparison §1](thermal_mass_response_dec12.md).
Write $\ell=\lfloor\beta^{1/12}\rfloor$ for the side parameter of
the [open charts](creutz_response_dec12.md), and
$\eta=(1+\log\beta)/\ell$. For a matrix $D$ let $K_t(D)$ count
singular values at most $t$, with all complex multiplicities and
including the kernel. The overlap matrix $D$ in the count is always
the massless [November operator](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64).
On Wilson the count uses the actual matrix $D_W(m)$.

For each $A>0$ there is a gauge event outside of which, simultaneously
for $t\ge0$,

$$
 \boxed{\begin{aligned}
 \frac{K_t(D_W(m))}{V}
 &\le C_{A,J}\left[(t^2-m^2)_+^2+N^{-4}+\frac\eta\beta\right]
               &&(m\in J\Subset(-1,\infty)),\\
 \frac{K_t(D)}{V}
 &\le C_A\left[t^4+N^{-4}+\frac\eta\beta\right]
               &&(\text{overlap}).
 \end{aligned}}                                                       \tag{1}
$$

Here $x_+=\max(x,0)$, and $J$ is a fixed compact interval.
For overlap restrict to the actual plaquette support. Write
$\mathcal B$ for the excluded event. For the [clipped product](retained_pressure_dec12.md)
$C(u')$ at the **actual** mass on each route,

$$
 \boxed{\frac1{Z_m}\int_{\mathcal B} C(u')\,d\mu_\beta
             \le e^{-AV\eta},\qquad 0<u'\le\eta^{1/4}.}               \tag{2}
$$

The event can be taken independent of mass and clipping height on
the indicated intervals, $0\le m\le1$ on overlap. It can also be
chosen for the entire [mixed source bound (1)](mixed_stop_exclusion_dec12.md)
with $\mathcal B$ here replacing the rectangle exception, at any
fixed polynomial weight exponent. Both conclusions allow exact
zeros and the latter includes every cross contact.

The term $\eta/\beta$ improves the $1/\beta$ remainder of the
[plaquette count (4)](../overlap_adjoint_20261205/plaquette_low_mode_count.md)
on the ordinary energy shell. In particular the four-dimensional
upper bound $C V t^4$ on overlap now reaches
$t=(\eta/\beta)^{1/4}$. The [determinant suppression at much smaller
thresholds](../overlap_adjoint_20261205/integrated_subsupport_rank.md)
is a different bound. Equation (1) estimates the operator, before
counting how many small singular factors a particular source removes.

## 2. The finite path remainder with its sign

Use the [November Wilson frame](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L37-L48)
in the Clifford representation of the chosen route. For a covariant
unit shift $T_i$ including the spin seam, use
$\mathrm{lap}_i=1-(T_i+T_i^*)/2$,
$\mathrm{diff}_i=(T_i-T_i^*)/2$ and
$\mathrm{inc}_i=\mathrm{lap}_i+\gamma_i\mathrm{diff}_i$.
The covariant Laplacian is $L=\sum_{i\ \mathrm{axes}}\mathrm{lap}_i$.
The Wilson formula uses $D_W(m)=m+\sum_{i\ \mathrm{axes}}\mathrm{inc}_i$.
Reversing every Clifford sign leaves the argument unchanged.

For $i<j$ put $S_i=1-T_i$. In the [pair expansion (2)](../overlap_adjoint_20261205/plaquette_low_mode_count.md)
keep the signed remainder
$$
 \begin{aligned}
 \mathcal K_{ij}
 &=\mathrm{inc}_i^*\mathrm{inc}_j+\mathrm{inc}_j^*\mathrm{inc}_i
                         -S_i^*\mathrm{lap}_j S_i\\
 &=\tfrac12 S_i^*[S_i,\mathrm{lap}_j]
    +\tfrac12[S_i,\mathrm{lap}_j]^* S_i
    +\gamma_j[\mathrm{lap}_i,\mathrm{diff}_j]
    +\gamma_i[\mathrm{lap}_j,\mathrm{diff}_i]
    -\gamma_i\gamma_j[\mathrm{diff}_i,\mathrm{diff}_j],
 \qquad
 \mathcal K=\sum_{\substack{i<j\\\mathrm{axis\ pairs}}}\mathcal K_{ij}.
 \end{aligned}                                                        \tag{3}
$$

Brackets here are commutators. Each term after distributing the
shifts is a constant spin matrix times the difference of two paths
interchanging a pair of steps, with at most one extra common step.
In particular each difference is bounded by the adjoint chord of
its intervening plaquette, even across the seam. Let $W(x)$ be
thirty times the largest such chord among all faces having a vertex
within graph distance four of $x$, as in the cited count. The total
absolute weight per pair is at most $2+1+1+1=5$. Bounding the product of the two
endpoint lengths by the mean of their squares, and separately
squaring each of the finitely many path terms, gives for any fine
spinor $\psi$

$$
 -W\le\mathcal K\le W,\qquad
 \|\mathcal K\psi\|^2\le C\sum_{x\ \mathrm{sites}}W(x)^2|\psi(x)|^2 .
                                                                        \tag{4}
$$

Here $W$ on the left denotes multiplication. The adjoint
chord squared is at most eight times the fundamental deficit. Each
face occurs in at most a fixed number of neighborhoods.

Since $\mathrm{inc}_i^*\mathrm{inc}_i=2\,\mathrm{lap}_i$ and
$S_i^*\mathrm{lap}_j S_i\ge0$,

$$
 D_W(m)^*D_W(m)\ge m^2+2(1+m)L+\mathcal K .                           \tag{5}
$$

On overlap take $H_0=-1+\sum_{i\ \mathrm{axes}}\mathrm{inc}_i$,
$S=(H_0^*H_0)^{1/2}$, $X=(H_0H_0^*)^{1/2}$. The same identity
at $m=-1$ gives $H_0^*H_0\ge1+\mathcal K$.
There $W\le1/2$ on the support. Operator monotonicity of the
square root and $\sqrt{1+s}\ge1+s/2-s^2$ for $|s|\le1/2$ yield

$$
 S\ge1+\mathcal K/2-\mathcal K^2,\qquad
 X=\mathrm{chir}\,S\,\mathrm{chir} .
$$

The [exact polar identity (3)](../overlap_adjoint_20261205/plaquette_low_mode_count.md)
$L=2DSD^*+1-(S+X)/2$ uses $2D=1+H_0 S^{-1}$.
Normality and $\|S\|\le7$ thus give

$$
 L\le14D^*D-\tfrac14(\mathcal K+\mathrm{chir}\,\mathcal K\,\mathrm{chir})
       +\tfrac12(\mathcal K^2+\mathrm{chir}\,\mathcal K^2\,\mathrm{chir}).
                                                                        \tag{6}
$$

Only the linear term of (6) needs cancellation.

## 3. The box statistics

Use product partitions with all interval lengths in $[\ell,2\ell]$
and their periodic translations. Write $Q$ for a box with $v$ sites
and $E_Q$ for the internal fundamental plaquette energy. A good box
obeys $\beta E_Q\le A_0 v$ with $A_0$ a large fixed number.
Keep in $\mathcal K_Q$ precisely the path differences of (3)
whose two paths lie entirely in $Q$, using the pair and its adjoint
together. A backtrack in the expanded word is kept as a path when
testing containment. This construction is Hermitian. Use the
increasing tree frame on the open box. Remove any seam signs inside
the box by site signs, possible since the restricted spin connection
is flat. Write $\overline{\mathcal K}_Q$ for the twelve-by-twelve
compression to constant spin-color vectors in this frame, with the
constant embedding divided by $\sqrt v$. Changes of the common root
frame act by conjugation. In (7) the norm on this compression can
be the Hilbert–Schmidt norm.

For any $B>0$, except at clipped cost at most $e^{-BV\eta}$ in
original vacuum units, all these translated partitions satisfy

$$
 \boxed{\beta\sum_{Q\ \mathrm{bad}} E_Q
       +\beta\sum_{Q\ \mathrm{good}} v\|\overline{\mathcal K}_Q\|_{\rm HS}^2
                 \le C_B V\eta,\qquad \beta E\le C_B V .}            \tag{7}
$$

Here $E$ is the full plaquette energy. To prove this, work first
with the pure law and one partition. Multiply the unnormalized
density by the exponential of a small positive constant times the
first left side in (7). On bad boxes use [the bad-box integral
(2)](creutz_response_dec12.md), retaining at least three quarters
of the internal action. The tilted integral there is bounded by
$G_Q e^{-c v}$, where $G_Q$ is the internal open Gaussian mass.

On good boxes write $X_e$ for the tree-gauge fundamental link
logarithms and $BX$ for their linear curl, with the normalization
of [the open chart (3)](creutz_response_dec12.md). Then

$$
 \max_e|X_e|\le d=C_{A_0}\ell^{5/2}/\sqrt\beta,\qquad
 \sqrt\beta\, d^2\le C_{A_0}/\ell .
$$

At first order in these logs the common step cancels in each
path difference. The remaining signed sum of the four edge
generators is exactly the adjoint Lie algebra image of the
linear curl on that face, up to orientation. Products of at most
three shifts have quadratic remainder bounded by $Cd^2$. Thus

$$
 \sqrt v\,\overline{\mathcal K}_Q
     = A_Q BX+\mathcal R_Q,\qquad
 \|A_Q\|\le C,\qquad \|\mathcal R_Q\|_{\rm HS}\le C\sqrt v\,d^2 .
                                                                        \tag{8}
$$

Indeed every internal face enters a bounded number of times with
coefficients at most $C/\sqrt v$, and the number of real output
entries is at most $288$. This gives the uniform Hilbert–Schmidt
bound on the real linear map $A_Q$.

By (3) of the open chart proof the Gaussian precision can be
decreased to $\beta(1-C/\ell)$ at log cost $Cv/\ell$. Under this
Gaussian the covariance of $\sqrt\beta BX$ is a scalar at most
two times a projection. Equations (8) and
$\beta v d^4\le C v/\ell^2$ bound the marked integral on the good
box by $G_Q\exp(Cv/\ell+C)$, since the exponential of a small
multiple of $\|\sqrt\beta A_Q BX\|_{\rm HS}^2$ has expectation
at most $2^{288/2}$ by diagonalizing its covariance. The constants
in the choice of the tilt are independent of the box and field.

Drop crossing weights after removing the common collar scalar,
multiply these bounds over boxes and divide by the lower
comparison [there, (4)](creutz_response_dec12.md). The pure
log moment costs at most $CV\eta$. On the shell $\beta E\le C_B V$,
[the same-mass bounds (1) and (5)](thermal_mass_response_dec12.md)
transfer this estimate to the clipped integral at cost $C V\eta$
in log, since $u'\le\eta^{1/4}$. Choose the shell constant first.
Outside it bound the unmarked clipped integrand by
$(9+|m|)^{6V}$ times the pure weight and use the arbitrarily strong
pure exponential tail. Inside apply the marked estimate and
exponential Markov with a sufficiently large threshold for the
first inequality. There are at most $V$ translations and
$\log V=o(V\eta)$. This proves (7), allowing different constants
on its two right sides.

By averaging over translations, on (7) choose one partition for
which the total energy of faces within distance twenty of a box
boundary is at most $C E/\ell$. Indeed each face belongs to such
a strip for at most the fraction $C/\ell$ of translations. The
chosen partition may depend on the field. No independence of
adjacent boxes in the interacting law has been used.

## 4. A form bound at the smaller counting scale

On (7), for each fixed $\epsilon>0$ there is a scalar
nonnegative multiplication $B_\epsilon$ on sites such that

$$
 \begin{aligned}
 |\langle\psi,\mathcal K\psi\rangle|+\|\mathcal K\psi\|^2
 &\le\epsilon\langle\psi,L\psi\rangle
       +\sum_{x\ \mathrm{sites}} B_\epsilon(x)|\psi(x)|^2,\\
 \sum_{x\ \mathrm{sites}} B_\epsilon(x)^2
 &\le C_{B,\epsilon} V\eta/\beta .
 \end{aligned}                                                       \tag{9}
$$

To see this, keep only $\mathcal K_Q$ on good boxes in the
linear term. Omitted paths either cross a boundary or belong to
a bad box. Their scalar cost by (4) is bounded by $C W(x)$ at
sites in bad boxes or within distance six of a boundary, and
zero elsewhere. Its square sum costs at most
$C(\sum_{Q\ \mathrm{bad}} E_Q+E/\ell)$ by the chosen strip
bound and finite overlap. For the square term of (4), on those
same sites use $W^2\le60 W$ and elsewhere
$W^2\le C_{A_0}\ell^4/\beta$ by the good-box cutoff. The square
sum of this last constant over all sites is at most $CV\ell^8/\beta^2$.

Work on a good box in its open frame. Split $\psi$ there into its
constant mean $\psi_0$ and the zero-mean difference $\psi_1$.
Let $D_Q(\psi)$ denote the sum of squared **covariant** endpoint
differences over internal edges. Then

$$
 \begin{aligned}
 \|\psi_1\|^2
 &\le C\ell^2\big[D_Q(\psi)+d^2\|\psi\|^2\big],\\
 \|\mathcal K_Q\|&\le C\ell^2/\sqrt\beta,\qquad
 \|\mathcal K_Q\psi_0\|\le C\|\psi_0\|/\sqrt\beta .
 \end{aligned}                                                       \tag{10}
$$

All norms on the right are on this box. The ordinary path
Poincaré bound in one direction follows by expressing a
difference at two sites as the sum over intermediate edges,
squaring and averaging both endpoints. The length and the
averaged multiplicity after summing one endpoint each cost at
most $2\ell$. In four directions telescope the commuting
coordinate-averaging projections. For ordinary differences
relative to covariant ones the extra link cost in squared norm
is at most $Cd^2\|\psi\|^2$. This proves the first bound. For the
second, each chord is at most $C\sqrt{E_Q}$. For the third use
(4) with just internal paths, so the sum of squared local
maxima costs $CE_Q$, and $|\psi_0(x)|^2=\|\psi_0\|^2/v$.

The constant-constant term in the linear form costs
$\|\overline{\mathcal K}_Q\|_{\rm HS}\|\psi\|^2$.
Using (10) the other terms in modulus cost at most

$$
 \begin{aligned}
 & C\frac{\ell^4}{\sqrt\beta}
         \big[D_Q(\psi)+d^2\|\psi\|^2\big]
  +C\frac\ell{\sqrt\beta}\|\psi\|
         \big[D_Q(\psi)^{1/2}+d\|\psi\|\big]\\
 &\quad\le \tfrac{\epsilon}{2} D_Q(\psi)
   +C_\epsilon\left[\frac{\ell^4d^2}{\sqrt\beta}
                   +\frac{\ell^2}{\beta}
                   +\frac{\ell d}{\sqrt\beta}\right]\|\psi\|^2
 \end{aligned}                                                       \tag{11}
$$

for sufficiently large $\beta$. We used $\ell^4/\sqrt\beta\to0$.
Since $d=C_{A_0}\ell^{5/2}/\sqrt\beta$ and $\ell^{12}\le\beta$,
the bracket is at most $C\ell^4/\beta$. Its square is at most
$C\eta/\beta$. The constant-constant costs in squared site norm
sum to at most $C_B V\eta/\beta$ by (7). Combining all the scalar
costs gives (9), since
$\sum_Q D_Q(\psi)\le2\langle\psi,L\psi\rangle$.
This treatment lets the reference constant vectors jump between
boxes. No derivative of a box indicator is applied to a low mode.

## 5. Min–max and the source integral

On Wilson choose $\epsilon<\min_{m\in J}(1+m)$ in (9) and use
(5). On overlap apply (9) to $\psi$ and to
$\mathrm{chir}\,\psi$ in (6), using commutation with $L$ and a
sufficiently small fixed $\epsilon$. In both cases there is a
nonnegative scalar potential $B'$ with square sum at most
$C_{B,J} V\eta/\beta$ such that, on the entire spectral subspace
counted on the respective line of (1),

$$
 \langle\psi,(L-B')\psi\rangle\le
 \begin{cases}
 C_J(t^2-m^2)_+\|\psi\|^2&\text{Wilson},\\
 C t^2\|\psi\|^2&\text{overlap}.
 \end{cases}                                                         \tag{12}
$$

For either right-side coefficient $a$, the count is at most
$3072\sum_{x\ \mathrm{sites}}(B'(x)+a+N^{-2})^2$ by the [heat
estimate and its counting proof](../overlap_adjoint_20261205/plaquette_low_mode_count.md).
Indeed $L+N^{-2}$ has diagonal heat trace at time $v>0$ bounded
by $192v^{-2}$ by unitary path domination with all twelve
coordinates. Put $P=B'+a+N^{-2}$. The map
$\psi\mapsto e^{-v(L+N^{-2})/2}P^{1/2}\psi$ to the space with
measure $dv$ has at least the counted number of singular values
$\ge1$ by congruence and (12). Split its input at
$vP(x)=1/4$. The low part has norm at most $1/2$ by contraction.
The high part has squared Hilbert–Schmidt norm at most
$768\sum_{x\ \mathrm{sites}}P(x)^2$ by integrating the diagonal
heat bound. On the indicated right singular subspace this high
part has minimum norm at least $1/2$ on unit vectors. This proves
the count and (1), also at an equality threshold.

Take $\mathcal B$ equal to the failure of (7).
The proof there gives (2) with arbitrarily large $B$. To check
the simultaneous source assertion use $b_*$ the first ternary
width $\ge\eta^{-1/4}$. By [the mixed expansion §§2–3](mixed_stop_exclusion_dec12.md)
the sum over all coordinate subsets at widths $b_*$ through $N/32$
together, and over at most $\lfloor V\eta/\log N\rfloor$ earlier
coordinates, with weight $N^q$ per earlier coordinate, is bounded
at every field by $e^{C_q V\eta} C(1/b_*)$. Here $q\ge0$ is fixed.
The noise covariance is independent of bare mass. Its norm stays
below two, and surviving fine rows retain their actual transports
and dilation. Use (2) with $B>A+C_q$. There is no division by
a fieldwise vacuum in this argument. It proves the claim for
bounded gauge spectators as well.

## 6. An enlarged mass window on overlap

Under the normalized overlap law of **any** $0\le m\le1$,
the failure probability in (2) is at most $e^{-AV\eta}$.
The same conclusion holds for the normalized massless terminal
top law on increasing $B$ by a constant. Indeed that top word is
among the late subsets, and its integral is at least $2^{-r/2}Z_0$
for fixed terminal rank $r=12\cdot32^4$, by [the original lower
bound](../overlap_adjoint_20261205/square_root_terminal_pressure.md).
On Wilson at negative mass (2) is an absolute estimate on the
exceptional event in signed units. It does not assert existence
of a positive original field law.

For any $m_N\downarrow0$ with $\beta m_N^2/\eta\to\infty$,

$$
 \boxed{
 \lim_{j\to\infty}\left.\frac1{3V}\partial_{m^2}\log Z_m\right|_{m=m_N}
 =\int_{[-\pi,\pi]^4}\frac{1-\sigma(k)^2}{\sigma(k)^2}
                    \frac{d^4k}{(2\pi)^4},}                          \tag{13}
$$

where $\sigma(k)$ is the free massless half-overlap singular
symbol. This includes $m_N=\beta^{-1/2}$ and
$m_N=\beta^{-1/2-1/32}$. The [previous derivative (3)](../overlap_adjoint_20261205/bulk_spectral_limit.md)
required $\beta m_N^2\to\infty$.

In detail, writing $s$ for squared singular values of the
massless $D$ with multiplicity, the differentiated finite law is

$$
 \frac1{3V}\partial_{m^2}\log Z_m
 =\mathbb E_m\frac1{12V}
 \sum_{\substack{s\in\operatorname{spec}(D^*D)\\
                        \mathrm{with\ multiplicity}}}
            \frac{1-s}{s+m^2(1-s)}.
$$

Use (1) at $t=\sqrt x$. The expected cumulative fraction through
$x$ is bounded by
$C(x^2+N^{-4}+\eta/\beta)+e^{-AV\eta}$.
On $0\le s\le h\le1/2$ dominate the summand by $2/(s+m^2)$.
Integrating the cumulative bound by parts, including any atom
at zero, bounds this part by
$C[h+(N^{-4}+\eta/\beta+e^{-AV\eta})/m^2]$.
Above a fixed continuous cutoff at $h/2,h$ use the [uniform
bulk comparison (1)](../overlap_adjoint_20261205/bulk_spectral_limit.md),
valid on $\beta E\le C_B V$ by the translated tree estimate
there. The cutoff integrands converge uniformly on their
support. Let $h\downarrow0$ using the free inverse-square
moment in [the grid calculation](thermal_mass_response_dec12.md).
This gives (13).

For example, for fixed $0<M_1<M_2$ the same integration with
$m\in[M_1/N,M_2/N]$ gives

$$
 0\le\frac1{3V}\log\frac{Z_{M_2/N}}{Z_{M_1/N}}
 \le \frac{C(M_2^2-M_1^2)}{N^2}
        +C\frac\eta\beta\log\frac{M_2^2}{M_1^2}.
$$

The error in the count can still grow as $V\eta/\beta$ in
absolute dimension. In particular integrating the last derivative
bound to zero would cost a divergent logarithm. The physical
terminal source ratio, the Wilson critical mass and the
uniform normalization of every retained word remain open.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
