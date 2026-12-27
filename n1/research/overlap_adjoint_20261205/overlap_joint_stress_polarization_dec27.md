# Vector continuation from a common displacement of the two reflected insertions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input main **6de947949c5d315ea0881985a37ab59bda31f45f**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the November estimates of §§7–16 and 118–120 used
in the common schedule, in particular Proposition 118.6
and Lemma 118.7 on pp. 954–955, and the cited adjoint
inputs. Use the massless SU(2) adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin in all four
directions, zero angle with trivial imposed center, all
saturated terms and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

* [Outer (1) and §1](overlap_full_action_outer_dec26.md)
  **f6e016a76ac6be44a09e20404bb25294e8abe6dc**.
* [Local §4](overlap_diagonal_density_local_dec26.md)
  **35515869cc1bde938293cc00fcd9a11ad9090df2**.
* [Space (1)–(3)](overlap_joint_covariance_space_dec27.md)
  **dcce0ee26b06aea69c6e367e3b429ebc3ff73e83**.

## 1. A Hilbert space lemma

Use the scalar product antilinear in its first
argument as in Outer (1). Let $v$ be a continuous
map of a real open interval $I$ into a complex
Hilbert space. Suppose that for each $s\in I$
the function
$$
        K(s,u)=\langle v(s-u),v(s+u)\rangle                         \tag{1}
$$
for sufficiently small real $u$ has a holomorphic
extension in $u$ to $|\operatorname{Im}u|<d$
with $d>0$. Require joint continuity there on
real $s$ and complex $u$, and agreement in (1)
locally uniformly about the real diagonal,
meaning on an open real neighborhood of
$I\times\{0\}$. We do not assume smoothness
in $s$.

**Lemma.** The vector $v$ has a single-valued
holomorphic extension to $\operatorname{Re}z\in I$,
$|\operatorname{Im}z|<d$, with
$$
            \boxed{\|v(s+\mathrm i t)\|^2=K(s,\mathrm i t).}        \tag{2}
$$
In particular a bound on the right gives the
vector bound without any loss from continuation.

## 2. The real analytic germ

Work first on an arbitrarily small interval
about a chosen $s_0\in I$. Choose a closed
interval about it so small that points $x,y$
there have midpoint $s$ and half difference
$u=(y-x)/2$ in the real agreement region.
There are uniform Cauchy estimates on
$\partial_u^j K$ there of the form
$C^{j+1} j!$ by compactness. Choose real
smooth cutoffs $\chi_n$ supported in the
interval and one on a smaller common interval
about $s_0$, with
$$
   0\le\chi_n\le1,\qquad
   \|\chi_n^{(j)}\|_\infty\le(Cn)^j,\qquad 0\le j\le 2n .
$$
For instance convolve an interval indicator
with $2n$ nonnegative smooth kernels of unit
integral and radius $c/n$ with $c$ fixed
small. Put each derivative on a different
kernel, using its $L^1$ derivative norm.

Write $V_n(p)=\int e^{-\mathrm i p x}\chi_n(x)
v(x)\,dx$. Its squared norm is
$$
   2\int e^{-2\mathrm i p u}
       \chi_n(s-u)\chi_n(s+u)K(s,u)\,ds\,du .
$$
Integrate by parts $2n$ times in $u$ **only**.
Leibniz and the uniform estimates give
$$
       \|V_n(p)\|\le C\min\{1,(Cn/|p|)^n\}.                         \tag{3}
$$
The bound at zero uses the first alternative.
For derivative order $j$ take $n=j+2$ and
integrate $|p|^j$ times (3), splitting at
$Cn$. The result is at most $C'(Cn)^{j+1}$
after increasing constants. Therefore Fourier
inversion gives a smooth vector on the smaller
interval with $j$th derivative bounded by
$C_1^{j+1}j!$. The bound follows for instance
from $j!\ge(j/\mathrm e)^j$ for $j\ge1$.
This proves real analyticity at every $s_0$.
In particular (1) now has a jointly analytic
extension near $(s_0,0)$ by expanding each
vector and conjugating the scalar coefficients
in the first slot for complex arguments.

