# Two eliminations at one fixed cut

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D01.2 and C14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [gauge (1)–(5)](overlap_window_gauge_dec25.md)
through **03a91d2d9e626188b5d451261f4ba5ef50c0cb60**.
For the wave and mass increments of [loop (3)](overlap_window_loop_dec25.md),
blob **adfd5193f2963937adb8c996f1ea587c3362ee59**,
and the local test of [pole (4)–(6)](overlap_window_pole_dec25.md),
blob **4aeccfbd196154aa6a6885ee2e334b5fca5e0674**,
we prove
$$
 \boxed{\displaystyle
  \alpha_j=P_{j+1}^{\rm loc}-P_j^{\rm loc}
         +\frac1{\beta_{j+1}}\lim_{d\downarrow0}
                      \{J_{j+1}(d)-J_j(Ld)\}.}                     \tag{1}
$$
The comparison uses the flat part of the two
eliminations of [November §122.2, pp. 992–994](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02).
For the centered sources we must also keep the
root gauges, the two varying smearing columns
and the conditional fluctuations at momenta
omitted by the cut.

## 1. The joint linear law

Choose $\rho=Ld\le1$. First use auxiliary
tori with matched sides, keeping the time
spin sign. Use the translation character
of a coarse cell in direction three. Restrict
all gauge tangent variables to
$\operatorname{dist}(k_3^{\rm cell},2\pi\mathbb Z)>\rho$.
Thus a fine wave of momentum $k$ uses $Lk_3$
in this test. Use the same tree in each cell.
At fixed $L$ all maps below preserve this
restriction, including the linear tree gauge.
Call the fine link potential in this slice
$u$ and the coarse potential $B$. With $K_f,K_c$
here denoting the two classical gauge Hessians,
$Q_r$ the rooted linear predictor, $\alpha>0$
the noise stiffness and $d_c$ the coarse
gradient, take the Gaussian with quadratic
action
$$
        \tfrac12\big(\langle u,K_f u\rangle
           +\alpha\|B-Q_r u\|^2+\|d_c^\dagger B\|^2\big).           \tag{2}
$$
Use unit covariance scale in (2). When counting
corrections multiply its contractions by
$\beta_{j+1}^{-1}$. These are the classical
rows of [running §1](overlap_occupied_running_dec24.md),
blob **52565373e8e22a80c3396679b6485691534042a8**.
For fixed $B$ the fine Hessian has the
tree gap of (8.37). Minimizing the first
two terms gives the stationary linear lift
$A_{\rm tr} B$ and value $\langle B,K_c B\rangle/2$
by Theorem 8.1. Completing the square therefore
gives independent fluctuations
$$
   B\ \text{of covariance }(K_c+d_c d_c^\dagger)^{-1},\qquad
   Z=u-A_{\rm tr} B\ \text{of covariance }C_{\rm id}(0)
                                                               \tag{3}
$$
on the restricted spaces. $C_{\rm id}(0)$ is
the fixed-output inverse of loop §2. It is
gapped also without the restriction.

For a second evaluation take the transverse
fine link coordinate $v$ satisfying $d_f^\dagger v=0$
with $d_f$ the fine gradient. Every $u$ can
be written uniquely as $v+d_f\phi$ since
the site Laplacian is invertible on the cut.
In the tree slice $\phi$ is determined along
the trees by $v$ and its values $f$ at the
roots. Conversely any such $v,f$ give a
slice element. The rooted-gradient identity
of Theorem 8.1 gives
$$
                   Q_r u=Q_r v+d_c f .
$$
At fixed $v$ change $B,f$ to
$B-Q_r v-d_c f,\ d_c^\dagger B$.
Inverting the change just solves one coarse
site Laplacian. All Jacobians are constants
and cancel in normalized moments. The last
two squares in (2) now contain no $v$.
Hence $v$ has the inverse of $K_f$ on its
transverse space. Adjoin an independent
longitudinal Gaussian $d_f\psi$ with
precision $d_f d_f^\dagger$ on longitudinal
links, so $u'=v+d_f\psi$ has exactly the
fine covariance of gauge (1) on the folded
cut. The two descriptions satisfy
$$
                        u=u'+d_f(\phi-\psi).                       \tag{4}
$$
With $\rho>0$ fixed, all linear maps in
this construction are bounded on cell
Fourier components at fixed $L$, also in
the auxiliary period limit. The tree part
uses only finitely many links of a cell,
and the remaining inverses have a gap at
this cut. No uniform bound on $\phi-\psi$
as $\rho$ decreases is required.

## 2. Evaluating with the fine covariance

Before averaging, the centered two-source
coefficient divided by the empty coefficient
after transfer is
$$
               e^{z} S(u) K(u,\mu/L) S(u)^T .                       \tag{5}
