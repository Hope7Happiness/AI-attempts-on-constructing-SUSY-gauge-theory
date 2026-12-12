# The ordered Wilson slice limit from the electric and magnetic energies

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **4e13758411b0e111875feb77b2c05c567aabdb09**.
[All periods](wilson_all_periods_dec12.md) **4d01fefe00c6e817c8ac07ce44c0dd16299f33eb**.
[Fock limit](wilson_fock_limit_dec12.md) **3f24e26da76991bd1818cde603e038a43570ddd8**.

## 1. Ordered moments

Use [the full thermal measure on every period](wilson_all_periods_dec12.md)
with $N\ge36$, $4\le\beta=4/g^2\le B_0\log N$,
$\beta\to\infty$, $m\in J\Subset(-1,\infty)$. For the spatial
weight $B=vF$, the physical eigenvalues $\tau_i$ and vectors
$Y_i$ of [mixed moments, §1](wilson_mixed_moments_dec12.md),
write the normalized reading of a spatial operator $W$ as

$$
 \Phi(W)=\frac1{Z_1}\sum_{i\ \mathrm{states}}\tau_i^{N-1}
                      \langle Y_i,B W Y_i\rangle,\qquad
 W^\sharp=B^{-1}W^\dagger B,\qquad
 \mathcal I(W)=\Phi(W^\sharp W).
$$

The inner product includes spatial Haar and all Fock components.
There is no intermediate Gauss restriction. Use a fixed finite
spatial patch with paths to a common site. Use the following
three kinds of rows, keeping the written order.

* For each oriented spatial face use $x_f=\sqrt\beta\,\boldsymbol q_f$
  for $U_f=q_{0,f}1-i\boldsymbol q_f\cdot\boldsymbol\sigma$ with
  Pauli matrices $\boldsymbol\sigma$, transported to the common site.
* On spatial bond $e$ write $d_{e,j}$ for the derivative by
  left multiplication with generator $-i\sigma_j/2$ divided by
  $\sqrt\beta$. Use the corrected derivative
  $p_{e,j}=d_{e,j}+(d_{e,j}\log v)/2$ before transport. The
  parentheses denote a multiplication coefficient. Transport
  the three components at the bond origin to the common site,
  placing the real adjoint rotation **on the left**. Below $p$
  in a word means this transported derivative.
* Use any site annihilation or creation component $c,c^\dagger$
  of the canonical Fock space, in the same transported color frame.

All assertions allow finitely many patches with separate common
sites if their mutual periodic spatial distances tend to infinity.
All paths and all displacements within a patch have fixed length
bounds. For the limiting formula write $C$ for the real linear
**spatial curl** on the unit infinite lattice: its row is the
signed boundary of the oriented face. Use the Euclidean bond
and face metrics. On bonds put
$X=C^\dagger C$ and $H=[X(X+4)]^{1/2}$. The inverse in
$CH^{-1}C^\dagger$ acts on the nonzero spectral space only,
with the full product bounded as calculated below.

For any such ordered product $W$ the following prescription
has error tending to zero **uniformly** on the indicated mass
interval. Use all pairings of the $x,p$ rows with the following
ordered contractions within a patch, per matching color:

$$
 \boxed{
 \begin{array}{c|cc}
       &x&p\\ \hline
 x & C H^{-1}C^\dagger & -C/4\\
 p & C^\dagger/4 & -H/16
 \end{array}}                                                        \tag{1}
$$

Read the matrix at the displayed locations, earlier factor first.
Different colors and different patches have zero contraction.
Multiply by the expectation of the remaining ordered fermions
in the free thermal trace at the same $N,m$, with all transports
set to identity. Equivalently use separate free fermion traces
for the patches with the permutation sign for collecting their
rows. The empty product has value one, and an unpaired row gives
zero. In particular the two orders of a derivative and a face
are different.

## 2. Local frames and the second moments

Write $o(1)$ below for errors tending to zero in the stated
limit. For every fixed word, $\mathcal I(W)$ and
$\mathcal I(W^\sharp)$ are bounded by [mixed moments
(7)–(10)](wilson_mixed_moments_dec12.md) and [all periods
§2](wilson_all_periods_dec12.md). Consequently

$$
 |\Phi(RW)|\le\mathcal I(R^\sharp)^{1/2}\mathcal I(W)^{1/2},
 \qquad |\Phi(WR)|\le\mathcal I(W^\sharp)^{1/2}\mathcal I(R)^{1/2}.  \tag{2}
$$

Here and below the operations on smooth vectors and the
integration by parts are justified by the fixed-cutoff
convolution smoothing in the mixed moment proof.