## 3. Propagating analyticity of the midpoint

The next step is needed because (3) alone
gives no radius comparable to $d$. Take
a closed interval $[s_0-b,s_0+b]$ and
$r>0$ small enough that the extension just
proved is holomorphic near this interval
in $s$ for $|u|\le r$. It agrees with the
given extension on real $s$ by uniqueness
in $u$. Consider the ordinary Fourier
coefficients $a_n(u)$, $n\in\mathbb Z$,
of the periodic function
$$
             \theta\longmapsto K(s_0+b\cos\theta,u).
$$
They are holomorphic on the entire strip in
$u$ and locally uniformly bounded there,
independently of $n$. For $|u|\le r$ there
are $C,c>0$ with $|a_n(u)|\le C e^{-c|n|}$,
by shifting the $\theta$ integral a small
distance in the appropriate imaginary
direction, uniformly on that disk.

Fix $|t_0|<d$. These exponential bounds
propagate, with possibly smaller exponent,
to some neighborhood of $\mathrm i t_0$.
Indeed cover the segment from $0$ to
$\mathrm i t_0$ by a finite chain of disks
of common radius $h\le r$ and center spacings
at most $h/2$, with the concentric disks of
radius $2h$ in a compact part of the strip.
At the next center the disk of radius $h/2$
lies in the preceding disk. The three-circles
inequality at $h/2,h,2h$ gives the geometric
mean of the preceding exponential bound and
the uniform bound, halving the exponent.
Only positivity of the final exponent is
needed.

The Fourier series now converges normally
on a complex neighborhood of $\theta=\pi/2$
and $u=\mathrm i t_0$. For real $\theta$
it is the original continuous function by
Fourier uniqueness. Invert $s=s_0+b\cos\theta$
there. Thus $K$ is jointly holomorphic near
every $(s_0,\mathrm i t_0)$ and these germs
agree by uniqueness from real $s$. No bound
on the size of the new neighborhood uniform
in $d$ was used.

## 4. Polarization and continuation of the vector

For each $z$ in the rectangle of the lemma
the function of $w_1,w_2$
$$
     K\left(\frac{w_1+w_2}{2},\frac{w_2-w_1}{2}\right)              \tag{4}
$$
is now holomorphic near $(\bar z,z)$. Near
the real interval it is
$\langle v(\bar w_1),v(w_2)\rangle$ by (1).
For any germ of $v$ continued with this
identity to $z$, the coefficient of
$(w_1-\bar z)^n(w_2-z)^n$ in (4) equals
$$
                 \big\|v^{(n)}(z)/n!\big\|^2 .
$$
On a compact path in the rectangle, finitely
many neighborhoods of §3 give a common
polydisk radius $\delta>0$ about its paired
points $(\bar z,z)$ and a finite bound $M$
there, by shrinking the neighborhoods.
Cauchy's estimates give
$\|v^{(n)}(z)/n!\|\le\sqrt M\,\delta^{-n}$.
Thus its Taylor series continues the vector
at every such step by a radius independent
of the step. The polarized identity continues
on the smaller polydisk by uniqueness, since
it holds as a germ. Taking successive steps
of length less than $\delta/2$ continues the
vector along any path. The rectangle is simply
connected, hence the continuation is single
valued by the monodromy theorem, applied
also to scalar pairings. Taking
$w_1=\bar z,w_2=z$ proves (2).

This argument will be used with $s$ the
Euclidean translation of **one** distant
insertion on a positive-side product.
In the reflected pairing the two occurrences
then move oppositely in $s$. In contrast,
$u$ moves both occurrences in the same
physical direction. Only this last movement
needs a spectral estimate initially. The
proof does not assume analytic dependence
on arbitrary displacements within a completed
coincident cluster.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
