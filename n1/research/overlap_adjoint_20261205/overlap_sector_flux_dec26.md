# Spatial momentum of an odd local field and the surface terms of the charge algebra

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap F01, F03, F05, F09 and D12.
Li Botao, operator. OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250**.
Use [the vacuum representation and boundary conditions](overlap_sector_boundary_dec26.md)
**fea349f485004d70d0bd539fff6a6cd4a0f460bd** and its pinned inputs.
The interaction test there is independent of this proof. In particular use

* [Cone (28)–(30), Theorems 3–4](overlap_forward_cone_dec26.md)
  **d62c681a43badce702f3eccd0bf1cf00f0b3b70a**,
  [generation (20), Theorems 3–4 and sectors](overlap_generation_dec26.md)
  **665ec8161370442f24ec4a74efc49f2925192fb7**.
* [Current spectral formula (13), §5](overlap_charge_limits_dec26.md)
  **1674ccac109997ba31e4f3eac881633488875086** and
  [its polynomial domination](overlap_charge_limits_scope_review_dec26.md)
  **9dbb6f2ac4baa47b874a22ae33ea6ecc3de14be3**.
* [Locality (3), (5)–(7), Theorem 4](overlap_locality_dec26.md)
  **82b280a78353f3609c0a2977cbd866b9208d911b**,
  [localized charges (1)–(9) and §5](overlap_norm_charges_dec26.md)
  **1e98715c10fbfb5ad50f63ccba0405e9e37b9994**.

The assumptions include the cited construction and November inputs. Use
the selected interacting component with $e=0$, the all-antiperiodic
massless spin prescription and the fixed fit. In this note the support
of a real-time operator is a localization region for graded commutation.

## 1. Spatial spectral domination

Let $C$ be odd with $C,C^\dagger$ defined on $\mathcal D_\infty$
and mapping it into itself. Suppose that $C$ is localized in a double
cone of radius $\varrho/2$ and that $C^\dagger$ anticommutes with
the spatial translates of $C$ at spacelike separation. This includes
every odd local polynomial in the boundary note. Use the joint spatial
momentum projection $\mathbf 1_{\mathbf P}$ and put
$$
 \nu_C(D)=\|\mathbf 1_{\mathbf P\in D} C\Omega\|^2,\qquad
 M=\max(\|C\Omega\|^2,\|C^\dagger\Omega\|^2)
$$
for spatial Borel sets $D$. The mass spectral measure of the currents
will continue to be denoted by $\nu$ without a subscript.

**Theorem 1.** With $|D|$ the ordinary three-dimensional volume,
$$
 \boxed{\displaystyle
  \nu_C(D)+\nu_{C^\dagger}(-D)
     \le \frac{M\varrho^3}{3\pi^2}|D|,\qquad
  \|\mathbf 1_{|\mathbf P|<\delta}C\Omega\|^2
     \le \frac{4}{9\pi} M(\varrho\delta)^3 .}                        \tag{1}
$$

**Proof.** With $C(0,\mathbf y)=U(0,\mathbf y)CU(0,\mathbf y)^{-1}$
the sum of the two positive measures, the second reflected through
the origin, has Fourier transform
$$
 \begin{aligned}
 &\langle C\Omega,e^{-\mathrm i\mathbf y\cdot\mathbf P}C\Omega\rangle+
   \langle C^\dagger\Omega,e^{\mathrm i\mathbf y\cdot\mathbf P}
                                           C^\dagger\Omega\rangle\\
 &\hspace{22mm}=\langle\Omega,\{C^\dagger,C(0,\mathbf y)\}\Omega\rangle .
 \end{aligned}
$$
It is continuous, vanishes for $|\mathbf y|>\varrho$, and is bounded
by $2M$. Fourier inversion against Schwartz tests gives a density
bounded by
$$
        (2\pi)^{-3}\,2M\,\frac{4\pi\varrho^3}{3}
             =\frac{M\varrho^3}{3\pi^2}.
$$
Integrating over the ball gives (1). Only the *sum* has been inverted.
Each summand is dominated by that sum. No gap, time analyticity or
pointwise bound on an individual unreflected correlation is needed.
The sign between the two measures is essential. $\square$

## 2. An exact bracket on any mutually local extension on this space

Write $Q$ for a component $Q_\alpha$ or $\overline Q_{\dot\alpha}$
of cone (28)–(30), with the original two undotted or dotted spin
labels. The argument is componentwise, also for the fixed reflected
combinations giving $Q_\alpha^*$. Write $Q(R,\eta)$ for the corresponding
smearing in localized charges (1). Use real spatial $\chi=1$ on the
unit ball, smooth, supported in the ball of radius $c_\chi$ and
$0\le\chi\le1$, with $\chi_R(\mathbf x)=\chi(\mathbf x/R)$.
Initially $\eta$ is real, smooth, supported in $[-\tau,\tau]$ and of
integral one, with fixed $\tau>0$. Let $\widehat\eta,\widehat\chi$ have
the Fourier conventions of current spectral formula (13).

