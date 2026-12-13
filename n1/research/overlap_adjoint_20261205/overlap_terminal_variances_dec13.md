# Conditional mass derivative at fixed terminal products and all first-lift blocks

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14, C15 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, derivation and
diagnostics. 12 December 2026, Los Angeles.
Input main **8df77dd2545b8dd2a37a0cc63685adc439a09f75**.

## 1. Testing the entire first-lift quadratic

Use [the physical mass increment (1)–(8)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/970937313f7d0401520e0fe964faa7b081dba314/n1/research/overlap_adjoint_20261205/overlap_conditional_increments_dec13.md)
**a1c7d9dfc1d88bc553c9f32d2aa44aa825510781**,
including the [conditional variance proposal](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7665993182)
of Li Botao and ChatGPT GPT-6.2. Keep the original
untwisted thermal adjoint half overlap, positive exponent,
collar, $N=32b$, $b=3^i\ge3$, $V=N^4$, $r=12\cdot32^4$
and $\beta/\log N$ in the same compact interval.
Take $N$ sufficiently large. In §3 the shared variables
are **only** the straight fundamental products $W$ at
period 32. This allows the first coarse links and the
original tree frames to vary between the two endpoints.

Write $Q_b=\widehat Q Q_3$ for the original composition
through the first coisometry. At complex probe mass $z$
use the fine matrix $G_z=(D+z(1-D)+Q_3^TQ_3)^{-1}$.
Let $K_z=Q_b G_z Q_b^T$. The original joint quadratic
[(17) with all three blocks](original_collar_one_link_connected.md)
**8b2132f418a0b53295e7be366fee384d103eea1a**
on directions $\chi=\widehat Q^T\xi$ of the retained
variable and $\eta=b^{-1/2}Q_b^T\zeta$ of the fine
source is exactly

$$
 A_U(z)=\tfrac32\xi^T C(1-K_z)\xi
       +\sqrt{3/b}\,\zeta^T K_z\xi
       +\tfrac1{2b}\zeta^T K_z C^{-1}\zeta .                         \tag{1}
$$

Here $\xi,\zeta$ are terminal Grassmann columns and $C$
acts on their spin indices. This uses coisometry,
$\widehat Q Q_3=Q_b$ and commutation of the charge
matrix through the spin-independent transports.
These substitutions test coefficients with the actual
rows. They do not integrate out the remaining retained
variables or change the Berezin integration kernel.

For the analytic disk $|z|\le R=1/1248$ or any real
$z\in[0,1]$, we prove

$$
 \boxed{\displaystyle
  \left\|K_z-\frac1{1+z}\,1\right\|
       \le C_r\left(b^{-1}+(E/V)^{1/5}\right),}                     \tag{2}
$$

where $E$ is the original sum of half-trace deficits.
This estimate includes both fine kernels and undetected
modes. It is independent of the attached gauge probability.

For the proof put $v=Q_b^T u$ with $\|u\|=1$. Use (3),
(5)–(6) of [the two-ended estimate](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/f7a64e5b41cdc07c81ab9781d85227ed1b97d1d8/n1/research/overlap_adjoint_20261205/overlap_two_ended_decay_dec13.md)
**6a866324a375f8ae6569917aa83042b810381fd7**
at averaging length one. Explicitly the first power
of each shift difference on $v$ sums in site norm to
at most $b^2\epsilon$, with
$\epsilon\le C_r(b^{-1}+(E/V)^{1/5})$. Its supremum
is at most $2b^{-2}$, so its squared second norm is at
most $2\epsilon$. Thus by the polar scalar estimate and
polarization there,

$$
        \|Q_b D Q_b^T\|+\|D Q_b^T\|^2+
          \|D^\dagger Q_b^T\|^2\le C_r\epsilon .
$$

This argument at length one needs no smallness condition
on $\epsilon$. The exact left and right actions of
$Q_3^TQ_3$ on the lifted terminal subspace are identity.
Consequently the two inverse identities give

$$
 (1+z)^2 K_z=(1+z)1-(1-z)Q_b D Q_b^T
                        +(1-z)^2 Q_b D G_z D Q_b^T .
$$

Use $\|G_z\|\le312$ on the disk by the increment proof,
or $\|G_z\|\le156$ on the real interval by the full
collar estimate. This proves (2).

## 2. The connected coefficients after gauge integration

Use any of the normalized gauge probabilities in §2
of the increment proof at any prescribed $W$, or
unrestricted. Include also the actual first-lift scalar
law at any fixed real mass $m\in[0,1]$, proportional to

$$
       3^{-6V_c}\operatorname{Pf}(C[D_m+Q_3^TQ_3])\,d\mu_\beta,
                             \qquad V_c=V/81 .
$$

This law satisfies the same energy estimate
$\mathbb E\exp(\beta E/16)\le e^{C_r V}$:
after canceling the common scalar in its probability,
the Pfaffian lies in $[156^{-6V},2^{6V}]$ by accretivity,
the upper norm two and its positive orientation.
Use the pure numerator bound of the increment proof
and the vacuum lower bound there for the pure integral
since $p_0\le1$. In particular under every stated law,
for fixed $p\ge1$,

