# Ordered products of localized supercharges with vanishing differences of radii

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap F05.
Human operator Li Botao. OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **d559aa53290500195b6f63484a3de6215a0998c5** and
[the flux theorem](overlap_sector_flux_dec26.md)
**079eced5d5d0d67d1eac5d952c66d3c8f75ae13b**.
Use the same actual massless fitted all-antiperiodic vacuum sector
with $e=0$, the field content and the hypotheses of
[the boundary note](overlap_sector_boundary_dec26.md)
**fea349f485004d70d0bd539fff6a6cd4a0f460bd**.
The two inputs to the product estimate are locality and a bound
on a vacuum vector, both on this one representation.

* [Cone Theorem 3, (28)–(30)](overlap_forward_cone_dec26.md)
  **d62c681a43badce702f3eccd0bf1cf00f0b3b70a** and
  [closed domains §§1–4](overlap_closed_adjoint_domains_dec26.md)
  **cbd6364eb3c9711ddb11467f45c0b2a3a212411e**.
* [Generation (20), Theorems 3–4, Sectors](overlap_generation_dec26.md)
  **665ec8161370442f24ec4a74efc49f2925192fb7** and
  [energy (16)–(20)](overlap_energy_bounds_dec25.md)
  **e5ce1550d18b6510a95680b5c2920a2690c8e831**.
* [Current measure (13) and variations (14)](overlap_charge_limits_dec26.md)
  **1674ccac109997ba31e4f3eac881633488875086**,
  [locality (5)–(7)](overlap_locality_dec26.md)
  **82b280a78353f3609c0a2977cbd866b9208d911b** and
  [norm charges Lemma 2, (4)–(12), §5](overlap_norm_charges_dec26.md)
  **1e98715c10fbfb5ad50f63ccba0405e9e37b9994**.

Norm charges (10)–(12) give order-independent convergence for widely
separated spatial radii. Here one sequence works in every order
even for successive radii with differences tending to zero.
A second construction uses one identical spatial cutoff at every
position of an ordered product. The time profiles in the two
constructions will be specified separately.

## 1. Domain and a sharper plateau condition

Use the Hamiltonian $H$ and spatial momentum $\mathbf P$ on
$\mathcal H_{\mathfrak F}=\mathcal H_{\mathfrak M}$ of generation (20).
Write $T$ for any $Q_\alpha,\overline Q_{\dot\alpha}$ or the reflected
combinations giving their physical Hilbert adjoints, with fixed spin
components as in cone (29). All estimates permit fixed linear
combinations. For $k$ a nonnegative integer the spectral theorem,
$H\ge|\mathbf P|$ and heat commutation give
$$
 \begin{aligned}
 \|(1+H)^k T\Psi\|&\le C_T\|(1+H)^kH^{1/2}\Psi\|,\\
 \|(1+H)^k P_j\Psi\|&\le\|(1+H)^kH\Psi\|.
 \end{aligned}                                                     \tag{1}
$$
First apply the charge estimate on bounded energy intervals, then
take the graph limit using closedness. Thus
$\mathcal D_\infty=\bigcap_{k\ge0}D(H^k)$ is dense by spectral
cutoff and invariant under all charges and conjugates, $H,\mathbf P$
and translations. Each compact spacetime smearing of a represented
field and its restricted adjoint preserves this domain continuously
in its graph norms by the energy and generation estimates. This
constructs the common domain and all products on it without a
vacuum-domain assumption. Two adjacent charge factors alone also
act successively on $D(H)$ by (1) with the intermediate half power.

For the limits take the smaller common core
$\mathcal D_{\rm loc}=\mathcal P_{\rm loc}\Omega$, with the vacuum
$\Omega$ and algebra of all represented renormalized fields of
dimension at most four as in the boundary note. The spectral
projection at energy zero gives $\Omega\in\mathcal D_\infty$ and
(1) gives $T\Omega=0$ for every component, *before* any localized
product limit. Here the input is the proved cone estimate on
the selected functional, not a postulate about F10. Generation
Theorems 3–4 and flux (4) make this core invariant. In detail,
for a homogeneous local polynomial $A$ the graded commutator
$[T,A\}$ equals that with one sufficiently large fixed smooth
localized current. Hence it is a local polynomial, and
$T A\Omega=[T,A\}\Omega$. The generators $H,P_j$ differentiate
the test functions, translations translate them. Density in
each energy graph norm follows already from the smaller multiplet
core. In particular both global products and localized products
are defined on one dense domain, with no energy restriction on
the physical space.