For an odd $C$ as in §1 the following bound holds:
$$
       |\langle C\Omega,Q(R,\eta)\Omega\rangle|
                    \le C_\eta\, M^{1/2}\varrho^{3/2}R^{-1},
                    \qquad R\ge1.                                   \tag{2}
$$
Here $C_\eta$ can also depend on the spatial profile, sector and spin
combination. Indeed the squared vacuum norms summed over the two
spin components, with a nonnegative spectral weight $w(E,\mathbf p)$,
are the integrals
$$
 R^6\int_{\mathbb R^3}d^3\mathbf p\,|\mathbf p|^2
      |\widehat\chi(R\mathbf p)|^2
      \int_0^\infty w(E,\mathbf p)|\widehat\eta(E)|^2\,d\nu(m),
 \qquad E=(m^2+|\mathbf p|^2)^{1/2}.                                \tag{3}
$$
This is the positive measure under (13), before the substitution
$\mathbf k=R\mathbf p$. The spectral weight multiplies the measure
by the joint spectral theorem. It holds on both chiralities, with a
fixed constant as an upper bound on combinations. The measure has
polynomial growth by localized charges (5), including at most a
finite atom at zero. Thus the mass integral for $w=1$ is bounded.
On $2^{j-1}<R|\mathbf p|\le2^j$ for $j\ge1$ the charge vector
has norm at most $C_N R^{1/2}2^{-Nj}$ for every $N$, and on
$R|\mathbf p|\le1$ the same with $j=0$. On these sets (1) gives
the bound $(4M/(9\pi))^{1/2}(\varrho 2^j/R)^{3/2}$ for the other
vector. Orthogonality of the shells and summation with $N>3/2$ prove
(2). A fixed real profile dilated to larger widths has the same
bound, since only a uniform majorant of $|\widehat\eta(E)|$ is used.

We use a local algebra as in the boundary note. More generally one
can include any graded, translation covariant, mutually local
$*$-algebra of compactly localized operators on this *same* Hilbert
space that contains the local polynomials. The involution is the
restricted Hilbert adjoint, localized in the same region. Require
each operator and its adjoint to act continuously on $\mathcal D_\infty$
in the graph seminorms and preserve that domain. Localized products
have the union of their localization regions, or a containing double
cone. The actual polynomial algebra satisfies these conditions.
No such existence assertion for missing higher fields is made.

**Theorem 2.** If $A$ belongs to that algebra and is homogeneous with
support in $B_\varrho$, then for every complex normalized profile with
support in $[-\tau,\tau]$,
$$
       [Q(R,\eta),A\}=[Q,A\}\quad\text{on }\mathcal D_\infty,
                         \qquad R>2\varrho+\tau.                     \tag{4}
$$
The bracket is the graded commutator, so the sign preceding
$A Q$ in it is $-(-1)^{|A|}$.

**Proof.** First fix the real profile. Once the plateau contains
the indicated cone, differences of the spatial cutoffs are supported
spacelike to $A$. Thus the left side is independent of $R$.
For $B,D$ homogeneous local polynomials compute its difference from
the right side between $B\Omega$ and $D\Omega$,
$$
 \begin{aligned}
 &\langle (Q(R,\eta)^\dagger-Q^*) B\Omega,A D\Omega\rangle\\
 &\hspace{10mm}-(-1)^{|A|}
             \langle A^\dagger B\Omega,(Q(R,\eta)-Q)D\Omega\rangle .
 \end{aligned}
$$
Here and below global adjoints are restricted to the common domain.
For sufficiently large $R$, locality (7) for $B,D$ and the global
vacuum relations replace the first difference by
$(-1)^{|B|} B Q(R,\eta)^\dagger\Omega$, and the second by
$(-1)^{|D|}D Q(R,\eta)\Omega$. Move the two polynomials to the
other side of their respective inner products. The two vectors to
test against the localized vacuum charges are now
$B^\dagger A D\Omega$ and $D^\dagger A^\dagger B\Omega$.
They are odd local vectors or the corresponding pairing vanishes.
For real smearing the restricted adjoint of the localized charge
also uses a real profile. Hence (2) shows that the difference is
zero in the limit. Its independence of $R$ gives equality throughout
the stated range. Density and graph continuity give equality on
$\mathcal D_\infty$: approximate each vector in graph norms of
successively increasing integer order by local vectors.

