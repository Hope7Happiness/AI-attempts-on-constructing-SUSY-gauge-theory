# The real supercharges and low energies in every Lorentz frame

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap F07 and F10.
Human operator Li Botao. OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **d559aa53290500195b6f63484a3de6215a0998c5**.
Use [the selected sector](overlap_sector_boundary_dec26.md)
**fea349f485004d70d0bd539fff6a6cd4a0f460bd**,
[flux (2)–(4)](overlap_sector_flux_dec26.md)
**079eced5d5d0d67d1eac5d952c66d3c8f75ae13b** and the following
inputs on the same fitted massless measure with periodic links,
four antiperiodic spin directions, trivial external center background
and the same cutoff and bounded-deficit period subsequences.

* [Zero energy Theorem 1 and Corollary 1](overlap_vacuum_energy_zero_dec26.md)
  **d87fb1310b7d3b671f2ba9de82f79f0a4be96c0a**,
  [current action (17),(19),(23)](overlap_supercharge_algebra_dec25.md)
  **5d6e73239bb2937d3225e85794f27910c7446791** and
  [integrated stress §§1–3](overlap_integrated_stress_generators_dec26.md)
  **e14c109aed8de7c84945a064731564c1676fa8b0**.
* [Cone (24),(28)–(30)](overlap_forward_cone_dec26.md)
  **d62c681a43badce702f3eccd0bf1cf00f0b3b70a**,
  [closed domains (1)–(3)](overlap_closed_adjoint_domains_dec26.md)
  **cbd6364eb3c9711ddb11467f45c0b2a3a212411e**,
  [rotations Theorem 3](overlap_rotations_dec26.md)
  **85f13a2f3805d247d5966581607b14f31523f1a6**.
* [Generation (20), Theorems 3–4 and Sectors](overlap_generation_dec26.md)
  **665ec8161370442f24ec4a74efc49f2925192fb7**,
  [locality (2),(3),(7)](overlap_locality_dec26.md)
  **82b280a78353f3609c0a2977cbd866b9208d911b**,
  [current Lemma 2, (6),(7),(13),(14)](overlap_charge_limits_dec26.md)
  **1674ccac109997ba31e4f3eac881633488875086** and
  [norm charges Lemma 2, (4)–(9), §5](overlap_norm_charges_dec26.md)
  **1e98715c10fbfb5ad50f63ccba0405e9e37b9994**.

## 1. Closed real charges and the physical zero

Use the unit spinor $\xi$, its Pauli direction $\mathbf n_\xi$,
the chiral linear combination $T$ and its actual Hilbert adjoint
$T^*$ of closed domains §1. In the component convention of that note,
$\xi$ gives the row of coefficients for the two $Q_\alpha$ and
$\bar\xi$ the conjugate row for $Q_\alpha^*$. Write
$L_\xi=H+\mathbf n_\xi\cdot\mathbf P$ for the corresponding
nonnegative translation generator, with the Euclidean spatial
dot product. The common chiral domain is $D(H^{1/2})$. For this
one pair the exact intersection is $D(L_\xi^{1/2})$.

**Theorem 1.** Each of the two symmetric operators
$$
                   T+T^*,\qquad \mathrm i(T-T^*)                     \tag{1}
$$
is essentially self-adjoint on the local polynomial core
$\mathcal D_{\rm loc}$ of the boundary note. Its closure has
domain $D(L_\xi^{1/2})$ and square $a L_\xi$ with exact domain
$D(L_\xi)$. Here $a>0$ is the coefficient of the renormalized
current action in cone (28). Taking the two coordinate spinors
gives all four real generators. In the selected sector their
joint kernel is precisely $\mathbb C\Omega$.

**Proof.** Denote either expression on $\mathcal D_\infty$ by $S$.
The same-chirality squares vanish and the mixed bracket gives
$$
        S^2\Psi=a L_\xi\Psi,\qquad
        \|S\Psi\|^2=a\|L_\xi^{1/2}\Psi\|^2
        \qquad(\Psi\in\mathcal D_\infty).                          \tag{2}
