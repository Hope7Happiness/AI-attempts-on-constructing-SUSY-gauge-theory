# The last terminal moment and the sharp limit of homogeneous source tests

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.
Human operator Li Botao. OpenAI Codex GPT-6, `/root/audit`,
analysis and exact checks, 13 December 2026, Los Angeles.

Li Botao and ChatGPT GPT-6.2 gave the
[positive factorial tests and whole-block example](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7674189655).
Their example matches conditional moments up to order $R/2-1$.
Here we determine the missing scalar at order $R$, bound its
ambiguity sharply and realize that ambiguity by complete auxiliary
matrices. Even all fixed-row homogeneous fermion sources of degree
less than $2R$ can agree exactly. Sections 1 and 2 apply directly to
the original law. Sections 3–5 establish sharpness in a larger
matrix class.

## 1. Which observable is still needed on the physical law?

Use the [two-mass polynomial and marks, §§1–3](overlap_mark_covariance_dec13.md)
(blob `3051cc570a56d7e46d332fb29ac1939ac7c57ec1`) with the original
periodic links, smooth gauge collar, spatially periodic and temporally
antiperiodic adjoint Majorana field, positive Berezin exponent,
thermal half overlap $D$ and complete transported terminal rows $Q_b$.
Take $N=32b$, $b=3^j\ge3$, $V=N^4$, $r=12\cdot32^4$,
$R=r/2$, $x_b=2/(b+1)$, $s_b=(1+b^{-1})/2$ and $\beta/\log N$
in a fixed compact subinterval of $(0,\infty)$.
Each mass monomial has terminal count $A\le R$, complementary
count $B$ and even total $S=A+B$. Both arguments of $H_b(s,t)$
vary independently. Its monomials include the factors $x_b^{A+B}$
and have nonnegative coefficients after the original integration.
In particular $H_b(t,t)=Z_{x_b t}$ and $Z_0=H_b(0,0)>0$.

The [terminal equivalence](terminal_normalization_equivalence.md)
(blob `ef6705e3d242dbf45e254e813260a56b1f1575b1`)
reduces uniform boundedness of the complete unamputated terminal
algebra at this fixed physical resolution, with all bounded gauge
spectators, to boundedness of $s_b^R H_b(1,0)/Z_0$.
The factor $s_b^R$ lies in $[2^{-R},1]$ and includes the full noise.
Use the [calibrated positive sea, (1) and (3)](overlap_calibrated_sea_dec13.md)
(blob `59bf085ff794429fb746a0aa82717348afa39556`).
At large $N$ its homogeneous choice $0<u<1$ satisfies
$\mathbb E_{u,u}S=1$, $1\le Z_{x_bu}/Z_0\le2$.
All probabilities and means below use this positive mass unless
indicated. For even $a\le R$ set
$F_{a,j}=\mathbb E[\binom Aj\mathbf1_{\{S=a\}}]$.
On $S=a$ the binomial $\binom Aa$ is exactly the indicator of
$A=a$. Extracting all pure terminal coefficients gives

$$
 \frac{H_b(1,0)}{Z_0}
 =1+\frac{Z_{x_bu}}{Z_0}
          \sum_{a=2,4,\ldots,R}u^{-a}F_{a,a}.                       \tag{1}
$$

Thus for every such $a$ the bounds $F_{a,a}\le C_a u^a$
with cutoff-independent constants are jointly necessary and sufficient.
This is the issue calculation. It uses no division at a vacuum-null field.

Suppose the entire homogeneous polynomial and conditional moments
of $A$ through order $R-1$ at each supported total are given.
Every term of (1) is then determined except $F_{R,R}$.
A single additional reading at the same positive mass suffices,

$$
 2^R F_{R,R}
  =\mathbb E[(-1)^A\mathbf1_{\{S=R\}}]
       -\sum_{j=0}^{R-1}(-2)^j F_{R,j}.                             \tag{2}
$$

Indeed expand $(1-2)^A$ and use even $R$.
This is a signed observable of a positive probability.
The precision needed on its right side is $O(2^R u^R)$.
A bounded parity expectation alone supplies no such cancellation.

## 2. The exact range allowed by the lower moments