For another time profile with the same integral, the difference is
the derivative of a compact smooth function on the same interval.
Current conservation moves this derivative onto the spatial cutoff,
whose gradient is supported spacelike to $A$. This is a distributional
identity for smeared currents on $\mathcal D_\infty$ by conservation
and energy bounds. Thus the bracket is unchanged. This step is
linear and is performed before estimating norms of complex profiles.
$\square$

In particular for each fixed such $A$, $[Q,A\}$ is again an operator
of bounded localization region: choose **one** allowed finite spatial
cutoff and one compact time profile in (4). The new region can be
larger. The rule of Leibniz applies on the invariant domain.
The span of $A\Omega$ for this algebra is dense and stable under all
the charges and their reflected combinations, since $Q\Omega=0$.
For the ordinary polynomial algebra the same argument uses just
generation Theorem 4. For differentiable translations of the
polynomials the generators preserve their local vectors by
differentiation of compact smooth test functions.

## 3. Real profiles and the surface integral

Let $h$ be real smooth, supported in $[-1,1]$, with integral one.
For $0<\theta<1$ use
$$
    \eta_R(t)=(\theta R)^{-1} h(t/(\theta R)),\qquad
    Q_R=Q(R,\eta_R).
$$
In §§3–4 only, $\eta_R$ denotes this real dilation. Write $T$ for
another global component, possibly a reflected adjoint, and $T_S$
for its corresponding real dilation, with spatial cutoff as above.
In particular a reflected adjoint may here be the actual Hilbert
adjoint of a smeared current restricted to $\mathcal D_\infty$.

For integer $k\ge0$ and a unit spacelike coordinate direction $j$,
$$
 \|(1+H)^k H Q_R\Omega\|+
 \|(1+H)^k P_j Q_R\Omega\|\le C_k R^{-1/2}.                          \tag{5}
$$
Use $|\mathbf p|\le E$ in (3), then substitute $\mathbf k=R\mathbf p$.
For any $l\ge0$ the factor
$E^l(1+E)^{2k}|\widehat h(\theta R E)|^2$
is bounded by $C_{l,k,N}R^{-l}(1+m)^{-N}$, since $R\ge1$.
The mass integral of the last weight is finite for large $N$.
The remaining integral contributes $R$ times a finite constant.
Take $l=2$. For $l=1$ the corresponding bound is constant.

**Theorem 3.** On each local vector $A\Omega$ of the polynomial
algebra the spatial boundary flux satisfies
$$
 \|(1+H)^k [H,Q_R]A\Omega\|+
 \|(1+H)^k [P_j,Q_R]A\Omega\|\le C_{A,k} R^{-1/2}.                   \tag{6}
$$
The same holds with fixed finite time translations of these
dilations. In particular the first commutator, given by the
spatial gradient of $\chi_R$ paired with the spatial current in
localized charges Corollary 1, has zero limit in all these norms.

**Proof.** For $G=H$ or $P_j$, both $A$ and $[G,A]$ are local.
Equation (4) applies to both for large $R$. The graded Jacobi rule
and $[G,Q]=0$ from cone Theorem 3 give
$[[G,Q_R],A\}=0$. Hence
$[G,Q_R]A\Omega=(-1)^{|A|}A GQ_R\Omega$.
Use graph continuity and (5). Finite time translations introduce
only a unit modulus spectral factor and a fixed displacement of
the support, absorbed by $(1-\theta)R$. $\square$

The same calculation for the complex approximants of localized
charges (6) gives $C_{A,k}R^{1/2-p}$, $p\ge2$, by their (8) with
one extra power of $1+H$. These approximants themselves converge
on the local domain by (4) and the vacuum estimate. Their limit
is $Q$. It commutes with time translations by cone Theorem 3,
and any fixed time shift of the smearing gives the same limit.
This separates the estimate of the spatial flux from the claim
of strong convergence of a *single* real charge, which is not used.

## 4. Strong anticommutators of two real localized currents

For each large $R$, take $S$ so that
$$
          (1-\theta)S>2(c_\chi+\theta)R .                           \tag{7}
$$
If the two choices of spatial cutoff differ, use the support
constant of the inner one. By (4) with $A=Q_R$, using a double
cone with radius just above $(c_\chi+\theta)R$,
$$
                \{T_S,Q_R\}=\{T,Q_R\}.                              \tag{8}
$$
Both orders occur on the left. One can use any outer normalized
profile supported in $[-\theta S,\theta S]$. Equation (8) has
no factor depending on a norm of the outer profile.

