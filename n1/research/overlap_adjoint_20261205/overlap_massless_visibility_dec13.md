# Zero-mass terminal coefficients in terms of physical low-mode weights

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, derivation
and diagnostics. 12 December 2026, Los Angeles.
Input main **8841cf324f9c797b953dd56893a973d2abd99705**.
[Exterior norm and mass marks (1)–(9)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/e82a41ee2117dd4a37def5814efdef1d079b082d/n1/research/overlap_adjoint_20261205/overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**.
[Coefficient laws (1)–(7)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/f1bdb3b2c080a8cce7deff7c4cdb87c084bf6128/n1/research/overlap_adjoint_20261205/overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**.
[Translated projections (1)–(7)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/55a98946fd4bd057a13f4e49cb33bd99e38c7aee/n1/research/overlap_adjoint_20261205/overlap_translated_frames_dec13.md)
**b148ebff2e2eaeef515ed56939e415a8c227c4b7**.

## 1. A field-independent gain at zero mass

Use the full untwisted thermal half overlap at $m=0$,
$N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a compact
positive interval, periodic spatial and antiperiodic
temporal spin, periodic gauge links with the original
compact collar. Let $d\mu_\beta$ include the gauge
weight. Keep $p_0=\operatorname{Pf}(CD)$,
$P_0=Z_0=\int p_0\,d\mu_\beta$ and the undivided
coefficients $p_{2j}$ of the uniform physical mass.
Use ternary block width $b$, $n=N/b$, rank $r=12n^4$,
$x_b=2/(b+1)$ and any fixed origin of the prescribed
parallel transports $Q_b$. Set

$$
      \delta=n^2\beta^{-1/440}\log\beta,\qquad
      r_b=\left\lceil V\beta^{-1/220}/b\right\rceil .
$$

For every $1\le j\le j_{\rm f}(1/2)$,

$$
        \int p_{2j}^{Q_b}\,d\mu_\beta
                     \le C\delta \int p_{2j}\,d\mu_\beta .           \tag{1}
$$

Indeed the left side uses the coefficient of $x^{2j}$
in the original centered terminal polynomial $p(xQ_b^TQ_b)$.
Divide by the right integral without its $C\delta$.
By the mass mark bound (5) the result is at most
$\mathbb E^{(j)}\operatorname{Tr}(A_j P_{b,0})$,
using origin zero for convenience. The positive matrix
$A_j$ has trace at most one and transforms covariantly
under signed translations. Translation invariance of
the full coefficient law replaces $P_{b,0}$ by
$\overline P_b$ in this expectation. The translated
projection estimate now gives (1).

For the same reason, for any spectral band of $|D|$
with projection $\Pi$, including just the exact kernel,

$$
  \mathbb E^{(j)}
  \frac{\operatorname{Tr}(Q_b\Pi Q_b^T)}{\operatorname{rank}\Pi}
                         \le C\delta                                \tag{2}
$$

with zero at rank zero, also for $j=0$. The band may
be chosen by a translation-invariant rule. This is a
fraction of **total** spectral weight. The bound alone
does not control the largest singular value on a band
of growing rank. Compare [the low-mode criterion (1)](terminal_low_mode_visibility.md)
**9d585c5c9acd054f96b10aba6efcb95c4ff608bf**.

The full homogeneous coefficients in (1) include
ultraviolet terms of order $V$ already at $j=1$.
We next remove that cost from the test for bounded
physical coefficients.

## 2. Restricting the count, retaining the full integral

Assume $\delta\le1$ and fix $c_0>0$. Choose
$c_0/b\le h\le1$. In the full quartet list with squared
singular values $v_i$ let $p_{2j,h}$ be the coefficient
of $m^{2j}$ in

$$
 \left(\prod_{\substack{i\ {\rm quartets}\\v_i>h^2}} v_i\right)
 \prod_{\substack{i\ {\rm quartets}\\v_i\le h^2}}
                           (v_i+m^2(1-v_i)).
$$

Thus only the positions of the $j$ marks are restricted.
The remaining factors include **all** higher modes.
In particular $p_{0,h}=p_0$. Let $B_k(h)$ be the sum
of the first $k$ positive-degree weights in vacuum units,

$$
 B_k(h)=\frac1{Z_0}\sum_{\substack{1\le j\le k\\{\rm mark\ counts}}}
                x_b^{2j}\int p_{2j,h}\,d\mu_\beta ,
                  \qquad 1\le k\le r/4 .                             \tag{3}
$$

We will use the following exact separation of source
quadratics. Put $\Pi_h=\mathbf1_{[0,h]}(|D|)$ and
$K_>=(D^{-1}-1)(1-\Pi_h)$, using the inverse only
on the indicated strictly positive singular subspace.
It has norm at most $1/h$. In the remaining source
polynomial use the algebraic matrix
$D\Pi_h+(1-\Pi_h)$ and multiply every coefficient
by $\prod_{v_i>h^2}v_i$, one factor per high quartet.
Write $p_{2j,h}^{Q_b}$ for the resulting terminal mass
coefficients and $I_{J,h}^{Q_b}$ for its doubled
coefficients on an increasing subset $J$. This is an
algebraic factorization inside the original integral.
The high source quadratic must also be included below.

The matrix for the remaining coefficients satisfies
the same circle, charge, chirality and reality identities.
Indeed $D^\dagger D=(D+D^\dagger)/2$ has the transpose
charge symmetry, commutes with $D$ and chirality and
respects spin reality. Its spectral projections do also,
by polynomial interpolation on the distinct eigenvalues.
Replacing the high part by one leaves the kernel intact.
The orientation of the remaining Pfaffian is fixed by
continuation from mass one as in the exterior proof.
All its needed hypotheses follow, including the
divisibility of the kernel dimension by four.
Consequently the full homogeneous coefficients after
the scalar multiplication are exactly $p_{2j,h}$
and the exterior and mark formulas apply, in particular

$$
 0\le p_{2j,h}^{Q_b}\le p_{2j,h}
                   \operatorname{Tr}(A_{j,h}P_{b,0})\quad (j\ge1).
                                                                         \tag{4}
$$

Here $A_{j,h}$ is (8) of the exterior proof for that
matrix, taken to be zero when the coefficient vanishes.
Its definition never chooses a basis within a degeneracy.

For an odd source column $\zeta$ on the outputs,
the original doubled generating polynomial for
$Q_b\psi$ equals the remaining doubled polynomial
times

$$
          \exp\left(\tfrac12\zeta^T
                   Q_b K_> Q_b^T C^{-1}\zeta\right).                 \tag{5}
$$

For invertible $D$ this is direct addition of the two
source quadratics and multiplication of the scalar
Pfaffians. For singular $D$ keep the spectral split
fixed and replace $D$ **only on** $\Pi_h$ by
$(1+e^{i\theta}(2D-1))/2$ there, avoiding its finitely
many singular phases. The charge symmetry persists.
The Pfaffian ratio of the high factors stays the
displayed scalar. For example deform the high block
from one to $D$ by real mass decreasing from one to
zero on that block. The determinant of this change
is the square of the positive product of the high
quartet factors at that mass, independent of the
low phases. Continuity fixes the sign. Returning
to zero phase in undivided polynomials proves (5).
No original configuration, contact or high source
has been omitted.

## 3. The small-probability contribution in the original units

Define $S_k(h)$ by (3) with $p_{2j,h}^{Q_b}$ in place
of $p_{2j,h}$. We claim, uniformly for all those $k$,

$$
 \boxed{\displaystyle
       S_k(h)\le C\delta B_k(h)+ e^{-r_b/2}(1+B_k(h)).}              \tag{6}
$$

To prove this, use translation invariance in (4) with
weight $p_{2j,h}$. The origin average of the trace is
at most $\|\overline P_b\|_{\rm op}\le1$. On the event
$\|\overline P_b\|_{\rm op}\le e C\delta$ this suffices.
On its complement use $p_{2j,h}\le p_{2j}$ and the
probability $e^{-r_b}$ bound under $\mathbb P^{(j)}$.
All $j\le r/4=3n^4$ qualify, since $\delta\le1$ implies
$n^4\le\beta^{1/220}$ for large $N$ and
$j_{\rm f}(1/2)\ge c V$. This gives

$$
 \int p_{2j,h}^{Q_b}\,d\mu_\beta
 \le e C\delta \int p_{2j,h}\,d\mu_\beta+e^{-r_b}P_{2j}.
$$

The event used here need not have a small probability
relative to the restricted coefficient. To pay the
last term, expand the unrestricted count. Each high
mark brings $(1-v_i)/v_i\le h^{-2}$. Therefore

$$
 x_b^{2j}p_{2j}
 \le \sum_{\substack{0\le l\le j\\{\rm low\ mark\ counts}}}
       x_b^{2l}p_{2l,h}\,
       \frac{(3V x_b^2/h^2)^{j-l}}{(j-l)!}.
$$

The sum over $j\le k$ at fixed $l$ costs at most
$(1+12V/c_0^2)^k$, by the binomial formula.
Its logarithm is at most $C_{c_0}\beta^{1/220}\log V$
whereas $r_b\ge N^3\beta^{-1/220}$. Multiplying by
$e^{-r_b}$, integrating and dividing by $Z_0$ proves
(6). In particular the high-mark bound was used only
on the exceptional part. A direct use on the whole
integral would have restored a power of the volume.

## 4. Terminal top, arbitrary ordered rows and the exact contact

Let $T_b$ be the actual top density and put
$d_b=(1+b^{-1})/2=c_b+1/b$ with
$c_b=(1-b^{-1})/2$ the original kernel variance.
Then

$$
 \boxed{\displaystyle
  1\le\frac{\int T_b\,d\mu_\beta}{d_b^{r/2} Z_0}
         \le e^{r x_b/(2h)}(1+S_{r/4}(h)) .}                         \tag{7}
$$

The lower bound follows from positivity of the terminal
coefficients and the constant term. For the upper bound
first work in the invertible phase calculation of §2.
The modulus of $p(x_b P_{b,0})$ is the modulus of the
vacuum times the square root of the determinant modulus
of $1+x_b Q_b(D^{-1}-1)Q_b^T$. Multiply the high part
of $D^{-1}-1$ in this formula by $t\in[0,1]$.
The added low and high matrices are anti-Hermitian,
so the inverse norm of the identity plus their sum
is at most one. Differentiating the log modulus thus
costs at most $r x_b/(2h)$, using the trace and
$\|K_>\|\le1/h$. Exponentiate and return to zero phase
in the undivided polynomials, including when both sides
vanish. The resulting upper bound is the remaining
terminal polynomial times $e^{r x_b/(2h)}$. Integrate
and use $T_b=d_b^{r/2}p(x_b P_{b,0})$ as in
[the full terminal normalization](terminal_normalization_equivalence.md)
**ef6705e3d242dbf45e254e813260a56b1f1575b1**.
This comparison also gives the reverse bound with
$e^{-r x_b/(2h)}(1+S_{r/4}(h))$.
Compare [the chiral high-frequency bound (1)–(2)](terminal_paired_visibility.md)
**a6935f243e4caccd35704daf009ba82e8409b710**.

For $2l$ prescribed terminal rows $F$ of individual norm
at most one, let $I_F$ denote the actual undivided
ordered insertion of $\chi_b$ with the original blocking
noise integrated. The rows may depend on the whole gauge
history. For $1\le l\le r/2$ take $k=\min(l,r/4)$. Then

$$
 \boxed{\begin{aligned}
 &\frac1{Z_0}\int
 \left|I_F-p_0\operatorname{Pf}(-d_b F C^{-1} F^T)\right|d\mu_\beta\\
 &\qquad\le C_l (1+(bh)^{-1})^l
      \left[(bh)^{-1}+\sqrt{S_k(h)(2+S_k(h))}\right].
 \end{aligned}}                                                       \tag{8}
$$

Indeed the original noise covariance is $-c_b C^{-1}$
and the raw ordered coefficient restores $-b^{-1}C^{-1}$
to the doubled one. By (5) combine both with the high
quadratic. The resulting ordered covariance is

$$
        -d_b C^{-1}-b^{-1}Q_b K_> Q_b^T C^{-1}.
$$

The remaining doubled slots carry $b^{-1/2}$ each.
For zero such slots the difference from the contact
Pfaffian costs at most
$C_l p_0 (bh)^{-1}(1+(bh)^{-1})^{l-1}$ by telescoping
products in the pairing sum. For $2a>0$ such slots,
the row minors have squared sum at most one by
Cauchy–Binet and Hadamard. Bound the remaining ordered
coefficient by its exterior norm, retaining the factor
$b^{-a}$. Since $b^{-1}\le x_b$, (3) of the exterior proof
implies at fixed field

$$
 \begin{aligned}
 \sum_{\substack{1\le a\le l\\{\rm doubled\ pair\ counts}}}
          b^{-2a}\|I_{2a,h}^{Q_b}\|^2
 &\le
 \left(p_0+
 \sum_{\substack{1\le j\le k\\{\rm mark\ counts}}}
       x_b^{2j}p_{2j,h}^{Q_b}\right)^2-p_0^2 .
 \end{aligned}
$$

Each convolution contributing to this truncated norm
uses only $j\le k$ on both sides, by nonnegativity,
the output degree bound and $a\le l$.
Take square roots and integrate. Cauchy–Schwarz on
the difference and sum of the two nonnegative quantities
gives the square root in (8). The remaining Gaussian
pairings cost at most $C_l(1+(bh)^{-1})^l$, including
all choices of slots. This proves (8) with the original
order and contacts. Arbitrary bounded fine gauge
spectators cost their actual supremum norm.

In particular at fixed period the full terminal algebra
is bounded if for **one** fixed $c_0>0$ the low sum
$B_{r/4}(c_0/b)$ is bounded by $C/\delta$.
For fixed degree, if $bh\to\infty$ and
$\delta B_k(h)\to0$ with $\delta\le1$, (8) gives
convergence in the displayed absolute norm to the
contact term. Thus persistence of a separated odd
group against bounded gauge spectators and bounded row
coefficients requires failure of this last smallness
condition, since the contact is site diagonal.

The first low sum displays the unpaid part explicitly:

$$
 B_1(h)=x_b^2\left[
 \frac{1}{Z_0}\int_{\dim\ker D=4}p_2\,d\mu_\beta
 +\frac14\mathbb E_0\operatorname{Tr}
       \left(\Pi_h[(D^\dagger D)^{-1}-1]\right)\right].
$$

Here $\mathbb E_0$ is the original massless vacuum
expectation, supported on invertible fields. In the
first term **all** kernels of dimension four count.
Higher $B_k$ retain simultaneous distinct marks.
The required uniform estimates for (3) on the physical
law remain open. No limit for renormalized currents
with growing coefficient norms follows from (8).

[Exact checks](check_overlap_massless_visibility_dec13.py)
test the separation, marked sums, exceptional cost
and contact reconstruction.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