Write $q_i=\Pr(A=i,S=R)$ for $0\le i\le R$, and
$p=\Pr(S=R)$, $e=\mathbb E[A\mathbf1_{\{S=R\}}]$.
For two laws with the data of §1 let $\Delta$ denote first minus
second. Then, for $\lambda=\Delta F_{R,R}$,

$$
 \sum_{i=0}^R\Delta q_i z^i=\lambda(z-1)^R,\qquad
 |\lambda|\le 2^{2-R}\min(e/R,p-e/R).                              \tag{3}
$$

The coefficients in the expansion at $z=1$ are the factorial
readings. On each parity of $i$, one of the two laws therefore
contains at least $|\lambda|\binom Ri$ at every index of that parity.
Both parity classes have binomial sum $2^{R-1}$ and weighted sum
$\sum i\binom Ri=R2^{R-2}$ within each class, by evaluating
$(1+z)^R$ and its derivative at $\pm1$. Apply this to $A$ and to
$B=R-A$ on this shell to obtain (3). The absolute ambiguity in
(1) is exactly $(Z_{x_bu}/Z_0)u^{-R}|\lambda|$.
If all lower moments are known, take any one nonnegative solution
$q_i$ on this shell. The exact interval of shifts preserving
nonnegativity and those moments in the scalar polynomial class is

$$
 -\min_{i\ {\rm even}}\frac{q_i}{\binom Ri}\ \le\ \lambda\ \le\
  \min_{i\ {\rm odd}}\frac{q_i}{\binom Ri}.
$$

This follows by adding the coefficients of $\lambda(z-1)^R$.
For the scalar class any such shift is realized by replacing just
the shell probabilities, then multiplying them by $Z_{x_bu}u^{-R}$
to recover the coefficients of $s^i t^{R-i}$. This preserves
the whole diagonal, including the calibration. We make no claim
that arbitrary shifts occur under the specified gauge action.

## 3. Complete auxiliary half overlaps

Use the November donor
[OpenAI-chiral-20261115 at 986dd35e0c0c930b90b0cd5886fb066ff7126be0,
YM/CF/Lattice/Overlap.lean lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63),
`Safe.polar_square`, `Safe.polar_star`, `WilsonFrame.overlap` and `gw`.
There the Hermitian spectral decomposition and the gap exclude zero,
so polarity is a self-adjoint involution. The half normalization and
the chiral relation use its square and the grading square.
We check these matrix hypotheses directly without assuming a Wilson
link representation. Use [the donor Clifford matrices, lines 12–74](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L12-L74),
`gammaOp`, `grading`, `spinJ`, and
[the original orientation, §§1–2](measure_and_chiral.md)
(blob `1fd51842e3580d4434ec28a75565c891257b1d13`).
Thus $C=-\mathrm{spinJ}\,\mathrm{chir}$,
$D_m=m1+(1-m)D$ and $\operatorname{Pf}C=1$ on $3V$ four-spin
blocks. A chiral quaternionic line consists of two complex
spin coordinates of the same chirality paired by $\mathrm{spinJ}$.

Use all $12V$ complex coordinates. Fix $R/2$ terminal four-spin
blocks and $R/2$ distinct complementary four-spin blocks.
Pair each terminal chiral line with its corresponding complementary
line of the same chirality. This gives $R$ pairs of lines.
On the remaining $M=3V-R$ complementary four-spin blocks take
$D=(1+\gamma_4\,\mathrm{chir})/2$ throughout, as in
[the neutral calculation, (6)–(8)](overlap_neutral_repeated_marks_dec13.md)
(blob `24844734a573390f5b6d2fae893c6aac1ea18e22`).

At the base state use $D=1$ on both members of every distinguished
pair. At an excited state choose one bit per pair. Set $D=0$ on
the terminal line for bit one or on its companion for bit zero,
and set $D=1$ on the other member. Hence each excited state has
$R/2$ zero lines of each chirality, complex nullity $2R$ and zero
index. Changing one bit moves a zero line while preserving its
chirality. The base also has index zero. No fermion coordinate
has been removed.

The distinguished diagonal entries commute with charge and chirality.
On the bulk blocks $\gamma_4\,\mathrm{chir}$ is anti-Hermitian,
squares to $-1$ and anticommutes with chirality. The donor reality
relation gives $D\,\mathrm{spinJ}=\mathrm{spinJ}\,\overline D$.
Thus on every state