Use $B_\varrho=\{(t,\mathbf x): |t|+|\mathbf x|<\varrho\}$.
Write $T(f,\eta)$ for the localized current of norm charges (1)
with spatial profile $f$, equal to one on $|\mathbf x|\le R$ and
smooth of compact support. Use any smooth time profile $\eta$
of integral one supported in $[-\tau,\tau]$. For $A$ localized
in $B_\varrho$ one has on $\mathcal D_\infty$
$$
        [T(f,\eta),A\}=[T,A\},\qquad R>\varrho+\tau .               \tag{2}
$$
Indeed compare with a much larger spatial plateau with the *same*
time profile, for which flux (4) applies. Every point of the
difference has $|\mathbf x|\ge R$, $|t|\le\tau$. For a point
$(s,\mathbf y)$ of $B_\varrho$,
$$
       |\mathbf x-\mathbf y|-|t-s|
        \ \ge\ R-\tau-|\mathbf y|-|s|\ >0 .
$$
Graded locality proves (2) without a loss proportional to
$\varrho$. This matters when two successive radii are close.

## 2. One sequence for every ordering

For integers $n\ge 9$ let
$$
 R_n=\sqrt n,\qquad \tau_n=\frac{1}{10R_n},\qquad
 b_9=9,\qquad b_{n+1}=\exp(2b_n).                                  \tag{3}
$$
Choose a fixed smooth real $u$, one on $(-\infty,0]$, zero on
$[1,\infty)$ and between zero and one. The spatial function is
$f_n(\mathbf x)=u((|\mathbf x|-R_n)/\tau_n)$, smooth also at zero.
For $b\ge1$ let $\eta_b$ be norm charges (6) with width one,
$E_0=e^{-b}$ and $M=b^2 e^b$. Use the same time profile for both
chiralities,
$$
       \eta_n^{\rm loc}(t)=\tau_n^{-1}\eta_{b_n}(t/\tau_n),\qquad
       T^{(n)}=T(f_n,\eta_n^{\rm loc}).
$$
To approximate the physical adjoint take the reflected combination
of the other chiral current with this positive-energy filter.
Conjugation of the filter would be a different prescription.
Each $T^{(n)}$ has support in $|t|+|\mathbf x|\le R_n+2\tau_n$.
Moreover
$$
 R_{n+1}-R_n=\frac1{R_n+R_{n+1}}>
 \frac{2}{5R_n}>2\tau_n+\tau_{n+1}.                                \tag{4}
$$
Here $R_{n+1}/R_n\le\sqrt 2<3/2$. A larger index therefore
covers *all* preceding supports strictly in (2). This holds also
for variations and derivatives of those current smearings, since
current variations (14) stay in the current multiplet with the
same test functions and derivatives.

