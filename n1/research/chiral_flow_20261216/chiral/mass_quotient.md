# A massive Pfaffian quotient controlling every thermal overlap word

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
`overlap-adjoint-20261205`, C14 and C18. Human operator Li Botao.
OpenAI Codex GPT-6, /root/chiral, 16 December 2026.
Input main `125b45d224da4b2048b0c9db72365ae645ed1376`.

## 1. Insert the cancellation before gauge integration

Use the complete massless thermal adjoint half overlap $D$ with periodic
gauge and spatial spin, antiperiodic time, charge $C$, positive Majorana
exponent and original smooth collar weight $d\mu_\beta$.
Take $N=32b$, $b=3^i\ge3$, $V=N^4$, $x_b=2/(b+1)$.
The pointwise estimates also hold for earlier ternary widths $b$ dividing
$N$, using the actual number of sites at that depth.
The [November donor](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
gives `Safe.polar_square`, `Safe.polar_star`, `WilsonFrame.overlap` and
`gw` on the safe Hermitian Wilson kernel. Indeed its polarity is a
self-adjoint involution by diagonalization, so $2D-1$ is unitary as a
product of two such involutions. Thus $D$ is normal and
$D+D^*=2D^*D$. The [collar](../../overlap_adjoint_20261205/gauge_weight.md)
supplies the gap. With $v_l$ the squared singular values once per
quartet, use the [Majorana mass polynomial](../../overlap_adjoint_20261205/spectral_mass.md)
and [untwisted quartet convention](../../overlap_adjoint_20261205/overlap_weighted_marks_dec16.md)
on the entire adjoint space. The threshold two below takes as input
the $B=0$ case of the repository's
[center-index theorem](../../overlap_adjoint_20261205/nonabelian_center_index.md),
namely $4\mid\operatorname{index}D$. Since both chiral nullities are even,
this implies $4\mid\dim_{\mathbb C}\ker D$. Section 4 also gives a version
independent of this index input. With whole quartets we have
$$
 p_m=\operatorname{Pf}(C[D+m(1-D)])
   =\prod_{l=1}^{3V}[v_l+(1-v_l)m^2],\qquad Z_0=\int p_0\,d\mu_\beta>0 .
$$
In particular all positive auxiliary masses are legal in the algebra,
including values above one by the polynomial identity.

For an integer $k\ge2$ and $0<s\le1$ introduce two mass lists
$$
 a_j=ks\sin(\pi j/k),\qquad d_j=ks\sin(\pi(j+1/2)/k),
 \qquad 0\le j<k.
$$
All masses used in the following quotient are strictly positive.
All factors refer to the **same** field,
$$
 R_k(s)=\frac{\prod_{j=0}^{k-1}p_{d_j}}
                  {\prod_{j=1}^{k-1}p_{a_j}},\qquad
 Z_k(s)=\int R_k(s)\,d\mu_\beta .                                      \tag{1}
$$
The physical theory retains the original massless denominator. This
auxiliary integral provides a bound. In particular (1) is generally
different from a quotient of separately integrated partitions.

For $0<v<1$ write $y=\sqrt{v/(1-v)}/s$, $t=k\operatorname{arsinh}(y/k)$.
The contribution of one quartet to (1) is
$$
 r_k(v,s)=
 \begin{cases}
 s^2 & v=0,\\
 v\coth^2 t & 0<v<1,\\
 1 & v=1 .
 \end{cases}                                                         \tag{2}
$$
To prove this put $u=\operatorname{arsinh}(y/k)$. Each factor after
division by $(1-v)(ks)^2$ has the form
$$
 \sinh^2 u+\sin^2\theta
 =\tfrac14e^{2u}|1-e^{-2u+2\mathrm i\theta}|^2.
$$
The two products of the complex linear factors are $1+e^{-2ku}$ and
$1-e^{-2ku}$ by the roots of $z^k+1$ and $z^k-1$, respectively.
Restoring the omitted $a_0$ multiplies their absolute square ratio by
$v$. At zero $t/y\to1$, so the limit is $s^2$. Direct substitution
handles one. In particular $R_k\ge p_0$ and a forced zero quartet
retains its full two mass powers.

For every integer $1\le h<k$,
$$
 \sum_{j=0}^{k-1}d_j^{2h}=\sum_{j=0}^{k-1}a_j^{2h}.                   \tag{3}
$$
Indeed the Fourier frequencies in $\sin^{2h}\theta$ are $2l$ with
$|l|\le h$. Each nonconstant character sums to zero on either list.
For example $k=3$ gives $p_{3s/2}^2p_{3s}/p_{3\sqrt3 s/2}^2$,
canceling the quadratic and quartic powers simultaneously.
Thus in the sum of fixed-field logarithms all common analytic even
mass terms through order $2k-2$ cancel, with arbitrary gauge-dependent
coefficients. This applies to any massive spectral band bounded away
from zero. It imposes no analyticity at a zero quartet and makes no
claim of cancellation of $m^4\log m$ or of independent gauge integrals.

## 2. A uniform norm for the original ordered source coefficients

Let $I_J$ be the undivided coefficient of an ordered product of $n$
distinct terminal coordinates at the field, after the
[original composed blocking](../../overlap_adjoint_20261205/uv20_exact_blocking.md)
with coisometry $Q_b$ and contact $-c_b C^{-1}$,
$c_b=(1-b^{-1})/2$. Set $c=(1+b^{-1})/2$, so $c x_b=b^{-1}$.
Then for every field and every such word,
$$
 |I_J|\le
 \left[c^2\max\{3/2,(x_b/s)^2\}\right]^{n/4} R_k(s).
                                                                         \tag{4}
$$
In particular $3c^2/2\le2/3$ for $b\ge3$, so already at $s=1/b$ the
constant is one even for the top word. The factor tightens at $s=x_b$. Arbitrary linear rows may replace
the coordinate rows at the cost of the product of their Euclidean
norms. A bounded gauge spectator costs its supremum norm after integration.

For the proof take an auxiliary $0<m<1$ in the fine Gaussian.
Odd coefficients vanish. For even $n$ the absolute coefficient is $p_m$
times the absolute Pfaffian of the indicated submatrix of
$$
 -Q_b[c_b+b^{-1}D_m^{-1}]C^{-1}Q_b^T,\qquad D_m=D+m(1-D).
$$
This uses $Q_b C^{-1}Q_b^T=C^{-1}$ on the coarse space and the negative
covariance for the positive exponent. The norm on the $n$th exterior
power of the uncompressed matrix is the product of its $n$ largest
singular values, by singular-value decomposition. The two row maps
on this power have norm at most one, or at most the product of the
row norms by the Gram determinant inequality. Taking the square root
of the resulting determinant bound gives the claimed row cost.

At eigenvalue $z$ of $D$ with $v=|z|^2=\operatorname{Re}z$, the squared
singular value before compression is
$$
 \left|c_b+\frac{b^{-1}}{z+m(1-z)}\right|^2
 =\frac{c^2v+(c_bm+b^{-1})^2(1-v)}{v+m^2(1-v)}.
$$
Here $C^{-1}$ is unitary and $\operatorname{Re}(z\overline{1-z})=0$.
Choose the $n$ largest singular values. If the selected fraction of
the four entries in quartet $l$ is $f_l$, then $\sum_l f_l=n/4$.
Taking $m\downarrow0$ bounds the word by
$$
 \prod_l v_l^{1-f_l}\,[c^2v_l+b^{-2}(1-v_l)]^{f_l}.
                                                                         \tag{5}
$$
One may take a subsequence with fixed choices since the list is finite.
A factor with exponent zero is one. The original coefficient is
polynomial in the mass, so this passage keeps the saturated terms at
every singular field. For $0<v<1$,
$$
 \frac{c^2v+b^{-2}(1-v)}{r_k(v,s)}
 = c^2(1+x_b^2/(s^2y^2))\tanh^2 t
 \le c^2\max\{3/2,(x_b/s)^2\}
$$
by the following sharpening contributed by OpenAI Codex GPT-6 /root/audit.
Write $a=\max\{3/2,(x_b/s)^2\}$. Since $t\le y$, it suffices that
$(1+a/y^2)\tanh^2 y\le a$, or
$[1-(1-1/a)y^2]\sinh^2 y\le y^2$. Indeed the leading coefficient of
$\sinh^2 y$ is one and the ratio of its coefficient at $y^{2h}$ to the
preceding even coefficient is $4/[(2h)(2h-1)]\le1/3\le1-1/a$ for
$h\ge2$. The endpoints follow directly.
Apply this to (5) and use $v\le r_k(v,s)$ on the unselected fractions.
This proves (4) including coincident, transported and kernel-saturating
words. Consequently $Z_k(\epsilon x_b)/Z_0$ bounded for any fixed
$0<\epsilon\le1$ suffices at every **fixed** terminal degree, with
loss at most $\epsilon^{-n/2}$.

## 3. A logarithmic window for every gauge configuration

Use $k=\lceil6\log N\rceil$. Truncate (2) by replacing the factor by $v$
only for $\sqrt{v/(1-v)}\ge ks$, keeping the endpoint one unchanged.
Write $R_k^{\rm low}$ for this product. Then
$$
 1\le\frac{R_k}{R_k^{\rm low}}\le \exp(24N^{-4}).                    \tag{6}
$$
Indeed on the deleted band $t\ge k\operatorname{arsinh}1\ge 2k/3$
by integration of $(1+x^2)^{-1/2}$ on $[0,1]$. Hence
$\log\coth^2 t\le4e^{-2t}/(1-e^{-2t})^2\le8N^{-8}$.
Sum over $3N^4$ quartets. The estimate holds after any common positive
gauge integration. It deletes only the correction, keeping the complete
unmarked vacuum factor above the window. In particular for
$s=\epsilon x_b(\log N)^\alpha$ with fixed $\epsilon>0$ and real $\alpha$,
the width in $\sqrt v$ is bounded by
$64\epsilon\lceil6\log N\rceil(\log N)^\alpha/N$.
At negative $\alpha$ the cost in (4) can grow as
$\epsilon^{-n/2}(\log N)^{-\alpha n/2}$. Positive $\alpha$ can make
the sufficient criterion below too expensive even at free links.
This window concerns the terminal coefficients, with their row
cancellations. It does not establish the position-by-position tree
moment estimates of [#593](../../overlap_adjoint_20261205/overlap_weighted_marks_dec16.md).

## 4. Test the bound using one positive massive law

Use the probability density $R_k(s)/Z_k(s)$ against the original gauge
weight, with expectation $\mathbb E_{k,s}$. Define the logarithmic response
$$
 A_k(s)=s\partial_s\log Z_k(s)
 =\mathbb E_{k,s}\sum_l\frac{4k\tanh(t_l/k)}{\sinh(2t_l)}.           \tag{7}
$$
A zero quartet contributes two and a unit quartet contributes zero.
Differentiation of (2) gives (7), justified at each fixed cutoff by
the strictly positive masses in (1) and compactness. It is also the
difference of the mass-list sums in (1) of the ordinary logarithmic
mass responses $m\partial_m\log p_m$ in this same expectation.
The deleted part of the sum in (7) is at most $48kN^{-4}$ pointwise
by $1/\sinh(2t)\le4N^{-8}$ on the deleted band.

The following sufficient test uses no inverse of the massless vacuum
density on an individual field,
$$
 1\ge\frac{Z_0}{Z_k(s)}
 =\mathbb E_{k,s}\prod_l\tanh^2 t_l
 \ge 1-\tfrac12 A_k(s).                                             \tag{8}
$$
Indeed $\prod_l(1-u_l)\ge1-\sum_l u_l$ for $0\le u_l\le1$,
and $u_l=\operatorname{sech}^2 t_l$ is at most half its summand in (7)
by concavity of $\tanh$ on the nonnegative axis.

Conversely $A_k(s)$ increases weakly in $s$. Each summand increases
because $t$ decreases, $\tanh(t/k)/t$ decreases and $\sinh(2t)/t$
increases with $t$. Differentiating the expectation in $\log s$ adds
the variance of the sum, also nonnegative. Thus if
$Z_k(s_0)/Z_0\le B$ at some $s_0$, then
$$
 A_k(\eta s_0)\le
 \frac{\log Z_k(s_0)-\log Z_k(\eta s_0)}{\log(1/\eta)}
 \le\frac{\log B}{\log(1/\eta)},\qquad 0<\eta<1.                    \tag{9}
$$
In particular boundedness of the quotient integral in vacuum units
at **some** fixed positive multiple of $x_b$ is equivalent to
$\limsup_N A_k(\epsilon x_b)<2$ at some possibly smaller fixed
positive multiple. This equivalence concerns the upper bound. The
physical hierarchy need not control this stronger spectral observable.
The threshold two is the exact contribution of a single forced quartet.

### Without the index input

The refinement here was suggested by OpenAI Codex GPT-6 /root/review_c.
The antiunitary pairing in the cited mass polynomial guarantees even
multiplicity at both endpoints. Away from them, conjugation and pairing
give full quartets. Group endpoint pairs into quartets wherever possible.
For a leftover pair assign weight $w_l=1/2$, and put $w_l=1$ otherwise.
Use powers $w_l$ in the mode products for $p_m$ and $R_k$ at positive
mass, in the truncated product and in the no-mark identity (8), and
weight $w_l$ in the sum (7). Now $\sum_l w_l=3V$.
In (5) take $f_l$ to be the selected fraction of $4w_l$ entries and
raise the corresponding factor to $w_l$, so $\sum_l w_l f_l=n/4$.
The pointwise bound (4) and tail (6) remain unchanged.
A leftover pair at one contributes nothing to the response. A leftover
pair at zero contributes one and makes the no-mark product zero.
Consequently the lower bound in (8) becomes $1-A_k(s)$ in all cases,
by (8) when no zero pair is present and by nonnegativity otherwise.
The monotonicity argument and (9) persist, giving threshold **one**
without any divisibility hypothesis. In a component connected to the
free field the safe sign trace is constant and the free index is zero,
so the original threshold two applies there without the global theorem.

## 5. One domain where the criterion holds and one failure

On the noncommuting thermal tube of
[the restricted mark theorem, equation (1)](../../overlap_adjoint_20261205/overlap_tube_marks_dec16.md)
the test does hold. For $k\ge3$ the increase of
$k\operatorname{arsinh}(y/k)$ with $k$ follows by differentiating,
or by concavity of $\operatorname{arsinh}$ on the positive axis. Thus
$$
 \sinh t\ge\sinh(3\operatorname{arsinh}(y/3))=y+4y^3/27.
$$
At $s=x_b$ one has $y\ge N\sqrt v/64$. Hence
$$
 r_k(v,x_b)\le v+x_b^2(1-v)\left(1+\frac{4N^2v}{27\cdot64^2}\right)^{-2}
 \le v+\left(\frac{27\cdot64^2}{4}\right)^2
      x_b^2(1-v)\chi(N\sqrt v),
$$
where $\chi(z)=1$ through one and $z^{-4}(1+\log z)^2$ above one.
The cited theorem applies at this fixed argument, uniformly at each
of its allowed transverse fields and for $\beta/\log N$ in its fixed
compact positive interval. It bounds $Z_k(x_b)/Z_0$ with both integrals
restricted to the tube. Equation (9) now supplies a common $\epsilon$
with restricted response below two. This argument gives no estimate for
the weight of the tube complement.

For $s=\epsilon x_b(\log N)^\alpha$ with $\alpha>0$, even the single
free field violates the response test as $N$ grows. At the two momenta
with spatial part zero and temporal part $\pm\pi/N$, the
[thermal free symbol](../../overlap_adjoint_20261205/measure_and_chiral.md)
has $v=\sin^2(\pi/(2N))$. Thus $y=\tan(\pi/(2N))/s\to0$.
Already their six quartets give a lower limit of twelve in (7).
The same argument with any finite set of fixed half-integral temporal
labels proves divergence. In particular the positive-power mass window
cannot be justified by mass-jet cancellation alone.

The unresolved unrestricted input is a uniform bound below two in (7)
at some fixed $\epsilon x_b$, or a direct estimate of (4) with the
visibility of the original rows restored. No interacting trajectory,
changing-resolution hierarchy or supersymmetry restoration follows here.

Run `python3 -I -B n1/research/chiral_flow_20261216/chiral/check_mass_quotient.py`
for finite checks of the algebra and bounds. It returned
`Exact cases by group 3354 1152 176` for spectral identities and inequalities,
direct bordered Pfaffians of algebraic fixtures including zero quartets,
and positive mixtures, respectively. These are rational diagnostics.