$$
Every vector in $D(L_\xi^{1/2})$ is approximated in that graph norm
by its heat translates $e^{-tH}\Psi$, $t\downarrow0$, by joint
spectral calculus. Those are approximated by $\mathcal D_{\rm loc}$
in $H$ graph norm. Use $0\le L_\xi\le 2H$. Thus the closure
of the restriction to either core has exactly this domain by
(2). On the domain it equals the sum in (1) by closed domains
(3), which controls each summand.

For $\Psi\in D(S^*)$, testing the adjoint on $\mathcal D_\infty$
and using heat commutation gives
$S^* e^{-tH}\Psi=e^{-tH} S^*\Psi$. The vector on which $S^*$
acts on the left belongs to $\mathcal D_\infty$, where $S^*=S$.
Taking $t\downarrow0$ in both graph coordinates puts $\Psi$ in
the closure of $S$. Hence the closure is self-adjoint. Its square
is self-adjoint and agrees with $a L_\xi$ on $\mathcal D_\infty$,
a core for $L_\xi$ by the same heat argument. This proves equality
of operators with domains. The translation groups commute with
each closure by invariance of the core and cone Theorem 3(c).

For the two coordinate spinors the two $L_\xi$ add to $2H$.
Their common form kernel is the energy-zero space. By
$H\ge|\mathbf P|$ and the unique translation-invariant line
of this extremal representation it is exactly $\mathbb C\Omega$.
In particular $\Omega$ belongs to all component and adjoint
domains, and each component kills it by cone (28). $\square$

The normalization used in (2) can be checked before taking the
physical vacuum expectation. In current action (17),(23) the
identity coefficient is $m/a=-e$. The zero energy theorem on
the chosen subsequences gives $e=0$. In the sum of the two
global/local mixed brackets of integrated stress (1) the $C_1$
terms cancel. The spatial curl $C_3$ tends to zero by §2 there.
With its normalized smearing $h_R$ the stress limits on the
multiplet core are
$$
       \Theta^E_{44}(h_R)\longrightarrow-H,\qquad
       \Theta^E_{4j}(h_R)\longrightarrow-\mathrm iP_j .             \tag{3}
$$
The multiplet core is a graph core on this very space by
generation (20). Thus $H,\mathbf P$ in (2) are the same generators
as in the physical mixed bracket, with its already fixed
$\sqrt{2/a}$ conversion from cone (30) to coefficient two.
One cannot insert a nonzero constant in (3). Its smearing would
give that constant times $R^3\int\chi$ since the time integral
is one. No shift of $H$ is used to establish (2) or the vacuum
claim.

## 2. The maximal domains in different frames

For an element $g$ of the universal cover of the proper orthochronous
Poincaré group let $U(g)$ be the representation of rotations
Theorem 3 and $d$ its stated Weyl spin matrix, trivial on translations.
For $\alpha=1,2$ the operator equalities on $D(H^{1/2})$ are
$$
 \begin{aligned}
 U(g)Q_\alpha U(g)^{-1}
   &=\sum_{\substack{\gamma=1,2\\\mathrm{Weyl\ components}}}
                     d(g^{-1})_{\alpha\gamma}Q_\gamma,\\
 U(g)Q_\alpha^* U(g)^{-1}
   &=\sum_{\substack{\gamma=1,2\\\mathrm{Weyl\ components}}}
                     \overline{d(g^{-1})_{\alpha\gamma}}\,Q_\gamma^* .
 \end{aligned}                                                      \tag{4}
$$
These are the component rows of rotations (27), with the adjoints
from cone (29). In the original dotted basis the adjoint column
is $-\mathsf S\,\overline Q$, where $\mathsf S$ is the reflection
matrix. Thus the dotted column transforms with
$\mathsf S^{-1}\overline{d(g^{-1})}\mathsf S$.
Both commutators with $H$ and with every $P_j$ vanish on
$\mathcal D_\infty$ for every component by cone Theorem 3(c).