For internal calculations take the local tree starting at the
common site of a fixed enlarged patch. In its frame every fixed
link differs from identity by at most a fixed sum of face chords,
by sorting the path of its loop. This holds in a lifted box also
across a spatial seam. Each chord is at most a constant times
$\beta^{-1/2}$ in each fixed spatial $L^r$ norm by [all periods
(1)](wilson_all_periods_dec12.md). Two path conventions differ
by such loops. More precisely a coefficient vanishing at the
flat connection in the tree frame and polynomial in a fixed
number of transported unscaled links is bounded by
$C\beta^{-1/2} M$, where $M^2=1+\beta\sum_{f\ \mathrm{box}} E_f$
for the fundamental deficits $E_f=1-q_{0,f}$. Every positive
number of scaled derivatives of an unscaled link product also
gives a factor $\beta^{-1/2}$. Thus these errors tend to zero
in $\mathcal I^{1/2}$ inside any fixed word, by moving derivatives
to the right and using [mixed moments (2), (7)](wilson_mixed_moments_dec12.md).
One may use the same argument with extra powers of $M$, or with
the scalar face remainder
$\sqrt\beta(q_{0,f}-1)=-\sqrt\beta E_f$:
its size is at most $M^2/\sqrt\beta$, its first derivative
at most $C M/\sqrt\beta$, and higher derivatives at most
$C/\sqrt\beta$. All frame comparisons here are **after**
differentiation in the original variables. A derivative of
a transporting path is counted by the product rule.

Let $U=C^\dagger x$ in the common frame. For the derivative
rotated by that path, denoted here by $\bar d_{e,j}$, put
$\alpha_{e,j}=\bar d_{e,j}\log v$. Then, with $j,k$ orthonormal
color labels,