$$
Here $K$ again means the centered spinor matrix
of pole. We use the uniform tree mass at the
fine end and the two gauge derivatives of
the **actual** four-box column at the flat
point. The smearing is spin blind and real,
so $C^{-1}$ commutes through it. Formula
(5) follows for every ket from
[chain (2)](overlap_occupied_chain_dec24.md),
blob **c9c0d637e7553f0a75746d932f12cff6a0d4211e**,
and [integrand §1](overlap_occupied_integrand_dec24.md).
The scalar in the quotient is unchanged by
the column and the wave. As in gauge §1,
averaging (5) through second order in the
gauge fields gives the same change as the
ratio of the averaged coefficients. This
uses the vanishing first variation of the
empty coefficient. Include $W_{j+1}$ and
$\mu\sum_u V_{j+1}^u/L$ at first correction
order at zero field, and set $z=\zeta_j$ at
this same order. Products of a correction
with another correction or a gauge variation
are outside this first-order identity.
Equivalently use a formal parameter for the
gauge amplitude and give all these corrections
its square, working through degree two.

The replacement of $u$ by $u'$ in (5) is
allowed **up to external rotations**. In link
coordinates make the site gauge of (4) on
$u'$ with the same infinitesimal amplitude
and the sign giving $d_f(\phi-\psi)$. Its
linear term is $u$. The mean of its quadratic
difference from $u$ is zero at every link by
global color covariance of all the joint
maps and laws. This suffices since the
difference multiplies only the flat first
variation. In the transformed expression the
fine rotations cancel between $K$ and $S$,
leaving their root values at the two external
ends. This is gauge covariance of the tree
pair, the compression and the smearing on
an identity neighborhood. It can be applied
before any Fourier restriction on the
resulting quadratic products. The restriction
was on the input linear fluctuations only.
We show that all terms involving variation of
an external column, including its root rotation,
have zero scalar test. Use $p=t e_0$ on output
and first keep the cut fixed. The flat column
uses the aliases $p_l=(p+2\pi l)/L$ of
[ends (1)](overlap_occupied_ends_dec24.md),
with scalar principal weight of squared modulus
$L^{-1} h_L(p/L)^8$. Each nonprincipal momentum
is separated from the pole as $t\to0$. After
one fluctuation entering an external column,
the neighboring inner momentum has its third
cell coordinate at distance at least $\rho$
from zero. Thus it too is separated from the
pole.

* One second-order column and one flat column
  leave at most one external free propagator.
  Two linear columns with a free propagator
  use only the separated inner momentum.
* One linear column and one variation of $K$
  use the first-order formula of gauge §1.
  When its output argument is the separated
  momentum, $M_0^{-1}$ there is regular, and
  only the right external $K_0$ can have a
  pole. When the input argument is separated
  and the output is principal, use
  $M_0^{-1}=K_0 N_0^{-1}$ on the left. Again
  only one external propagator remains.

The remaining factors and their mass derivatives
are continuous at $p=0$ by the fixed cut and
the bounds of gauge §2. Thus (5) of pole
applies in fine units. More explicitly, for
a principal change $\delta K(p/L,\mu/L)$
with prefactor $1/L$, the mass term of
(4) of pole has factor $t^2/L^2$ and its
other term has factor $t/L$. These give
exactly the fine test at $t/L$. The same
argument for (5) of pole absorbs any fixed
extra scalar into its coefficients. For
the unchanged external columns the extra
factor $h_L(p/L)^8$ tends to one and the
nonprincipal aliases have zero test. For
the latter statement with a gauge correction
on an internal line, a shifted momentum has
third cell coordinate away from zero, and
for a local four-slot correction the internal
momentum integral has the bound of pole §3.
The change linear in $\zeta_j$ has zero
test by pole §2, since the tree transfer
at flat field gives precisely $K_0$ of the
next level through both mass degrees.

All these comparisons take the auxiliary
period limit before the external soft limit.
At fixed cut the possibly mixed aliases in
an external variation are a finite list.
Every remaining integral has the gap just
described or the local bound of pole §3.
Riemann sums converge also with the slab
edges, which have measure zero. Allowed
thermal momenta tending to any fixed
sufficiently small $t>0$ give these same
limits. We obtain for (5) the total test
$$
        P_{j+1}^{\rm loc}
              +\beta_{j+1}^{-1}J_{j+1}^{\rm fold}(d),              \tag{6}
$$
where the superscript uses
$\operatorname{dist}(L k_3,2\pi\mathbb Z)>Ld$.
The extra slabs removed from the native
$|k_3|>d$ are separated from zero at fixed
$L$ and have total width bounded by $C_L d$
as $d\downarrow0$. By gauge (2),
$$
       |J_{j+1}^{\rm fold}(d)-J_{j+1}(d)|\le C_L d
                         \quad\text{for sufficiently small }d.     \tag{7}
$$