For $n\ge1$ put $R_j=2^{n+j}$ for $j=0,\ldots,n-1$. Use any
$S_n$ satisfying (7) with $R=R_{n-1}$ and let
$$
             X_n=\frac1n
               \sum_{\substack{0\le j<n\\\mathrm{spatial\ scales}}}Q_{R_j}.
$$

**Theorem 4.** On the local vectors of §2, for each $k\ge0$ integer,
$$
 \boxed{\displaystyle
 \|(1+H)^k\big(\{T_{S_n},X_n\}-\{T,Q\}\big)A\Omega\|
                     \le C_{A,k} n^{-1/2}.}                         \tag{9}
$$
This includes both equal-chirality brackets, both chiralities paired
with their physical adjoints and linear combinations. In particular
it is a limit of actual anticommutators with real test functions
at nested spatial cutoffs.

**Proof.** We first bound
$\|(1+H)^k H^{1/2}X_n\Omega\|^2$. For $R_i\le R_j$ the absolute
cross term for the two charge vectors with the indicated energy
weight is at most
$$
 \begin{aligned}
  C(R_iR_j)^3\int_{\mathbb R^3}d^3\mathbf p\,|\mathbf p|^2
  |\widehat\chi(R_i\mathbf p)\widehat\chi(R_j\mathbf p)|
  \int_0^\infty E(1+E)^{2k}
  |\widehat h(\theta R_i E)\widehat h(\theta R_j E)|\,d\nu(m)
  \ \le\ C_k(R_i/R_j)^3 .                                          \tag{10}
 \end{aligned}
$$
Indeed a component measure is dominated by the trace in (3).
Use polarization of the same spectral integral, keeping the two
profiles on different legs before taking absolute values.
Bound the two factors at $R_i$ by constants, and at $R_j$ use
$C R_j^{-1}(1+m)^{-N}$ for the weighted temporal factor.
The spatial integral then costs $C R_j^{-5}$. This proof includes
the atom at $m=0$. Thus
$$
  \|(1+H)^k H^{1/2}X_n\Omega\|^2
     \le \frac{C_k}{n}
         \left(1+2\sum_{\substack{l\ge1\\\mathrm{scale\ differences}}}
                         2^{-3l}\right)=\frac{9C_k}{7n}.            \tag{11}
$$

By (8) the error in (9) is $\{T,X_n-Q\}$.
For sufficiently large $n$, $X_n-Q$ graded commutes with $A$
and with the fixed local operator $[T,A\}$ by (4).
The graded Jacobi identity gives
$$
     \{T,X_n-Q\} A\Omega = A\,T X_n\Omega ,                          \tag{12}
$$
using both global vacuum relations. The $H^{1/2}$ bound of cone
(28) and commutation with $H$ show that
$\|(1+H)^k T X_n\Omega\|\le C\|(1+H)^k H^{1/2}X_n\Omega\|$.
Apply graph continuity of $A$ at the required higher order and
(11). This proves (9). $\square$

There is also a version with no scale average. Use the complex
profile in localized charges (6) on the inner charge, with
$b=p\log R$, $E_0=R^{-p}$ and $p\ge2$ at fixed temporal width.
Use a covering outer radius as in (7) for large $R$.
Equation (12) with this one inner charge gives error at most
$C_{A,k}R^{1/2-p}$ by localized charges (8). In this bracket the
outer smearing may even be a conjugated profile. No strong convergence
of that outer operator separately is needed.

**Meaning of the limit.** By cone (30) the same-chirality limits
are zero on this sector for every pair of spin components.
The mixed bracket with the Hilbert adjoint is exactly
$a(H+\mathbf P\cdot\sigma)_{\alpha\beta}$ in the matrix convention
of that equation, with $\alpha,\beta$ the two row and column
labels and $a$ the positive coefficient fixed by the current action.
The dot is the supplied Euclidean spatial metric. No change of
generator or shift of its zero has been made. The anticommutator
error in (12) commutes with fixed local words eventually, and its
vacuum vector tends to zero with all energy powers. Thus no extra
matrix element of a surface term survives in these brackets.
This last conclusion follows from a bound on the *whole* error.
It does not require that every possible unnormalized surface
integral be uniformly bounded as a form at infinity. The gauge
action and the boundary conditions are those of the vacuum note §3.
On the common invariant domain all graded Jacobi identities hold
by associativity. Cone Theorem 3 extends the global charge products
to $D(H)$. No domain-wall or string representation is claimed.

This proof does not identify the mixed bracket with a particular
lattice stress insertion. It concerns the charges and the actual
reconstructed translations. Equation (9) is for the anticommutator.
It does not take the two ordered products of real charges separately,
or the localized adjoint at the identical cutoff in place of (7).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
