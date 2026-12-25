# Mass minus kinetic response on the occupied line

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D01.2 and C14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [loop (1)–(4)](overlap_window_loop_dec25.md)
and [match (1)](overlap_window_match_dec25.md)
through **d2da808311487a651472cdf5e175b4316ab06600**.
We need a scalar test of the linear corrections
that telescopes under the rectangular operation.
All calculations below are identities of Taylor
coefficients. They use the plus bra **after**
computing the full coefficients, including those
with four excitations.

## 1. Free and stationary equations

At a fixed level take the tree ket with its
stationary graph, and add to its excitation
exponent the sum of $\mu F_j^o$ over all sites
with $\mu^2=0$. Include its prescribed gauge
jets through order two. For the centered source
write $K C^{-1}$ for the matrix of the two
$X$ slots divided by the empty coefficient,
in **source order**. Use $C=-J_{\rm spin}\Gamma$
of [words (1)–(4)](overlap_occupied_words_dec24.md),
blob **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
These Taylor quotients can first be taken on
auxiliary antiperiodic time meshes with the
cover kernels periodized. At the flat point the
plus compression is invertible there by
[screening (1)](overlap_occupied_screening_dec24.md),
blob **31a8c82d9ff8e6e20d903d7e37b856edc8a633ee**.
Only flat free inverses enter their Taylor
coefficients. We give the bounds for passing
to continuous momenta below.

Let $H$ be the reference occupied projection.
In the original creator and removal columns,
$$
       Y=(1-H)a+H J_{\rm spin}a^\dagger
$$
annihilates $\Psi_H$. Indeed an empty removal
or a filled creation kills that wedge, using
$H J_{\rm spin}=J_{\rm spin}\overline H$.
The entries of $Y$ anticommute and
$\{Y_i,Y_l^\dagger\}=\delta_{il}$ on the
orthonormal site slots. Their adjoints span
the excitation letters. Write $G$ here for
the entire **quadratic** excitation exponent
of this tree ket. The conjugated annihilators
are $Y-[Y,G]$, since the first commutator
is a linear combination of excitation letters.
Write their negatives as
$$
             -Y+[Y,G]=M X+N C^{-1}X^\dagger .                       \tag{1}
$$
The matrices $M,N$ here refer only to these
two coefficient blocks. In the absence of
$G$, words (1) gives
$$
  A=(1-H)P_-+HP_+,\qquad M=-A,\qquad N=1-A .
$$
Thus (1) uses the full band without a global
choice of basis in that band. Multiplication
by an earlier $X$ and pairing with the plus
bra gives
$$
             K C^{-1}M^T+(N C^{-1})^T=0,\qquad M K=N .             \tag{2}
$$
For the first equation use $X_i\Omega_+=0$
or equivalently $\langle\Omega_+|X_i^\dagger=0$.
This corrects the adjoint on the ket in the
sentence following (1) of words. The plus
creations see filled slots and the minus removals
see empty slots. In the mixed block of words §2,
$X_1^\dagger|12\rangle=-|1\rangle$ while
$X_1|12\rangle=0$. The second equation uses
skewness of $K C^{-1}$. This derivation
applies to every Taylor coefficient of the
quadratic ket. A scalar multiple of the ket
cancels from (2).

At flat links and $\mu=0$ the graph vanishes.
By [bands (2)–(5)](overlap_occupied_bands_dec24.md),
blob **f7332454fb005e30cec2a97a8cb97eaced2631b5**,
$A=D_H^\dagger$ with $D_H=P_+H+P_-(1-H)$.
Equation (2) gives $K=1-(D_H^\dagger)^{-1}
=D_H^{-1}-1$ away from zero. In this section
a subscript $0$ on a matrix denotes zero gauge
argument, retaining $\mu$ unless specified.
For momentum $p$ close to zero, $N_0$ is
invertible since $N_0(0,0)=1$. Write
$\mathcal D=N_0^{-1} M_0$ there. Then
$$
 \begin{aligned}
  \mathcal D(p,0)&=\tfrac{\mathrm i}2\slashed p+O(|p|^2),
     &\partial_\mu\mathcal D(p,0)&=1+O(|p|),\\
  K_0(p,0)&=-2\mathrm i\slashed p/|p|^2+O(1),
     &\partial_\mu K_0(p,0)&=4/|p|^2+O(|p|^{-1}).                   \tag{3}
 \end{aligned}
$$
Here $\partial_\mu$ differentiates the scalar
mass variable in (1)–(3), and $\slashed p$
uses the lattice Clifford matrices of bands.
For the first slope apply bands (4) with
$M_{\rm width}\theta_{M_{\rm width}}=1$.
To check the second, at zero momentum the
reference fills minus. The uniform mass
excitation there has exactly the two signed
coordinates of $-X^T C X/2$ by tree §2.
Conjugation of the annihilator by
$e^{-\mu X^T C X/2}$ on the left and its
inverse on the right leaves $X$ unchanged and
sends $X^\dagger$ to $X^\dagger+\mu C X$.
Consequently $M$ becomes $M+\mu N$, and
$\partial_\mu\mathcal D(0,0)=1$.
The second line follows by inversion and
$-\mathcal D^{-1}(\partial_\mu\mathcal D)
 \mathcal D^{-1}$.

For precision the commutator is
$[X_i^\dagger,-X^T C X/2]=-(CX)_i$.
This fixes the mass sign independently of the
choice of coordinates on the filled space.
All error bounds in (3) are inequalities in
operator norm with constants independent of
level, depth and period at fixed $L$, also
after one momentum derivative losing one
power of $|p|$. This follows from the bounded
jets in tree, the common analytic strip and
the inverse derivative rule. On the rest of
the momentum cube only $M_0^{-1}$ is needed,
uniformly bounded with each fixed derivative
by the compression estimate of screening §2,
or the singular values of $D_H$. In particular
no inverse of $K_0$ at a doubler is used.
## 2. A scalar linear test