## 3. Evaluating in the two conditional blocks

Now use (3) in the same joint calculation.
A mixed $B,Z$ term has zero expectation.
For $u=A_{\rm tr}B$ restore the quadratic
stationary term. At this order it contributes
only its mean to the first variation, and
the mean of each such Lie algebra coordinate
vanishes by color invariance. The stationary
graph and the mass transfer through two gauge
derivatives are exactly those of the output
tree by [stationary (1)](overlap_occupied_stationary_dec24.md)
and [tree §1](overlap_window_tree_dec25.md).
Thus the first block contributes
$\beta_{j+1}^{-1}J_j(\rho)$. The unit covariance
scale here has the **incoming** coefficient.

For $B=0$ first extend the $Z$ covariance
to the full fixed-output covariance and
denote by $e_j(\rho)$ the difference of the
scalar test for the restricted block minus
that for the full block, in unit covariance.
With the full covariance take the logarithm
in the excitation algebra before applying
the physical bra. The two positive-degree
fluctuation terms are loop (2), by expansion
of the common undressed wedge and its
two open mass slots. In this centered
Gaussian calculation there is no cubic
term. Loop §2 showed that its possible
constant contribution in the full conditional
integration is zero as well. The local
incoming corrections and wave contribute
the other terms of loop (3). In particular
the cross contraction of $W_{j+1}$ with
the incoming tree mass is included. Before
normalizing the mass the flat output logarithm
therefore has positive degree
$$
  \mu\sum_{\substack{o\\\mathrm{sites}}} F_j^o(0)
       +W_j+\mu\sum_{\substack{o\\\mathrm{sites}}}
                        (V_j^o+\alpha_j F_j^o(0)).
$$
Terms are through the indicated two formal
orders. Field-independent line changes cancel
in the quotient. The unnormalized mass change
has test $\alpha_j$ by pole (3)–(4).
Thus the same total as in (6) is
$$
    P_j^{\rm loc}+\alpha_j+
             \beta_{j+1}^{-1}\{J_j(\rho)+e_j(\rho)\}.               \tag{8}
$$

## 4. Removing the restriction on the conditional block

A sharp cut of a gapped inverse need not keep
its exponential position bounds. To justify
$e_j(\rho)\to0$, compute this difference
**before** the conditional average. At coarse
identity the output of the tree transfer with
one mass parameter is a quadratic excitation
exponential times a scalar for every fine
argument in the identity chart. This follows
from rectangular (5)–(7), since the open
pair is additive. Its first two Taylor kernels
in the fine slice are exponentially summed in
cell units by tree and stationary. The free
graph and tree mass at zero argument are the
coarse ones. Apply the annihilator construction
of pole §1 to this output ket, with the slice
variables as independent arguments. It gives
exactly (2) of gauge with $q=p+k$, now for
**coarse** cell momentum $k$, and with
$C_{\rm id}(0)$ on the finitely many internal
link labels per cell. The coefficient scalar
drops out by the same color and quotient
argument as in gauge §1.

This covariance has bounded symbol on the
whole cube by the slice gap. For the difference
of restrictions the integration is over
$|k_3|\le\rho$. The two derivative integrands
of gauge (2) at $p=0$ have bound
$$
                        C_L(1+|k|^{-2}).
$$
Indeed there is just one internal $M_0^{-1}$,
with at most one derivative, by gauge (4).
For nearby external momentum the same inequality
holds with $|p+k|$ in the singular term, using
periodic distance. Its integral over a ball of
radius $r$ about the pole costs $C_L r^2$.
Consequently the integrals and their first
derivatives are continuous there. One may
first exclude a ball about the pole, then
let its radius tend to zero, using the
fundamental theorem of calculus on lines
for almost every internal momentum and
the uniform integral bound. At finite
period $p+k$ is a thermal mode. The same
shell count as in pole §3 gives the period
limit. The zero of the unmarked inverse
variation follows from chirality and pair
flips. In detail the slice choice can be
changed by the argument of loop §2 also
after the restriction since linear changes
between translated trees preserve the cell
characters. Flip both tree and links, then
restore the tree, or average those choices.
Thus the flip argument is valid for this
block separately. No choice of a temporal
periodic physical denominator is involved.

It follows from (4) of pole that
$$
    |e_j(\rho)|\le C_L
       \int_{|k_3|\le\rho}(1+|k|^{-2})\,d^4 k
                    \le C'_L \rho .                                \tag{9}
$$
For the last bound integrate the other three
coordinates first, using their squared radius
as a lower bound on $|k|^2$. In particular the
omitted modes cause no residual term from
closing a four-slot fluctuation at zero gauge
momentum. This estimate used the full
conditional quotient before any such closure.

Equating (6) and (8), then using (7) and (9),
proves the existence of the limit and (1).
Only a single-step limit has been taken.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
