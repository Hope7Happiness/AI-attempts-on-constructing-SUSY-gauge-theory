# A simultaneous Gaussian bound on temporal link differences and translated strips

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Input main **9cc248044e78044d4f25d7c2b365d0b67b80a875**.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026.

## 1. A finite displacement of the crossing Gaussian

Use the two pure gauge probabilities $\mathbb P_{\rm g}$
of [the strip proof](long_strip_dec12.md) separately.
The four periods here are any integers at least four and
$\beta\ge1$. The fundamental link is a unit quaternion in
$\mathbb R^4$ with Euclidean norm $|\cdot|$. After cancelling
the same constant per face in numerator and denominator the
crossing weight on one transverse bond is

$$
 k(X,Y)=e^{-\beta|X-Y|^2/2}\frac{w(X^{-1}Y)}{w(1)} .
$$

Here $w=1$ on Wilson and $w$ is the [full convolution
square](../overlap_adjoint_20261205/gauge_weight.md) on
overlap. Thus $w(X^{-1}Y)/w(1)$ is a Gram kernel of unit
vectors, using the normalized translates of its convolution
factor in the second case. The exponent uses
$|X-Y|^2/2=1-\operatorname{Tr}_{\mathbf2}(X^{-1}Y)/2$.

Take one axis as time with period $n$ and transverse volume
$V_s$, so $V=nV_s$. In the pure integral set the temporal
links to identity except at the last gap, by successive
site gauge changes of Haar Jacobian one on the open time
chains. Keep the temporal holonomies at the last gap.
For each transverse positive bond $e$ and each open gap
$j=0,\ldots,n-2$, let $\Delta_{je}=X_{je}-X_{j+1,e}$
be the difference of the two link quaternions in this
gauge. For arbitrary fixed real four-vectors $t_{je}$,

$$
 \boxed{
 \mathbb E_{\rm g}\exp\!\left(
    \sum_{j,e\ \mathrm{open\ gaps,\ bonds}} t_{je}\cdot\Delta_{je}\right)
 \le
 \exp\!\left[
 \frac1{2\beta}\sum_{j,e\ \mathrm{open\ gaps,\ bonds}} |t_{je}|^2
       + C V_s(1+\log\beta)\right].}                                 \tag{1}
$$

All the increments may be tested at once. The last term
is the cost of restoring the Gauss projection. The bound
on a single short strip in the earlier proof has a smaller
projection cost. Our application needs the simultaneous
quadratic estimate in §3.

For the proof, the Gaussian kernel in the [derivative
calculation (8)](fan_rectangles_dec12.md) can equally be
written as the Gram kernel of the unit vectors

$$
      \phi_X(z)=(2\beta/\pi)\exp(-\beta|z-X|^2)
                           \quad\text{in } L^2(\mathbb R^4,d^4z).
$$

If $S_a f(z)=f(z-a)$, completing the square gives exactly

$$
 e^{t\cdot(X-Y)} e^{-\beta |X-Y|^2/2}
         =e^{|t|^2/(2\beta)}\langle\phi_X,S_{t/\beta}\phi_Y\rangle .
                                                                         \tag{2}
$$

In particular the displacement is a unitary on the Gaussian
factor for **each** bond separately. Tensor with the
unchanged collar vectors and take the tensor product over
all bonds. Include the square root of the transverse gauge
weight on each slice. Write $L$ for integration of a slice
function against this vector-valued function of the slice
with product Haar. Its square-integrable norm makes $L$
Hilbert–Schmidt. The unprojected positive transfer is
$A=L^*L$. For the open gap $j$ the tilted transfer is

$$
 B_j=\exp\!\left(\frac1{2\beta}
                 \sum_{e\ \mathrm{bonds}}|t_{je}|^2\right)
            L^*\left(\bigotimes_{e\ \mathrm{bonds}}
                           S_{t_{je}/\beta}\otimes1\right)L ,
$$

where each translation acts on its own Gaussian space.
By Schatten Hölder, with $\|\cdot\|_n$ the Schatten norm,

$$
 \|B_j\|_n\le
 \exp\!\left(\frac1{2\beta}\sum_{e\ \mathrm{bonds}}|t_{je}|^2\right)
 \|L\|_{2n}^2
 =
 \exp\!\left(\frac1{2\beta}\sum_{e\ \mathrm{bonds}}|t_{je}|^2\right)
 \|A\|_n .                                                            \tag{3}
$$

## 2. The one remaining Gauss average

Write $P$ for the orthogonal projection averaging all
transverse site rotations. It commutes with $A$ by the
invariance of the transverse weights and centrality of the
crossing convolutions. Integrating the remaining temporal
links gives $P A$ at the last gap. Consequently the
denominator is $Z_{\rm g}=\operatorname{Tr}P A^n$
in the cancelled convention. The numerator in (1) is
$\operatorname{Tr}(B_0\cdots B_{n-2} P A)$. We detail the
comparison needed for this many omitted projections.