For the closed identity take the closure of each right side of
(4) **on the common domain**. In fact that domain is a core for
all individual charges by heat regularization, and is invariant
under $U(g)$ by the forward cone. Thus the left side has exactly
the closed domain on the right. This proves covariance also of
the individual maximal graphs, without replacing the domain of
a closed row by the intersection of its summand domains. For
a general row $\xi$ the new row is $\xi d(g^{-1})$. Its adjoint
has the conjugate row. Apply the same proof to the real combinations
(1), multiplying the unit-row result by the length of the new row.
The joint energy form domain and all energy graph orders are invariant
in both directions, uniformly on compact subsets of the group,
since for the Lorentz part $\Lambda$ the ratio
$(\Lambda p)^0/p^0$ is bounded above and away from zero on the
nonzero forward cone there. At the origin both energies are zero.


## 3. A single compact time support for all frame derivatives

Use the spatial cutoff $\chi_R$ of norm charges (1) and any fixed
time width $\tau>0$. For $R\ge3$ in the fixed reference units use
norm charges (6) with
$$
     b=(\log R)^4,\qquad E_0=\exp(-(\log R)^2),\qquad M=b^2/E_0 .
                                                                    \tag{5}
$$
Write $Q_{\alpha,R}$ for the smearing of $J_{4\alpha}$ and use
the same filter for $\bar J_{4\dot\alpha}$ and the reflected
linear combinations. For $\ell\ge0$ write $\partial_g^\ell$ for
any group derivative of order $\ell$ in fixed local coordinates,
using compact coordinate subsets for uniform estimates. The
energy weight $H^{-s}$ for $s>0$ below is the spectral inverse
power on the orthogonal complement of its kernel. For $s=0$ it
is the identity.

**Theorem 2.** For every compact set $K$ of frames and translations,
every choice of integers $\ell,k,N\ge0$, and $0\le s<5/2$,
$$
 \boxed{\displaystyle
   \sup_{g\in K}\|(1+H)^k H^{-s}
                  \partial_g^\ell U(g)Q_{\alpha,R}\Omega\|
         \le C_{K,\ell,k,N,s} R^{-N}.}                              \tag{6}
$$
For any $\Psi\in\mathcal D_{\rm loc}$ one has
$$
 \boxed{\displaystyle
  \sup_{g\in K}\left\|(1+H)^k\partial_g^\ell
   \left(U(g)Q_{\alpha,R}U(g)^{-1}-
        \sum_{\substack{\gamma=1,2\\\mathrm{Weyl\ components}}}
          d(g^{-1})_{\alpha\gamma}Q_\gamma\right)\Psi\right\|
       \le C_{K,\ell,k,N,\Psi} R^{-N}.}                              \tag{7}
$$
Both conclusions hold with the opposite chirality and with the
corresponding adjoint rows of (4) using their own positive-energy
smearings. The inverse energy weights of (6) are only asserted
on the vacuum error.

**Proof.** Use the positive trace $\rho$ of the vacuum spectral
matrix over all components of $J,\bar J$. The momentum is
$p=(E,\mathbf p)$ in the closed forward cone. Current Lemma 2
bounds the norm of each point-current vector after imaginary time
$t\ge1$ by $Ct^{-5/2}$. The spectral expression in its proof gives
$$
  \rho(E\le x)
     \le e^2\int e^{-2E/x}\,d\rho(p)\le C x^5
       \quad(0<x\le1).                                              \tag{8}
$$
This includes the spatial components needed under boosts. The trace
has polynomial growth at infinity by temperedness and positivity.
There is no atom at $p=0$. A mass measure atom on the light cone
away from the origin is allowed. On the dyadic shells below $x$,
(8) gives
$$
 \int_{0<E\le x} E^{-2s}\,d\rho(p)
     \le \frac{C 2^{2s} x^{5-2s}}{1-2^{-(5-2s)}} .                  \tag{9}
$$
These inputs are componentwise in the selected representation by
current Theorem 3 and its sector proof.

For the time transform write
$\widehat\eta(z)=\widehat g(z)\cos\sqrt{Mz-b^2}/\cosh b$
as in norm charges (6), where $\widehat g$ here denotes the
fixed scalar Schwartz factor of that formula. For each integer
$j\ge0$ and any $L\ge0$,
$$
 \left|(z\partial_z)^j\widehat\eta(z)\right|
  \le
  \begin{cases}
    C_j (1+b)^{2j}, & 0\le z\le E_0,\\
    C_{j,L}(1+M)^j e^{-b}(1+z)^{-L}, & z\ge E_0 .
  \end{cases}                                                       \tag{10}
