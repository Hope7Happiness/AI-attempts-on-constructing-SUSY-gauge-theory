# A lower bound for every centered overlap pair on the thermal grid

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, derivation
and diagnostics. 12 December 2026, Los Angeles.
Input main **8df77dd2545b8dd2a37a0cc63685adc439a09f75**.

## 1. The sign of the sum over temporal aliases

Use the [free November half overlap](free_anchor.md)
**a6630ce6ec7a0ac0f3a639699374b2165152c787** and the
[composed increasing-coordinate map](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**.
The fine period is $N=32\cdot3^i$, the cell width is
$b=3^h$ for $0\le h\le i$, and $n=N/b$. Space is periodic,
time antiperiodic for spin and periodic for gauge.
Take identity links initially.

For the terminal momentum $p$ in the principal cube,
write $K=Q_b(D^{-1}-1)Q_b^T$ for the centered compression.
The temporal component of $p$ is an odd multiple of $\pi/n$.
Every singular value at $p$ obeys

$$
 \boxed{\displaystyle
  \frac{64}{\pi^{12}}|p_4|(\pi-|p_4|)
    \le \sigma(b^{-1}K(p))\le \frac{C}{|p|}.}                       \tag{1}
$$

In particular the least value is at least $c/n$, even on
the faces and edges of the spatial momentum cube.

By [the two-ended free symbol](mesoscopic_gluino_spectrum.md)
**9ce031a5af9b053d1c4de42bf4c3ec354421f937**, the fine
momenta $k$ with $bk=p$ modulo $2\pi$ enter with weights

$$
  \prod_{\mu\ {\rm axes}}
   \left[\frac{\sin(p_\mu/2)}{b\sin(k_\mu/2)}\right]^2 .
$$

Use the continuous value one when both arguments vanish.
The weights sum to one. With
$a=-1+\sum_{\mu\ {\rm axes}}(1-\cos k_\mu)$ and
$\omega=(a^2+\sum_{\mu\ {\rm axes}}\sin^2 k_\mu)^{1/2}$,
the fine centered symbol is $-i\gamma\cdot\sin k/(\omega+a)$.
The dot is the Euclidean Clifford contraction. This follows
by multiplying the inverse of
$[1+(a+i\gamma\cdot\sin k)/\omega]/2$ by its conjugate
numerator. The denominator is positive since $\sin k_4\ne0$.
The fine norm is at most $C/|k|$, so the upper bound follows
from $b|k|\ge|p|$. The squared norm of the real four-vector
multiplying $-i\gamma$ is the common squared singular value,
by the Clifford relations. It suffices to bound its temporal
component away from zero.

Take $P=p_4\in(0,\pi)$. Changing the sign of $p_4$ reverses
the time component by relabeling. Fix the spatial alias, set
$s=\sum_{\mu\ {\rm spatial\ axes}}(1-\cos k_\mu)$ and
$A=\sum_{\mu\ {\rm spatial\ axes}}\sin^2 k_\mu$.
At temporal angle $u$,

$$
 a=s-\cos u,\qquad
 \omega=\sqrt{1+A+s^2-2s\cos u}.
$$

Thus $\omega+a$ increases on $(0,\pi)$ and

$$
 \frac{\sin u}{\sin^2(u/2)(\omega+a)}
             =\frac{2\cot(u/2)}{\omega+a}
$$

is positive and strictly decreasing there.
For $b\ge3$ write $m=(b-1)/2$ only for the number of
negative temporal aliases. The ordered positive angles
$u_j=(P+2\pi j)/b$, $0\le j\le m$, and the magnitudes
$v_j=(2\pi(j+1)-P)/b$, $0\le j<m$, interlace,

$$
                u_j<v_j<u_{j+1},\qquad u_m<\pi .
$$

Each pair $u_j,-v_j$ has a positive time contribution,
and $u_m$ is left over with positive sign. This works
for every spatial alias. Keep just the first pair at
$k_\mu=p_\mu/b$ on the three spatial axes.

There $s\le3\pi^2/(2b^2)$, $s\le6$, $A\le2s$ and
$\cos u_0\ge0$. At $u_0$ the inequality
$\sqrt{1+x}\le1+x/2$ gives

$$
  \omega+a\le 5s+u_0^2/2\le8\pi^2/b^2 .
$$

Also

$$
 \cot(u_0/2)-\cot(v_0/2)
   =\frac{\sin((\pi-P)/b)}{\sin(u_0/2)\sin(v_0/2)}
   \ge \frac{4b(\pi-P)}{\pi^2 P}.
$$

Use $\sin(P/2)\ge P/\pi$, the spatial weight at least
$(2/\pi)^6$ and the larger denominator at $v_0$.
The scaled component is at least

$$
 \left(\frac2\pi\right)^6
 \frac{2P^2}{\pi^2 b^3}\frac{b^2}{8\pi^2}
                     \frac{4b(\pi-P)}{\pi^2P}
 =\frac{64}{\pi^{12}}P(\pi-P).
$$

For $b=1$ use $\omega+a\le14$ and
$\sin P\ge2P(\pi-P)/\pi^2$. This proves (1).

## 2. A common field in each prescribed terminal fiber

Fix $n=32$, $r=12n^4$, $l=r/4$ and $x_b=2/(b+1)$.
Keep the positive exponent and the undivided coefficients
$p_{2j}^{Q_b}=[x^{2j}]p(xQ_b^TQ_b)$ of
[the massless polynomial (1)–(2)](terminal_quadratic_response.md)
**9fc9350c7efc6f221c0be465f6d83882d2768f81**.
In particular $p_0$ is the vacuum Pfaffian. Prescribe
arbitrary straight fundamental products $W$ at the terminal
spacing. On identity links make the
[thin-line change (1), (4)](thin_terminal_lines.md)
**4d86bcbcf620442b7eed937caa3d8faf03285e17** with
$d=\lceil\sqrt b\rceil$. Namely place the exponential of
one $d$th of a traceless anti-Hermitian logarithm of each
target on the last $d$ bonds of that line, using norm at
most $\pi$ for the logarithm. This gives one field $U'$
in the fiber, inside the original collar for all large $N$.
Use primes for its operators. Uniformly over $W$,

$$
 \boxed{\begin{aligned}
 & c_r\le x_b^{2j}p_{2j}^{Q_b}(1)/p_0(1)\le C_r,\\
 &\left|\log
      \frac{p_{2j}^{Q_b}(U')}{p_{2j}^{Q_b}(1)}\right|
                       \le C_r b^{-1/4},\qquad 0\le j\le l .
 \end{aligned}}                                                       \tag{2}
$$

Indeed the free thermal gap is at least $c/N$, so (4)
of the thin-line estimate gives
$\|(D'-D)D^{-1}\|\le C d^{-3/4}$. The Neumann series gives
$\|(D')^{-1}-D^{-1}\|\le C N d^{-3/4}$. Moreover
$\|Q_b'-Q_b\|\le C\sqrt{d/b}$ since affected sites must
reach the last $d$ layers on some axis. Expanding the
two outer maps and the inverse by differences yields

$$
     b^{-1}\|K'-K\|
        \le C_r(d^{-3/4}+\sqrt{d/b})\le C_r b^{-1/4}.
$$

For an invertible fine field the centered polynomial
divided by its vacuum value is the product of
$1+x^2\sigma_i(K)^2$ over $l$ terminal quartets, counting
one singular value from each group of four. This is (2)
of the terminal polynomial with empty kernel. By (1),
each $x_b\sigma_i(K)$ on the free field is between two
fixed strictly positive constants. This proves the first
line of (2). The singular value perturbation bound gives
the same bounds with enlarged constants for the ordered
primed list. Each product of $j$ squared frequencies
changes by a factor between $\exp(\pm C_r b^{-1/4})$,
as does its positive sum over $j$-element subsets.
Use (1) of the thin-line estimate for the remaining
vacuum factor. This proves the second line.

For later use, the ordered singular values of $D'$ are
between $1-Cd^{-3/4}$ and $1+Cd^{-3/4}$ times their
free counterparts, by the relative operator bound.
Thus their count through $u>0$ is at most $C V u^4$,
$V=N^4$, by [the thermal grid §2](../joint65_20261211/thermal_mass_response_dec12.md)
**8ce6b397e8c87036f9fdb1c252c96a0a04980f4c**.
The constants in (2) are for the fixed terminal period.
The all-degree lower bound is at a common seed on each
fiber. Its gauge integral requires a separate estimate.

[Finite tests](check_overlap_terminal_aliases_dec13.py)
check the temporal order, the exact rational inequalities
used in pairing, the quartet products and the changed paths.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