Drop all crossing weights in one gap of $\operatorname{Tr} A^n$.
This increases the cyclic integral since every factor is
nonnegative and $k\le1$. The new one-gap transfer $A_0$
has crossing convolution equal to projection onto constants
on every bond. Each original convolution is positive by
(2) at zero tilt and the collar Gram representation. Its
constant eigenvalue is at least $c\beta^{-3/2}$ by the Haar
ball of radius $c'/\sqrt\beta$, using continuity at one
and $w(1)>0$. Thus by tensoring the operator inequalities
and applying the transverse multipliers on both sides,

$$
 P A_0 P=A_0,\qquad
 0\le A_0\le (C\beta^{3/2})^{3V_s} A .
$$

Taking the trace against $P A^{n-1}$ gives

$$
 Z_{\rm g}\le\operatorname{Tr}A^n
 \le\operatorname{Tr}A_0 A^{n-1}
 \le(C\beta^{3/2})^{3V_s}Z_{\rm g}.
$$

Use (3), $\|P A\|_n=Z_{\rm g}^{1/n}$ and the cyclic
Hölder inequality. This proves (1) for odd as well as
even periods. No transfer at a fermionic mass was used.

## 3. Any strip length and the full set of translates

Fix distinct axes, one transverse and the other time.
For the $1$ by $r$ rectangle based at $y$, take its
fundamental holonomy $U_{1\times r}(y)$ and let

$$
 X_r(y)=\frac\beta r|1-U_{1\times r}(y)|^2,\qquad
 H_h=\sum_{y\ \mathrm{sites}}X_r(y)\mathbf1_{\{X_r(y)\ge h\}}.
$$

For integers $1\le r\le n/2$ and real $h\ge0$,

$$
 \boxed{\log\mathbb E_{\rm g} e^{H_h/(32 r)}
    \le C V_s(1+\log\beta)+ C (V/r)e^{-h/8}.}                         \tag{4}
$$

Indeed fix the last gap and retain the rectangles avoiding
it. In the above gauge $X_r$ is the squared norm of
$\sqrt{\beta/r}$ times the telescoped sum of the $r$
increments on that bond. Group starts by their residue
modulo $r$ in the open time interval. Within a group the
sums use disjoint gap-bond coordinates, even when their
time endpoints coincide. If $S$ is any subset of a group,
multiply the normalized vector sums by independent real
standard Gaussian four-vectors times $\sqrt{2a}$ and
integrate the exponential of the dot products.
At fixed vectors the squared tilt in (1), divided by
$2\beta$, is $a$ times the sum of their squared norms.
Tonelli and the Gaussian integral give, for $0<a<1/2$,

$$
 \mathbb E_{\rm g} e^{a\sum_{y\in S} X_r(y)}
    \le e^{C V_s(1+\log\beta)}(1-2a)^{-2|S|}.
$$

At each site $(e^{X_r/8}-1)\mathbf1_{\{X_r\ge h\}}
\le e^{-h/8}e^{X_r/4}$. Expand the product of one plus
the left side over a group and apply the preceding bound
at $a=1/4$. For a group of size $l$ the cost is at most
$e^{C V_s(1+\log\beta)}(1+4e^{-h/8})^l$.
By Hölder over the $r$ groups the retained part at
exponent $1/(8r)$ costs in logarithm at most
$C V_s(1+\log\beta)+4(V/r)e^{-h/8}$. The retained part
is gauge invariant. Average its sum over all choices of
the omitted gap. Each rectangle is retained with fraction
$1-r/n\ge1/2$. Jensen proves (4), with room in the constant.

## 4. Bounds for use in transported inverses

Take the common side $N$, with $\beta/\log N$ in a compact
positive interval. Write $R=\lfloor\beta^{1/3}\rfloor$ and
$h=32(1+\log\beta)$. For each fixed $B>0$, with pure
exceptional probability at most $e^{-B V\beta^{-2/3}}$,
simultaneously for all axis orders and $1\le r<N$,

$$
 \boxed{\begin{aligned}
 \sum_{y\ \mathrm{sites}}|1-U_{1\times r}(y)|^2
       &\le C_B V (r/\beta+r^2\beta^{-5/3}),\\
 \sum_{\substack{y\ \mathrm{sites}\\ X_r(y)\ge h}}
                 |1-U_{1\times r}(y)|^2
       &\le C_B V r^2\beta^{-5/3}\qquad (r\le 2R).
 \end{aligned}}                                                       \tag{5}
$$

For the first line (4) directly gives $C_B V(r/\beta)
(1+r\beta^{-2/3})$ through $n/2$. Beyond $n/2$
use $C_B V r^2\beta^{-5/3}$, obtained by breaking the strip
into at most $C r\beta^{-2/3}$ strips of length at most
$\lfloor\beta^{2/3}\rfloor$ and applying Cauchy–Schwarz
to the product chords. Both applications of (4) use
Markov with log allowance $(B+1)V\beta^{-2/3}$.
The one-gap cost fits this allowance, as does the union
over orientations and lengths. At the large threshold
the term $(V/r)e^{-h/8}$ also fits. This proves the
second line. Reversals and changes of base conjugate or
invert the holonomies and leave all the sums unchanged.

[Finite checks](check_joint_strip_law_dec12.py) verify
(2), overlapping time endpoints, Gaussian products,
the seam count and the powers in (5).

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