$$
Indeed all derivatives of $w\mapsto\cos\sqrt w$ are bounded on
$w\ge0$, by regularity at zero and ordinary differentiation for
$w\ge1$. On $-b^2\le w\le0$ each derivative of fixed order is
bounded by $C_j e^b$, by the same argument with $\cosh$.
In the first region $Mz\le b^2$, and in the second region
powers of $z$ can be absorbed by the fixed Schwartz factor and its
derivatives. These estimates use the transform only on the
positive half line.

The transformed vacuum vector is the current smeared with the
Lorentz-transformed test function, with the finite component
matrix of locality (2) and the translation phase. In momentum
space the argument $p'$ of the original transform is the
inverse-transformed momentum. Its time coordinate $z$ satisfies
$c_K E\le z\le C_K E$, and every positive-order coordinate
derivative of $p'$ costs at most $C_{K,\ell}E$.
The factors in the scalar test are
$$
       R^3\widehat\chi(R\mathbf p')\,\widehat\eta(z)
$$
up to the translation phase and the spatial Fourier sign. Thus
each derivative on the temporal transform costs a bounded
coefficient times one of the Euler derivatives in (10). More
explicitly $z^j\partial_z^j$ is a polynomial in $z\partial_z$,
and products of $j$ differentiated time arguments are bounded
by $C z^j$. At most $\ell$ spatial or phase derivatives cost
$C(1+RE)^\ell$. Derivatives of the finite spin and vector matrices
are bounded on $K$. Differentiation at fixed $R$ is justified in
the test function topology and then in energy graph norms by the
field bounds. The positive matrix is bounded by its trace.

For $z\le E_0$ one has $E\le C_K E_0$ and $R E_0\le1$. By
(9),(10) the squared norm from this region is bounded, for large
$R$, by
$$
             C R^6(1+b)^{4\ell} E_0^{5-2s}.                        \tag{11}
$$
For $z\ge E_0$ integrate against the full trace with
$E^{-2s}(1+E)^{-L}$, finite for sufficiently large $L$ by (9)
and polynomial growth. With the fixed energy powers absorbed by
increasing the decay order in (10), the squared bound is
$$
             C R^{6+2\ell}(1+M)^{2\ell}e^{-2b}.                    \tag{12}
$$
The exponent in (11) contains $-(5-2s)(\log R)^2$ and in (12)
it contains $-2(\log R)^4+2\ell(\log R)^2$ in addition to powers
of $R$ and $\log R$. Each is at most $C_N R^{-2N}$ for every
fixed order. This proves (6), including the inverse domain.
The differentiated vectors remain orthogonal to the vacuum by
(8) or by parity.

Finally let $\Psi=A\Omega$ with $A$ homogeneous. All inverse
transforms of $A$ for $g$ in a compact neighborhood of $K$ have
supports in one double cone by locality (2) and generation
Theorem 3. For all sufficiently large $R$, flux (4) and (4)
of this note give the exact difference
$$
  U(g)(Q_{\alpha,R}-Q_\alpha)U(g)^{-1} A\Omega
            =(-1)^{|A|} A\,U(g)Q_{\alpha,R}\Omega .                \tag{13}
$$
In particular no derivative on the right hits a varying local
operator. Apply the energy bound of the fixed $A$ and (6) at
$s=0$ with the required higher $k$. This proves (7). $\square$

Equation (7) permits infinitesimal boosts and rotations of the
localized charge limits on this core. Translation derivatives
give zero for the global commutators. On the vacuum (6) controls
arbitrarily soft contributions even with the two inverse energy
powers $s=1,2$, without a gap. It uses the original integrated
current without a radius-dependent prefactor. The finite
smearings of the real combinations in (1) are sums of separately
filtered chiral smearings. Their limits are self-adjoint after
closure as proved above. The finite sums need not be symmetric.
Taking the Hilbert adjoint of a finite complex smearing instead
conjugates the filter, to which (10) on the positive half line
does not apply. No assertion is made about those limits, all
real fixed smearings, the condensate or higher source fields.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
