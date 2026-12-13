# A positive vacuum at fixed first coarse links near every flat connection

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14, C15 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **160addf3f62372f35f9bef81ad3b6382faa6ed7f**.

## 1. Prescribed data, including temporal resonance

Take $N=32b$, $b=3^i\ge3$, $V=N^4$ and the original
adjoint half overlap $D$ at zero mass. Keep periodic
gauge and spatial spin links, antiperiodic spin in time,
the positive Majorana exponent, $\operatorname{Pf}(C)=1$
and the [original collar §1](gauge_weight.md)
**b48862a87ad76d1e70707bb647f582671a73238f**.
Use the [first coarse gauge map §1](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**
and [its original frames §§1–2](../joint65_20261211/whole_coarse_haar_covariance_20261212.md)
**811434d856895a272c14a55992e59a220797a380**.
At fixed first products $C(X,\mu)$ and tree frames $y$
(the symbol $y$ includes both), use Haar integration
over all $240V/81$ hard links. Let $z_j(y)$ be the
integral with the original gauge weight of
$p_{2j}=[m^{2j}]\operatorname{Pf}(C[D+m(1-D)])$,
$0\le j\le3V$, as in [the fourth response §1](overlap_fourth_response_dec13.md)
**4f7fa838ded65a7e19e92a4ebf1567b3e84b1313**.
Here $C$ without arguments denotes the charge form.

For some absolute $\epsilon,c>0$, suppose
$C(X,\mu)$ is within $\epsilon/N$ of a flat fundamental
coarse connection in **maximum link chord**. Flat means
all coarse plaquettes are identity, with arbitrary
commuting holonomies. For all sufficiently large $N$,
every such prescription and every frame list, the
remaining hard links have an open set on which

$$
  \boxed{\displaystyle
     \sigma_{\min}(D)\ge c/N,\qquad
          \max_{f\ \mathrm{faces}}|1-U_f|\le C_*/N .}               \tag{1}
$$

In particular this includes the flat holonomy canceling
the antiperiodic sign on the charged colors. Uniformly
for $\beta/\log N$ in a compact positive interval,

$$
 \boxed{\displaystyle
       z_0(y)>0,\qquad
       \frac{z_j(y)}{z_0(y)}
         \le \exp\!\left(\frac{80}{9}V\log N+C V\right).}            \tag{2}
$$

The constant $C$ in bounds denotes a positive numerical
constant. The estimate allows an extensive loss. It is
a statement about the entire original physical integral
on each indicated fiber.

## 2. A variation missing every constrained temporal edge

First take an exactly flat list. Its four fundamental
holonomies commute since adjacent steps interchange on
each plaquette. Simultaneously diagonalize at one root,
then choose commuting diagonal $N$th roots. The constant
fine links given by these roots have three-link products
coarse gauge equivalent to the list. Indeed transport
between roots on the universal cover using the two
flat fields, taking their relative frames. The equality
of the based holonomies makes those frames periodic.
It suffices to construct a completion in the constant
gauge and transform back.

Write the temporal holonomy as
$\operatorname{diag}(e^{i\phi},e^{-i\phi})$. In a
charged adjoint color the temporal momenta have the
shift $\pm 2\phi/N$ besides the thermal shift.
The neutral color has only the thermal shift.
Fix a small constant $a>0$, say $a=1/10$.
Let $\chi(x)$ be zero when all three spatial coordinates
are multiples of three and one elsewhere. Its mean
is $\bar\chi=26/27$. Multiply every temporal link
on the right by

$$
  \operatorname{diag}\left(
     e^{i b_0\chi(x)/(2N)},e^{-i b_0\chi(x)/(2N)}
                    \right),\qquad b_0\in\{0,a\}.
$$

All temporal three-link paths whose roots are on
the coarse grid are unchanged. Spatial products are
unchanged as well. Choose $b_0$ so the distance of
$\pi+2\phi+b_0\bar\chi$ to $2\pi\mathbb Z$ is at
least $a\bar\chi/2$. One of the two choices works
by the triangle inequality on the circle. The other
charged color has the same distance. This proves a
free temporal momentum distance of at least
$a\bar\chi/(2N)$ for the constant field with
$\chi$ replaced by its mean. Its products need not
agree with the prescription. We use it only in the
following matrix comparison.

## 3. Low compression and the loss from the other momenta

Denote the half overlap at the constant mean field
by $D_*$ and at the actual pattern by $D'$. By
[the free symbol §1](free_anchor.md)
**a6630ce6ec7a0ac0f3a639699374b2165152c787**,
on each adjoint color use momentum $p$ shifted by
its constant phases. The squared Wilson kernel is
at least one. The overlap singular value is at least
$c_0|p|$ in the principal cube. Indeed on the
negative Wilson-numerator region its square is at least
$\sum_{\mu\ \mathrm{axes}}(1-\cos p_\mu)/2$,
and elsewhere at least $1/2$. Thus $D_*$ has gap
at least $c_0 a\bar\chi/(2N)$ on all colors, uniformly
in the original spatial holonomies.

Let $\Pi$ be the orthogonal projection onto these
color-momentum slots with $|p|\le1/4$, keeping the full
spin. We have

$$
        \|D'-D_*\|\le C/N,\qquad
        \|\Pi(D'-D_*)\Pi\|\le C/N^2 .                               \tag{3}
$$

Indeed the links are perturbed by the centered phase
$b_0(\chi-\bar\chi)/N$ on the two charged colors with
opposite signs and by zero on the neutral color.
The Wilson change has norm at most $C/N$. Its linear
part has zero compression by $\Pi$. The pattern is
period three in space with mean zero, so every nonzero
Fourier displacement changes some spatial momentum
by $2\pi/3$ modulo $2\pi$. It preserves the color,
and two momenta in the small ball cannot have this
difference. Both orientations of the temporal hop
have the same exclusion. The exponential remainder
has operator norm at most $C/N^2$ by unitarity.
Use the [November sign and half-overlap formulas](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86**.
The two spectral contours can be fixed around
$[1,7]$ and $[-7,-1]$ at distance $1/4$ from them.
The constant resolvent commutes with $\Pi$. Thus
the resolvent identity through one insertion preserves
the zero linear compression, while two insertions
cost $C/N^2$ by the uniform contour gap. Chirality
commutes with $\Pi$. This proves (3).

The high block of $D'$ has inverse norm at most
$8/c_0$ eventually by the high gap and (3).
Both off-diagonal blocks cost $C/N$. The Schur
complement on $\Pi$ therefore differs from the low
block of $D_*$ by at most $C/N^2$. It has gap at
least $c_0 a\bar\chi/(4N)$ for large $N$. Block
elimination now gives $\|(D')^{-1}\|\le C N$,
including the case of an empty low block. This step
uses an auxiliary compression only to estimate the
full original operator. The pattern has all face
chords at most $C/N$ by comparison to the constant
flat field.

## 4. Fixed products, prescribed frames and the full integral

Rotate the constructed field back by any extension
of the coarse transformation to fine sites, and then
put it in the prescribed fine frames by root-fixed
rotations. These operations preserve all gaps and
face chords. For a changed coarse link within
$\epsilon/N$ of the flat one, change only the last
link of its straight word by solving the actual
product equation. These solved links are distinct
and outside the internal tree, and the first two
links of each word are internal tree edges. The
maximum fine chord change is at most $\epsilon/N$.
Every other hard link may vary independently in a
ball of radius $\epsilon/N$ while keeping the same
coarse data and frames. In tree gauge these are
ordinary link balls. The restoration of the prescribed
frames multiplies both ends by fixed unitaries.

The resulting Wilson perturbation has norm at most
$8\epsilon/N$ and each plaquette changes by at most
$4\epsilon/N$. By the same contour identity the
overlap changes by at most $C\epsilon/N$. Choose the
absolute $\epsilon$ sufficiently small to retain
half the preceding gap. This proves (1).

We give the vacuum cost without a factor $N^{-6V}$.
After the common gauge change the full matrices on
these balls are within $C/N$ of $D_*$ in norm.
For $s\ge c/N$ their singular count through $s$
is at most the free count through $s+C/N$, bounded
by $C' V s^4$. Indeed each of the shifted grids
has at most $C(1+Ns)^4$ momenta there. The count
below $c/N$ is zero by (1). Since $D$ is a
contraction, integration of the count against
$ds/s$ to one yields $\log p_0\ge-C V$ by the
positive orientation and the square root of the
determinant.

For $6V$ faces the gauge density is at most
$[e^\beta w(1)]^{6V}$ everywhere by Cauchy–Schwarz
in the collar convolution. On our balls it is at
least this quantity times $e^{-C V}$ by continuity
of $w$ at identity, $w(1)>0$, and
$\beta/N^2\to0$. Each independent hard Haar ball
has volume at least $c' N^{-3}$ by integrating the
squared sine density in its angle. Hence

$$
 z_0(y)\ge[e^\beta w(1)]^{6V}
                  e^{-C V} N^{-3\cdot240 V/81}.
$$

Every $p_{2j}$ lies in $[0,1]$ by the nonnegative
coefficient law and its sum one. Integration over
the full fiber gives (2).

In particular the unnormalized first conditional
variance from the fourth response, integrated over
these $y$ or over any measurable subset, extends
real analytically near mass zero for its bounded
analytic probes. In fact for $|m|\le
\exp[-(40/9)V\log N-C'V]$, increasing $C'$ if
necessary, $\sum_{j\ge1\ \mathrm{marks}} |m|^{2j}z_j$
is at most $z_0/2$ by (2). The same bound applies
after integration. Use the square completion with
the conjugate probe evaluated at $\bar m$ before
conjugating to obtain the extension by dominated
integration. The fourth-order inverse-weight integral
on this set is finite. This does not control its
complement or imply density of this set in the
interacting law.

[Finite checks](check_overlap_flat_first_dec13.py)
test resonant phases, the constrained links, Fourier
exclusion, the second-order compression and the
integral powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
