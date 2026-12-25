# A positive inverse square with one end at arbitrary physical resolution

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D01.2 and C14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [the target and normalization](overlap_window_target_dec25.md)
on main **1594c826ca03c43c6e7fe4d46cfbca1a74007207**.
Fix the common physical period $d=3^i$ and an
observing level $s\ge0$. Write $V_s=(n_0dL^s)^4$.
Use the actual $12V_s$ by $12V_N$ matrix $B_s$ of
[probe §1](overlap_spectrum_probe_dec25.md),
blob **d9fcbd04b690074e25b9bf22aed17d3d929b0c4f**.
The gauge weight $d\mu$ includes the full conditional
laws of the histories. Use $p_0$ for the microscopic
Pfaffian, $\mathcal Z=\int p_0\,d\mu$ and $\mathbb E_0$
for expectation in this vacuum. Use $K=D^{-1}-1$
only where $p_0>0$. At a singular field use the
unmodified exterior coefficients. Put
$$
               q_N=a^4\|C_{N,0}\|/h^2
$$
on the two-dimensional charged block as in
[measures (1)](overlap_charged_measures_dec25.md),
blob **c95dc4d0c3ae2887d4650edd39ced0b3a5014bcc**.
This factor is prescribed by the physical bilinear
columns. No external wave is removed from $B_s$.

## 1. Selecting one coefficient

For chirality $\sigma$ let $f$ run over the first
coordinate of each ordered output spin pair at
every site and color of that chirality, pulled back
by $B_s$. Let $e$ run over the corresponding first
coordinates of the *opposite* chirality on the fine
lattice. Each line includes its partner $\bar f J_{\rm spin}$
or $\bar e J_{\rm spin}$ with the chiral sign of
[square (1)](overlap_division_square_dec24.md),
blob **d9abbdc1ba3f43b8fa719d4d302433128f12b480**.
The partner of the pullback is the pullback of the
partner, since $B_s$ is real and spin blind. For
$P(f,e)$ the undivided coefficient on both lines
define its positive integral, retaining the output
gauge data $A$ and a fine physical position $x$, by
$$
 \int Y(A,x)\,d\nu_{N,s,\sigma}
   =\frac{q_N}{\mathcal Z}\int
      \sum_{\substack{f,e\\\mathrm{output,\ fine\ lines}}}
           Y(A,x_e)P(f,e)\,d\mu .                                  \tag{1}
$$
Here $x_e$ is the site of $e$ in physical units,
and $A$ is the full history from $s$ to zero of
[density §3](overlap_mixed_density_dec25.md),
blob **d9614d156fe8705e2ec60d5159c7d216ebeb1789**.
The definition works also with the entire microscopic
history retained in place of $A$. Positivity holds
pointwise, also at rank changes.

For $Y$ depending only on $A$, and the fixed
reference history probability $d\lambda$ (Haar and
the reference tag and choice laws), one has
$$
       0\le\int Y\,d\nu_{N,s,\sigma}
                    \le C_{s,d}\int Y\,d\lambda\qquad(Y\ge0).
                                                                    \tag{2}
$$
Indeed the sum on $e$ with its multiplier $q_N$
is a **single** charge-two marked direction at
microscopic birth $N$ in density §1. Its numerical
reference vector, up to the line sign, is
$\|C_{N,0}\| C_{N,0}^{-1}e_{-\sigma}$ in
[transport (5)](overlap_charged_transport_dec25.md),
blob **78d58c4e625f6eebd70bb0d34e15bec3a3627bf3**.
Its norm is bounded independently of $N$.
The profile one is smooth on the torus. There
is no linear scalar by the quarter turn and
no higher preimage on this one argument. The
two remaining letters are output slots of the
**same centered ket**. Place the two marked
letters to their right in source order. The
permutation across both slots has positive sign.
No raw contact is restored between these slots
and the marked letters or inside either pair.
This gives exactly (1), by the common substitution
in [the target](overlap_window_target_dec25.md).
In particular there is no product of conditional
averages of the two row factors.

The absolute value of each of the $3V_s$ output
coordinates so selected is bounded by the norm
of that ket coefficient before the remaining
history is applied. Density (1)–(2) bounds it
in essential supremum at fixed $s,d$ on the
specified reference law. The remaining finite
conditional laws have bounded densities by
density (3) and its choice bounds. This proves
(2), first for bounded tests and then by monotone
convergence. For $s=0$ no later density is needed.
Equivalently one may take the reference at $s$
alone and the actual conditional laws below it
on the right, dropping the bound on their densities.

## 2. The positive square before gauge integration

At $p_0>0$ the two-line value is given by
[rows (1)](overlap_spectrum_rows_dec25.md),
blob **57833aec8ec8d3a8493595afdc023e2ffb623b5b**.
After summing the fine lines, it is $p_0\|fK\|^2$
for each $f$. The charge matrix is unitary on
each spin space, the two rows of a quaternionic
block have the same norm and $K$ reverses chirality.
Thus with $P_\sigma$ the output chirality projection
and $\|\cdot\|_{\rm HS}$ the Hilbert–Schmidt norm
in the counting metrics,
$$
 \begin{aligned}
 \int Y\,d\nu_{N,s,\sigma}
  &=\frac{q_N}2\mathbb E_0
       \left[Y\|P_\sigma B_s K\|_{\rm HS}^2\right]
       +\int_{p_0=0}Y\,d\nu_{N,s,\sigma},\\
 \boxed{\displaystyle
       q_N\mathbb E_0\left[Y\|B_s K\|_{\rm HS}^2\right]
                      \le 4C_{s,d}\int Y\,d\lambda}
       &\hspace{20pt}(Y=Y(A)\ge0).                                  \tag{3}
 \end{aligned}
$$
The singular term is the pushforward of the
restriction in (1). With two letters of each
chirality it can only come from two zero
coordinates of **each** chirality, by
[exterior (1)](overlap_spectrum_exterior_dec25.md)
and even complex dimension by quaternionic pairing. Omitting it in
the inequality is justified by its sign.
It has not been omitted in (1) or (2).

For a smooth scalar function of $x_e$ the same
selection uses that profile in density (2).
Consequently $\nu_{N,s,\sigma}$ tested with any
such profile converges in variation on $A$ on
the common selection of density §3 and measures §2,
including the convergent numerical reference
vectors there. By (2) and uniform approximation
this holds for every continuous profile. One
can also retain separately the restrictions to
$p_0=0$ and $p_0>0$ in the following weaker
statement. For each fixed continuous profile
their densities on $A$ are bounded in
$L^\infty(d\lambda)$ by (2) times its supremum.
Take a common weak star subsequence on countable
dense profile and $L^1(d\lambda)$ sets. These
exist by compactness of the torus and the
standard finite reference spaces (continuous
compact groups and finitely many product laws).
The uniform bound extends the limits to all
continuous profiles and all $L^1$ multipliers.
Their sum gives the preceding limit. No
microscopic density convergence on arbitrary
varying link tests is needed.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