For a first variation $\delta K$ around (3),
including its mass derivative, put
$$
                  R=-\mathcal D\,\delta K\,\mathcal D
$$
at small nonzero momentum. We use variations for
which $R$ extends differentiably in momentum at
$\mu=0$, with $R(0,0)=0$ and continuous mass
derivative there. The scalar linear test is
$$
 \begin{aligned}
 \mathcal P(\delta K)
   &=\frac1{12}\operatorname{Tr}
       \left(\partial_\mu R(0,0)
                      +2\mathrm i\gamma_0\partial_{p_0} R(0,0)\right)\\
   &=\lim_{t\downarrow0}\frac1{12}\operatorname{Tr}
       \left(\frac{t^2}4\,\partial_\mu\delta K(t e_0,0)
                     -\frac{\mathrm i t}2\gamma_0\delta K(t e_0,0)
       \right).                                                    \tag{4}
 \end{aligned}
$$
The trace is over four spins and three colors.
For the equality use $\delta K=-K_0 R K_0$.
In the first term on the second line the
derivative of $R$ gives $\operatorname{Tr}
\partial_\mu R(0,0)$ before the divisor,
and the two derivatives of the ends give
$4\mathrm i\operatorname{Tr}\gamma_0\partial_{p_0}R(0,0)$.
The last term on that line subtracts
$2\mathrm i\operatorname{Tr}\gamma_0\partial_{p_0}R(0,0)$.
This test subtracts the fractional kinetic
change from the mass change even if the other
kinetic directions have not been matched.
In particular adding $\alpha\mu$ times
the tree mass insertion gives $\alpha$ by
(3). A wave derivative gives zero since
it multiplies all of $K_0$ by one scalar,
also at first mass order.

More generally, any change of the form
$$
             U K_0+ K_0 V + B                                       \tag{5}
$$
has zero test when the three matrix coefficients
and their mass derivatives are bounded and
continuous at zero. This assertion concerns
the second line of (4). The two terms with
one pole have the same two limiting traces
by cyclicity, and a derivative landing on an
external coefficient costs at most $C/t$
before the factor $t^2$. This also proves
the assertion for a sum of such terms.
A separate zero-momentum kinetic fit of a
gauge-dependent source column is unnecessary.

## 3. Local perturbations including four slots

Apply (4) to the change of the centered
two-source function caused by adding
$\xi(W_j+\mu\sum_o V_j^o)$ to the exponent
at identity. Use $\xi^2=0$ and retain the
full $\xi\mu$ coefficient. Denote the resulting
real scalar by $P_j^{\rm loc}$. Then
$$
         P_N^{\rm loc}=0,\qquad |P_j^{\rm loc}|\le C_L/x_j .        \tag{6}
$$
Here and in the gauge calculation one may
take the real part of both sides of (4).
It preserves all comparisons below.

To prove (6), first compute normalized contractions
in the tree ket with parameter $\mu$. Each
letter is a linear combination of $X$ and
$X^\dagger$. For a leftmost $X^\dagger$ the
bra gives zero. Use (1)–(2) for a leftmost $X$,
moving the annihilator on the ket through the
later letters. This produces exactly the signed
pairing rule by induction, since anticommutators
are scalars and $M_0$ is invertible on the
auxiliary mesh. Equivalently first move all
$X^\dagger$ to the left by anticommutation and
use (2) on the remaining $X$'s. In particular
every two-letter expectation is a sum of a
regular anticommutator term and a single
$K_0 C^{-1}$ with regular end matrices.

Differentiate the quotient defining $K$.
Pairings with the two external $X$'s joined
to each other cancel against the denominator.
Each surviving pairing joins both external
legs to distinct slots of the perturbation.
For the first leg its contraction has the
form $K_0(p)U(p)+V(p)$ with smooth factors
from the free projections and fixed matrices.
The second leg, in source slots, has the same
form at $-p$ transposed. To convert back to
$K$ multiply on the right by $C$, using
$K_0(-p)^T C=C K_0(p)$ from skewness.
Thus multiplication by $\mathcal D$ on
both sides removes the two possible external
poles exactly. In a four-slot perturbation
one more pair remains. Its momentum $k$
is integrated over the zone with measure
$d^4k/(2\pi)^4$ by translation invariance,
including the common translate sum in $V_j^o$.
Its cost is at most $C_L(1+|k|^{-1})$ at
zero mass and $C_L(1+|k|^{-2})$ for a mass
derivative. The external momentum derivative
can act entirely on the regular kernels since
the internal slots have momenta $k,-k$.
All their required moments are bounded by
loop (4), hence each resulting derivative
of $R$ here costs $C_L/x_j$. This calculation
includes the pairings to $F_j$ arising on
differentiating the normalized tree contractions.

For the zero of $R$ at $\mu=0$, the two-point
function is off diagonal in chirality by the
charge rule, and so is its product with the
two free inverses. At zero momentum the two
off-diagonal spin blocks transform as vectors.
Pair flips force both to vanish by lifts (1).
The same criterion applies if a momentum cut
retains all pair flips. In the auxiliary period
limit the internal sum near zero is uniformly
integrable. A shell of radius $r$ containing
a thermal momentum has at most $C(nr)^4$
points because $r\ge c/n$ on that mesh of
side $n$. The shell sum of $|k|^{-2}$ after
volume division is at most $C r^2$. Away
from zero use the ordinary Riemann sums and
the moment bounds. Thus the argument takes
the auxiliary period limit first, then $t$
to zero. This proves (6) without a volume
factor from a disconnected line.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