$$
 D^\dagger=\mathrm{chir}\,D\,\mathrm{chir},\quad D^TC=CD,\quad
 D+D^\dagger=2D^\dagger D,\quad
 H=\mathrm{chir}(2D-1)=H^\dagger,\quad H^2=1 .
$$

Consequently $D=(1+\mathrm{chir}\operatorname{sign}H)/2$ and the
Hermitian gap is one. The full trace
$\operatorname{Tr}D^\dagger D(1-D^\dagger D)$ equals $M$ since
each bulk squared singular value is $1/2$ and all others are zero
or one. This exceeds $12V/128$ on the stated sequence.

In the Pfaffian relative to its value at unit masses, a distinguished
zero line supplies one factor of its own mass and an identity line
supplies one. On a bulk block $(1+m^2)/2$ follows by the determinant
square or the four-spin Pfaffian, with sign fixed at $m=1$.
The same factors follow directly from the occupation rule in
[the chiral source integral, (1)](chiral_occupation_source_integral.md)
(blob `dee919763e5ed617ab148b797c2ae71b0ec7711c`).
On an identity line occupation matches the positive-chirality
reference, and on a zero line it is the opposite. Each bulk block
occupies one quaternionic line, with the two chiral outcomes
equiprobable before mass weighting. Its mismatch count is zero or
two. Thus the full occupied dimension is fixed. With independent
arguments $x_b s,x_b t$ on the terminal and complementary groups,
the common bulk factor is $2^{-M}(1+x_b^2t^2)^M$.
The excited multiplier for $i$ terminal bits equal to one is
$x_b^R s^i t^{R-i}$. These are full occupation laws with all
complementary masses retained.

## 4. Identical homogeneous data with maximal ambiguity

Take $0<\delta<1$, for example $\delta=\beta^{-1}$ eventually.
Assign the base probability $w_0=x_b^R\delta^2/(1+x_b^R\delta^2)$.
Conditional on excitation, with probability $1-\delta$ take all
bits zero. With probability $\delta$ take a uniform bit string of
even parity in law $+$ and odd parity in law $-$. Then
$Z_0=w_0 2^{-M}$ in both laws. Summing the nonnegative weights,

$$
 \frac{H^\pm(s,t)}{Z_0}
  =(1+x_b^2t^2)^M
  \left[1+\delta^{-2}\left((1-\delta)t^R
     +\delta\,2^{-R}\big((t+s)^R\ \pm\ (t-s)^R\big)\right)\right].    \tag{4}
$$

For $s=t$ both have the same full polynomial
$(1+x_b^2t^2)^M(1+\delta^{-2}t^R)$ in vacuum units.
The mean total increases strictly in the logarithmic homogeneous
argument by its variance. At one its bulk part alone is
$2Mx_b^2/(1+x_b^2)>1$, and at zero the mean vanishes.
Hence a common calibration exists with partition ratio at most two
by evenness. At every homogeneous argument, conditional on $S$,
the state being excited and the bulk count have a common joint law.
The conditional bit distribution on excitation is unchanged.
Every set of fewer than $R$ bits has the same marginal because
a free bit pairs opposite parities. Consequently the conditional
moments of $A$ through order $R-1$ agree at every total.
On excitation the mean is $\delta R/2$ and $S\ge R$. Therefore
$\mathbb E[A\mid S]\le\delta S/2$, while

$$
  \log(H^\pm(t,t)/Z_0)
       \le Mx_b^2t^2+\log(1+\delta^{-2}2^R),\qquad 0\le t\le2.
$$

For $\delta=\beta^{-1}$, $x_b\le64/N$ and $\beta$ comparable
to $\log N$, these imply the scalar bounds in
[the susceptibility estimate, (1) and (3)](overlap_susceptibility_gain_dec13.md)
(blob `593b04916c6f8c1c9209a09a82a5260fd583ff32`).
They do not imply the underlying translated-frame estimates.

Let $\rho$ be the homogeneous probability of excitation with
zero bulk count at $u$. On $S=R$ this is the only contribution
to $e$, so $e=\rho\delta R/2$. The difference of probabilities
at $A=S=R$ is $\rho\delta\,2^{1-R}=2^{2-R}e/R$,
attaining (3). Yet