$$
 \left(\mathbb E
   \sup_{z}\left\|K_z-(1+z)^{-1}1\right\|^p\right)^{1/p}
       \le C_{r,p}(b^{-1}+\beta^{-1/5}).                             \tag{3}
$$

The supremum is over both ranges of (2) in a fixed law.
Indeed at $t\ge 32 C_r$, the probability of
$\beta E/V\ge t$ is at most $\exp(-Vt/32)$.
Integrate this tail and use (2).

For the first-lift scalar law with probe $z=m$, (1)
therefore bounds a complete set of connected readings
of its joint quadratic on the specified directions.
Let $A_*(z)$ be (1) with $K_z$ replaced by
$(1+z)^{-1}1$. Write $[I]$ for the coefficient of
a fixed ordered monomial with $2j$ distinct Grassmann
coordinates, of which $a$ are fine-source coordinates
from $\zeta$. For $j\ge1$,

$$
 \boxed{\displaystyle
    \left|[I]\left(\log\mathbb E e^{A_U(z)}-A_*(z)\right)\right|
       \le C_{r,j} b^{-a/2}(b^{-1}+\beta^{-1/5})^j .}                \tag{4}
$$

The estimate holds for every fixed law above, on both
probe ranges. Indeed the even quadratics commute.
Factor out $e^{A_*}$ and expand the logarithm of
$\mathbb E\exp(A_U-A_*)$ at its unit constant.
Each term at degree $2j$ contains exactly $j$ quadratic
differences, distributed among finitely many expectations.
Each fine-source coordinate contributes $b^{-1/2}$
and every matrix difference costs (3) by Hölder.
The number of ordered partitions and pairings depends
only on $j$. This proves (4), including every induced
higher term in this restriction. In the analytic disk
the coefficient $[z^k]$ of the left-hand expression
inside absolute values costs the same bound times
$R^{-k}$ by Cauchy, **holding the probability fixed**.
When other physical laws are used the reading is a
gauge average of the indicated lifted coefficients.
The scalar of the lifted density is retained only in
its own law. No inserted physical density is identified
with that scalar.

## 3. Mixed derivative on the terminal conditioning

Now use the unrestricted physical gauge law at squared
mass $x=m^2$, with partition $Z_m$ and first coefficient
$P_2=[x] Z_m$. Use the variance $V(x;f)$ of the increment
proof with shared coordinates $W$, so it is unnormalized
by the scalar integral. Fix unit rows $F_i,F_j$ and
$f_k=[z^k] b^{-1}F_i K_z C^{-1}F_j^T$. The rows may be
measurable functions of $W$ alone, held fixed as the
mass varies. Let $h_0(W),h_1(W)$ now denote the means
of $f_k$ under $p_0,p_2$ on that fiber and $z_0(W),z_1(W)$
their masses. They are positive masses by (1) of the
increment proof and the prescribed vacuum lower bound.
For both laws the same scalar reading
$(-1)^k b^{-1}F_i C^{-1}F_j^T$ differs from $f_k$
in conditional second norm by at most

$$
            C_r R^{-k} b^{-1}(b^{-1}+\beta^{-1/5})                   \tag{5}
$$

by (3) and Cauchy. This bounds each conditional standard
deviation and the two mean displacements individually.
In particular $|h_1-h_0|$ is at most twice (5)
**on every terminal fiber**. The exact derivative (8)
of the increment proof therefore gives

$$
 \boxed{\displaystyle
       0\le \frac{V'(0+;f_k)}{P_2}
          \le C_r R^{-2k} b^{-2}(b^{-1}+\beta^{-1/5})^2 .}           \tag{6}
$$

The integral of the within-fiber term and the integral
of $z_1|h_1-h_0|^2$ each obey this bound after division
by $P_2$. The coefficient $p_2$ here keeps the physical
four-zero-mode term, even though $p_0$ vanishes on those
configurations. All quantities are integrated without
a pointwise inverse of $p_0$.

For the same conditioning the coefficient of $m^2$
in the normalized integrated variance of the actual
mass-dependent reading $b^{-1}F_i K_m C^{-1}F_j^T$
has modulus bounded by

$$
          C_r b^{-2}(b^{-1}+\beta^{-1/5})^2
                           \left(1+\frac{P_2}{Z_0}\right).
$$

Indeed apply (5) also to the variance and covariance
in the final formula of the increment proof, and use (6)
and the vacuum normalization derivative. This keeps the
unpaid physical susceptibility explicit. Conditioning on
the first coarse links and fine frames has a different
mixed term. The estimate there for a nonzero increment
does not yield (6) for that finer conditioning.
The uniform physical susceptibility bound and the full
restored terminal source remain open.

[Finite tests](check_overlap_terminal_variances_dec13.py)
verify both sides of the inverse identity, the massless
kernel case, mixed derivatives and all tested source orders.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