$$
 \begin{aligned}
 [p_{e,j},x_{f,k}]&=\tfrac12 C_{fe}\delta_{jk}+o(1),&
 \alpha_{e,j}&=-\tfrac12 U_{e,j}+o(1),\\
 [p_{e,j},p_{e',k}]&=o(1),&
 [p_{e,j},c]&=o(1),\qquad [p_{e,j},c^\dagger]=o(1).
 \end{aligned}                                                       \tag{3}
$$

The errors hold inside any fixed word as above. Indeed differentiating
a forward link at identity inserts $-i\sigma_j/2$ and a reversed
one its negative. For a face cyclically based at the hit,
differentiating its scalar quaternion part by this generator
gives minus half the corresponding imaginary coordinate, with
the boundary orientation sign. Multiplying by $\sqrt\beta$
gives the second formula with transported incident faces.
The untransported $p$ are $v^{-1/2}d v^{1/2}$. Their commutators
are zero or $\pm\beta^{-1/2}$ times one such derivative. Derivatives
of the adjoint rotations give the remaining errors. Between
separated patches commutators vanish eventually.

In particular $\Phi(x_{f,j}x_{f',k})$ has limit
$\delta_{jk}(CH^{-1}C^\dagger)_{ff'}$. To see this, use color
rotation at the common site and polarize [all periods (2)](wilson_all_periods_dec12.md).
For spatial momentum $k$ put $z_j=e^{ik_j}-1$ and
$a=|z|^2$. The spatial symbol of $C$ is exterior multiplication
by $z$, so $X=a\,1-zz^\dagger$. The spacetime curl projection
has spatial-face block $CC^\dagger/(a+2-2\cos t)$ at temporal
momentum $t$, with zero at zero momentum. This follows by taking
the curl times its adjoint and dividing by the full squared
difference symbol. The bounded Fourier sum tends to its integral,
since the only possible discontinuity is at the origin. For $a>0$,

$$
 \int_{-\pi}^{\pi}\frac{dt}{2\pi(a+2-2\cos t)}
       =\frac1{\sqrt{a(a+4)}}                                       \tag{4}
$$

by $u=\tan(t/2)$. This proves the claim. In particular the
eigenvalues of the face covariance are bounded by one.

## 3. The energy identity

First use a single unrotated $d=d_{e,j}$ with
$\alpha=d\log v$. Write $\rho=T^N/Z_1$ for the kinetic-centered
physical state, $T=K^{1/2}B K^{1/2}$. The $n=1$ identity of
[mixed moments, §4](wilson_mixed_moments_dec12.md) gives

$$
 \mathcal I(d)=\operatorname{Tr}\rho\,d^\dagger d
             +\tfrac12\Phi(B^{-1}(d^2 B)).
$$

For $p=d+\alpha/2$ the cross term from integration by parts
is $-\Phi((d\alpha)+\alpha B^{-1}(dB))/2$. Since
$B^{-1}(d^2B)=(d\alpha)+\alpha^2+2\alpha F^{-1}(dF)+F^{-1}(d^2F)$,

$$
 \mathcal I(p)=\operatorname{Tr}\rho\,d^\dagger d
                  +\tfrac14\Phi(\alpha^2)+o(1).                     \tag{5}
$$

In fact the two remaining terms are half the expectation of
$\alpha F^{-1}(dF)+F^{-1}(d^2F)$. The relative one- and
two-derivative bounds for $F$ in [mixed moments, §2](wilson_mixed_moments_dec12.md)
are $C_J/\sqrt\beta$ and $C_J/\beta$, and $\Phi(\alpha^2)$
is bounded. Likewise for a **transported** $p$,

$$
                         \mathcal I(p^\sharp+p)=O_J(\beta^{-1}).     \tag{6}
$$

The untransported remainder is $-F^{-1}(dF)$. The other terms
are scaled derivatives of the rotation coefficients. Equation
(5) can be summed over colors before or after transport since
the rotation is on the left and orthogonal at each field.

For a translation-invariant bond matrix write $\operatorname{tr}_s$
for the trace at a site over three bond directions, i.e. the
integral of the matrix trace against $d^3k/(2\pi)^3$. The
kinetic term per bond summed over colors is
$\mathbb E_Q[l(l+2)]/(4\beta)\to3/8$ by the Casimir and
[all periods (2)](wilson_all_periods_dec12.md). Also

$$
 \operatorname{tr}_s(X H^{-1})
 =2\int_{[-\pi,\pi]^4}\frac{a}{a+2-2\cos t}\,
                       \frac{d^3k\,dt}{(2\pi)^4}
 =\frac32 ,
$$

since the three spatial axes give three of four equal shares.
Summing (5) over the three outgoing bonds $e$ at one site
and three colors, using (3) and (4), gives

$$
 \lim\sum_{e,j\ \mathrm{bonds,\ colors}}\mathcal I(p_{e,j})
   =\frac98+\frac3{16}\operatorname{tr}_s(X^2 H^{-1})
   =\frac3{16}\operatorname{tr}_s H .                                \tag{7}
$$

This identity compares the two physical measurements of the
same signed theory. Separate upper bounds on them would not
give the equality.

## 4. Annihilation in the weighted norm

For a real polynomial $q$ form
$Z_q=q(X)C^\dagger x$. This uses a fixed finite neighborhood,
transported to the same common site. The coefficients are
those of the real lattice matrices, with no gauge derivative
on their entries. At each bond and color put $A_q=p+Z_q/4$.
In the cross term of $\mathcal I(A_q)$ one has

$$
 \Phi(p^\sharp Z_q+Z_q p)=-\Phi([p,Z_q])+o(1)
                         =-\tfrac12(q(X)X)_{ee}+o(1)
$$

by (2), (3), (6), taking matching components. The variance
of $Z_q$ follows from (4). Thus

$$
 \begin{aligned}
 \lim\sum_{e,j\ \mathrm{bonds,\ colors}}\mathcal I(A_{q,e,j})
 &=\frac3{16}\operatorname{tr}_s
        (H-2q(X)X+q(X)^2 X^2 H^{-1})\\
 &=\frac3{16}\operatorname{tr}_s\big((H-q(X)X)^2 H^{-1}\big).
 \end{aligned}                                                       \tag{8}
$$

All zero-eigenvalue terms in this expression are zero. Choose
polynomials $q_n$ within $1/n$ uniformly on $[0,12]$ of
$\sqrt{u(u+4)}/(u+1/n)$ as functions of $u$.
They exist by polynomial approximation on a compact interval.
For $u>0$, $u q_n(u)$ tends to $\sqrt{u(u+4)}$ and its
modulus is at most $\sqrt{u(u+4)}+u$. Dominated convergence
in (8) gives zero as $n\to\infty$. Positivity gives this
conclusion for each of the nine terms. For any fixed bond
one can translate the three-bond calculation and use any
fixed paths to its common site at each $n$.

We always take the thermal limit for each fixed polynomial
first. For a fixed word $W$, (2), (6) and (8) imply, for the
same bond and color throughout,

$$
 \begin{aligned}
 \Phi(W A_{q_n})&\longrightarrow 0,\qquad
 \Phi((-p+Z_{q_n}/4)W)\longrightarrow 0,\\
 2\Phi(p W)-\Phi([A_{q_n},W])&\longrightarrow 0,\qquad
 \tfrac12\Phi(Z_{q_n}W)-\Phi([A_{q_n},W])\longrightarrow 0 .
 \end{aligned}                                                       \tag{9}
$$

The arrows mean that the upper limit of the absolute error as
$\beta\to\infty$ tends to zero as $n\to\infty$. In particular
$W$ never needs bounds uniform in the range of $q_n$. For
example the second line follows by writing
$2p=A_{q_n}-(-p+Z_{q_n}/4)$ and commuting the first term to
the right.

## 5. Recovering the face and the complete ordering

Expand the commutator in (9) by the product rule. With the
bond and color labels understood, its only surviving
single-factor values at fixed $n$ are

$$
 [A_{q_n},x]\ \longmapsto\ C^\dagger/2,\qquad
 [A_{q_n},p]\ \longmapsto\ -q_n(X)X/8 .                               \tag{10}
$$

The first uses (3). The second is the commutator of $Z_{q_n}/4$
with $p$ and includes the factor $1/2$ from differentiating
one imaginary coordinate. These are the same-color matrices.
Only a bond in the same patch contributes. The finite entries
of $q_n(X)X$ tend to those of $H$ by the bounds following (8).
Consequently the first formula on the second line of (9)
gives the entire $p$ row in (1).

For $x$ take another polynomial $r$ and apply $C r(X)$ to
the last formula of (9), using only its finitely many bonds
at this stage. Put $r_b$ within $1/b$ uniformly on $[0,12]$
of $1/(\sqrt{u(u+4)}+1/b)$. For each face component,

$$
 \lim_{b\to\infty}\limsup_{n\to\infty}
 \limsup_{\beta\to\infty}
    \Phi\left(\left|x-C r_b(X) Z_{q_n}\right|^2\right)=0.             \tag{11}
$$

Indeed the fixed-polynomial limit is the corresponding diagonal
of the face covariance in §2 multiplied on its range by
$(1-r_b(a)q_n(a)a)^2$ in Fourier space. After $n\to\infty$
this multiplier tends to zero as $b\to\infty$ for $a>0$ and is
bounded by a constant, while the covariance vanishes at $a=0$.
The matrices act on real color components in a common frame.
By (2) the replacement also works to the left of $W$. Hence
the $x$ row is obtained by applying $2 C r_b(X)$ to (10),
taking $n\to\infty$ and then $b\to\infty$. The two entries
are $CH^{-1}C^\dagger$ and $-C/4$, respectively. In the latter
case $C$ kills the kernel of $H$. This proves all four entries
without applying any infinite-range operator to the interacting
field.

If a word starts with fermion rows, commute the first $x$ or
$p$ past those rows using (3). Then (9)–(11) contract it
successively with each later bosonic row, deleting the two
factors and keeping all others in order. The costs in passing
to the limits are controlled by (2) on the remaining fixed
words. Induction terminates with pure fermion words.

## 6. The remaining fermion rows

For multiplication $W$ the functional $\Phi$ uses the
spatial-centered state on $F^{1/2} W F^{-1/2}$.
Average the free color indices at each common site by a site
gauge rotation, which leaves $\Phi$ invariant. The resulting
coefficient is gauge invariant, so evaluate it in the translated
tree frame of [the Fock limit, §1](wilson_fock_limit_dec12.md).
In this frame the mean chord of each bond is $O_J(\beta^{-1/4})$
by translation invariance and [all periods (8)](wilson_all_periods_dec12.md).
Each fixed path may therefore be set to identity with error
tending to zero by the bounded half similarities. On the remaining
conjugated canonical operators [Fock limit (1)](wilson_fock_limit_dec12.md)
gives the flat thermal expectation. Its simultaneous conjugation
by $F_0^{1/2}$ cancels by cyclicity. On one patch the common
rotation average is redundant since $F_0$ is globally color
invariant.

For separated patches, the free thermal state pairs its
canonical rows by the fermionic Wick rule. Indeed in the
occupation basis of [Fock limit (6)](wilson_fock_limit_dec12.md)
move the first annihilator through the word by anticommutation
and use cyclicity with $F_0^N a_j=e^{N E_j}a_j F_0^N$.
For an even word the coefficient of the resulting contraction
is $(1+e^{-N E_j})^{-1}$, with $(1+e^{N E_j})^{-1}$ for
a creator first. Odd words vanish by parity.

The cross-patch contractions tend to zero uniformly. The
flat covariance in momentum space is bounded, with its
positive and negative spectral projections determined by
(4) off $k=0$. Outside any fixed ball about zero it converges
uniformly to the vacuum projection, by (5); the projections
there are continuous jointly in $k,m$. The discarded ball of
radius $\delta$ costs $C_J(\delta+1/N)^3$ in each site entry.
Use a continuous cutoff between radii $\delta$ and $2\delta$
and uniform trigonometric polynomial approximation on the
remaining compact family, for example by convolution with
the product Fejér kernels. A fixed polynomial has zero discrete
Fourier coefficient eventually at a displacement whose periodic
distance diverges. Let the approximation error and then $\delta$
decrease to zero. Thus only within-patch fermion pairings
remain, preserving all original permutation signs. Independent
common-site color averages now leave these pairings unchanged.
This completes (1).

[Finite checks](check_wilson_slice_limit_dec12.py) test the
corrected derivative, the spatial symbols, energy saturation
and the ordered contraction recursion.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