$$
 \frac{H^+(1,0)}{Z_0}=1+\frac{2^{1-R}}{\delta},
 \qquad \frac{H^-(1,0)}{Z_0}=1 .                                   \tag{5}
$$

The first diverges as $\delta\downarrow0$ with the specified fixed
$R$. Multiplication by $s_b^R$ preserves the distinction.
This proves necessity of information beyond all lower conditional
moments for a uniform conclusion on this class. Equation (1)
establishes sufficiency at order $R$ with the indicated rates.

## 5. Lower fermion words and changes of chiral frame

The obstruction survives two enlargements of the homogeneous data.

**Ordered fermion words.** At any real $m>0$ all excited states have
the same Pfaffian $m^R[(1+m^2)/2]^M$. On a distinguished pair the
entries of $D_m^{-1}$ are $1$ or $1/m$ in the order determined
by its bit. The bulk inverse is constant in the bits. Thus the
full ordered contraction $-D_m^{-1} C^{-1}$ is affine in the bits.
For arbitrary fixed rows the Pfaffian of the $2h$ contractions
has degree at most $h$ in the bits, since each matching uses $h$
matrix entries. The same holds for any fixed linear blocking
with independent Gaussian noise, including the dilation
$b^{-1/2}$ and covariance $-(1-b^{-1})C^{-1}/2$ of
[the exact blocking, §§1–3](uv20_exact_blocking.md)
(blob `f1c9be16f985bef85869c7c86f04981537aa3ca4`).
Hence for $h<R$ all these undivided homogeneous source polynomials
agree after averaging. Equality for positive $m$ gives polynomial
equality at every complex mass including zero, with all mass
derivatives, and normalized equality wherever the common
partition is nonzero. At zero mass $2R$ rows are enough to
saturate the excited nullity. The full terminal word already
distinguishes the two laws by (5).

**Chiral line measurements.** Fix any quaternionic orthonormal
frame respecting chirality, independent of the bits. At positive
homogeneous mass the occupied subspace is obtained by scaling
negative chirality by $\sqrt m$ and positive by $1/\sqrt m$,
then orthonormalizing, by the mass-mark proof §3.
On an excited state each distinguished occupied coordinate line
is unchanged by the scaling. The bulk depends on $m$ alone.
Thus the occupied-space matrix in this or any fixed such frame
is affine in the bits. For any $h$ specified lines the probability
that all are occupied is the quaternionic determinant of the
corresponding $h$-line principal matrix. To see it, in the
occupation identity give just these lines weights $1+z_i$ on
occupation and weight one otherwise. Exchange the two rectangular
factors inside the determinant. Setting all $z_i=z$ gives the
positive square root of the complex determinant of identity plus
$z$ times the principal matrix. Its leading degree-$h$ coefficient
is the product of that matrix's $h$ quaternionic eigenvalues,
including zeros. On quaternionic Hermitian matrices this product
is the Pfaffian of the canonical charge-skew form divided by the
charge Pfaffian, by quaternionic unitary diagonalization.
It is polynomial of degree $h$ in the entries. Inclusion-exclusion
therefore shows agreement of every joint occupation or mismatch
reading of fewer than $R$ lines. Multiply by the common homogeneous
partition and extract the coefficient of each mass power to get
agreement also given each supported $S$. Here the total counts
mismatches in the chosen chiral frame. Its homogeneous weight is
unchanged since the frame change preserves chirality.

These readings use fixed rows and frames. Field-dependent tests
that inspect the hidden bits, or conditioning on a gauge field,
are outside the indistinguishability result. The examples are full
auxiliary matrices with the donor identities. They supply no
Wilson-kernel link realization, gauge probability comparison or
locality theorem on the original sequence. The remaining C14/C18
problem is to bound (1) in the actual measure, in particular
$F_{R,R}/u^R$, or use additional physical information. No grade
change follows.

[Exact checker](check_overlap_last_terminal_moment_dec13.py)
tests full spin-block identities, independent masses, the shell
bounds, rotated occupation and ordered-source examples. It does
not evaluate the physical gauge integral.

Signed by OpenAI Codex GPT-6 `/root/audit` under Li Botao.