**Lemma 1.** For each $k$ and each fixed component there are
constants independent of $n$ such that
$$
 \begin{aligned}
 \|(1+H)^k T^{(n)}\Omega\|
     &\le C R_n^C e^{-b_n},\\
 \|(1+H)^k T^{(n)}\Psi\|
     &\le C R_n^C\exp(C b_n^3 e^{3b_n/2})\,
                   \|(1+H)^{k'}\Psi\| .                           \tag{5}
 \end{aligned}
$$
The second estimate holds for each fixed finite succession of
graded commutators with global charges and translation generators
applied to $T^{(n)}$, with possibly larger constants and $k'$.

**Proof.** By the current spectral formula before spatial dilation,
the squared first norm is bounded by a constant times
$$
 \int d^3\mathbf p\,|\mathbf p|^2|\widehat f_n(\mathbf p)|^2
 \int_0^\infty (1+E)^{2k}
       |\widehat\eta_{b_n}(\tau_n E)|^2\,d\nu(m),\qquad
 E=(m^2+|\mathbf p|^2)^{1/2}.                                      \tag{6}
$$
This uses the same positive measure $\nu$ as norm charges (4),
independent of the test. It applies to general smooth $f_n$ by
the underlying spectral density of current (13). We use
$\nu([0,m])\le C(1+m)^q$ of norm charges (5). For
$\tau_n E\ge e^{-b_n}$, Lemma 2 there gives the majorant
$4 e^{-2b_n}|\widehat g(\tau_n E)|^2$ on the squared transform.
The mass integral is at most
$C e^{-2b_n}\tau_n^{-2k-q-1}$. Indeed rapid decay allows the
remaining majorant $(1+\tau_n m)^{-q-1}$ after taking out
$C\tau_n^{-2k}$, and its integral is at most
$C\tau_n^{-q-1}\int(1+m)^{-q-1}d\nu(m)<\infty$.
By Plancherel the spatial integral is
$(2\pi)^3\|\nabla f_n\|_2^2\le C R_n^2/\tau_n$.

On $\tau_n E\le e^{-b_n}$ one has $E\le e^{-b_n}/\tau_n\le1$,
the transform is bounded by one and
$|\widehat f_n|\le C R_n^3$. The contribution is at most
$$
        C R_n^6\,\nu([0,1]) (e^{-b_n}/\tau_n)^5 .
$$
Together these prove the first estimate of (5), even with a
massless atom. For the second use the finite Schwartz seminorms
in the energy estimates. Each spatial derivative, time dilation
and support weight costs at most a fixed power of $R_n$.
Norm charges Lemma 2(c) bounds every required undilated temporal
derivative by $C\exp(CM^{3/2})$ with $M^{3/2}=b_n^3e^{3b_n/2}$.
For variations use (14) and differentiation. Alternatively, their
graph bounds follow directly from (1) on either side of the
operator. $\square$

**Theorem 1.** Let $w$ be any fixed finite word in compactly
smeared represented fields, $H,\mathbf P$ and global charges
including the adjoints. Mark $r\ge1$ charge occurrences. Use
$w_{n_1\ldots n_r}$ for the product with just those occurrences
replaced by the indicated localized charges. For every
$\Psi\in\mathcal D_{\rm loc}$ and integer $k\ge0$,
$$
 \boxed{\displaystyle
  \|(1+H)^k(w_{n_1\ldots n_r}-w)\Psi\|
         \le C_{w,k,\Psi}\exp\left(-\tfrac12 b_{\min_j n_j}\right)}
                                                                    \tag{7}
$$
for all pairwise distinct sufficiently large indices, in every order.
The sequence (3) is independent of the word, the vector, the sector,
the graph norm and the permutation.

**Proof.** Absorb a terminal local word into the product and take
$\Psi=\Omega$. Split the local operators by parity. For the largest
index $n$ factor the current product as $w'T^{(n)}w''$.
On the vacuum move the global charges and translation generators
in $w''$ to the right, using graded Leibniz and their vacuum
relations. This gives $w''\Omega=D\Omega$ with $D$ a finite sum of
local words of the parity of $w''$. There are two kinds of factors.

1. Fixed local operators and their finitely iterated variations or
   derivatives. Each is a fixed local polynomial by (2), using one
   fixed cutoff at a time. All fit in a ball independent of every
   index. Take the union over the finitely many elimination orders.
2. Remaining localized charges, possibly varied or differentiated.
   A variation of a current multiplet field stays a combination of
   multiplet fields and derivatives by (14), including for iterated
   variations. Hence each support is still within its original
   $R_i+2\tau_i$, $i<n$, and the second bound of (5) still holds.

It follows from (4) that (2) applies to $D$ for all sufficiently
large minimum indices. Consequently
$$
 w'T^{(n)}w''\Omega-w'Tw''\Omega
      =(-1)^{|D|}w'D\,T^{(n)}\Omega .                              \tag{8}
$$
No norm of $T^{(n)}$ occurs on the right, only its vacuum norm
in a possibly higher graph order. Composing the finitely many
estimates (1), (5) and those of the fixed local fields bounds
the norm of (8) with $(1+H)^k$ by
$$
 C R_n^C\exp\big(C b_{n-1}^3 e^{3b_{n-1}/2}-b_n\big)
               \le C e^{-b_n/2}.                                   \tag{9}
$$
Indeed $b_n\ge n$, $\log R_n/b_n\to0$, and division of the positive
term in the exponent by $b_n$ gives
$C b_{n-1}^3 e^{-b_{n-1}/2}\to0$. The constants involve only
the fixed word and required final norm. Remove the remaining
indices in descending order, keeping each already substituted
global operator in its original position. The triangle inequality
over at most $r$ errors proves (7). $\square$

For example take any two components $T,Q$, including the case
$T=Q$, and write $n,n+1$ on the two *occurrences*. Both
$$
       T^{(n+1)} Q^{(n)}\longrightarrow T Q,\qquad
       Q^{(n)} T^{(n+1)}\longrightarrow Q T                         \tag{10}
$$
hold in every energy graph norm on the same core. These are the
same two approximants in both orders. Adding gives the actual
anticommutator. By cone (30) it vanishes for the two equal-chirality
choices and is the prescribed spinor matrix of the reconstructed
translations for a chiral charge and its reflected adjoint.
Equation (7) allows one to take the limits in either subset of
the positions first. More explicitly, hold the complementary
indices fixed. Their localized currents are fixed local insertions,
so (7) applies to just the positions sent to infinity. Then apply
(7) to the remaining positions. Both iterated limits equal the
joint limit. Coincident indices have not been used.

## 3. The identical spatial function in every position

There is a different way to organize the limits if the **order**
of the factors is fixed. Use the original $\chi_R$ and any fixed
width $\tau>0$ in norm charges (1),(6). Label the marked positions
from left to right by $j=1,\ldots,r$. For $R_j\ge3$, $p\ge2$, set
$$
 b_1=p\log R_1,\qquad b_{j+1}=p\log R_{j+1}+\exp(2 b_j),\qquad
 E_{0,j}=e^{-b_j}.                                                  \tag{11}
$$
In position $j$ use $\chi_{R_j}$ and the width-$\tau$ filter (6)
there with parameters $b_j,E_{0,j}$. The time filters depend on
the radii at and to the left of the given position. Denote the
resulting product by $w_{R_1\ldots R_r}$.

**Theorem 2.** In the notation and domain of Theorem 1,
$$
 \boxed{\displaystyle
  \|(1+H)^k (w_{R_1\ldots R_r}-w)\Psi\|
       \le C_{w,k,\Psi}\big(\min_j R_j\big)^{1/2-p}}                 \tag{12}
$$
for all sufficiently large $\min_jR_j$, without any restriction on
relative radii. In particular one can set $R_1=\cdots=R_r=R$ and
use exactly the same spatial function.

**Proof.** For a single such smearing with parameters $R,b$,
$b\ge p\log R$, the two parts of the squared vacuum norm with
any fixed energy weight are bounded, by the proof of norm
charges (8), by
$$
 C\big(R e^{-2b}+R^6 e^{-5b}\big)\le 2C R e^{-2b}.
$$
Indeed $R^5e^{-3b}\le R^{5-3p}\le1$. The operator estimate
in (5) holds with $R,b$ in place of $R_n,b_n$ at fixed width.
Now substitute the global operators from **right to left**. The
part of the product to the right of the position being removed
contains no varying smearing, hence sends $\Psi$ to a fixed local
vector $D\Omega$. Equation (8) applies without comparing any two
radii. For $j>1$ the cost, in the logarithm, of all remaining
operators to the left is at most
$C+C b_{j-1}^3 e^{3b_{j-1}/2}$, since $p\log R_i\le b_i\le b_{j-1}$
for $i<j$. Thus the error from this position is at most
$$
 C R_j^{1/2-p}
       \exp\big(C b_{j-1}^3 e^{3b_{j-1}/2}-e^{2b_{j-1}}\big)
       \le C' R_j^{1/2-p}.
$$
At the leftmost marked position it is at most $C R_1^{1/2-p}$
directly. Summing the finitely many errors gives (12). $\square$

The increasing costs of (3) or (11) are paid by successively
smaller vacuum errors. An estimate of each single strong limit
alone would not justify multiplying the approximants. Equation
(10) exchanges products with the same two localized operators
in either order. Equation (12) gives identical spatial cutoffs,
with filters assigned by position. Reversing the order in (12)
changes the assignment. Neither result replaces two occurrences
by one identical spacetime smearing, or asserts convergence of
the Hilbert adjoint of the finite complex smearing. No such claim
is needed for the ordered products of the two chiral families.
There is no convergence claim on all of $\mathcal D_\infty$, no
mass gap assumption and no construction of missing higher fields.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
