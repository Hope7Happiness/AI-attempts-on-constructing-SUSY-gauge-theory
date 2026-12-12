# Exact spatial moments of the complete free overlap kernel at every level

Issue #305; task overlap-adjoint-20261205; route adjoint_overlap.
Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
/root/wilson_research. The parent agent supplied the explicit Fourier
summation constant 55 and independently checked the regular denominator.
A separate review is required before acceptance. No score change is
requested.

Input research: commit 0ae32e7b874cee486488de96dfae989af05de275 in
lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory.
The source paths in the following table are relative to
n1/research/overlap_adjoint_20261205/claude_donor_transfer/.

| Source | Immutable Git blob | Input used |
|---|---|---|
| blocked_art_safe.md | f32c6afd4918e3c49d92a965203223659535f0d1 | Exact full free overlap symbol, alias weights, and blocking normalization |
| blocked_art_uniform_safe.md | f674458857ff5be0d20a7c76f625d06a6b1251f0 | Section 2: exact zero-alias algebra; section 8: the literal infinite-level symbol |
| along_levels_uniform.md | 3d893c5f06cc0274f81a954093c9cb7c2a6fd40c | Existing analytical antecedent: Theorem U(a),(e), section 2, and equation (5.2) |

Theorem U of the Claude-authored along_levels_uniform.md already proves
a uniform holomorphic strip and qualitative moments independently of
the numerical T7 certificate. Its Theorem T also proves qualitative
curved existence. The present note is an independent proof by explicit
real derivative bounds and Parseval; it is not a first existence result
or a new qualitative gate closure. The stronger holomorphic conclusion
of that antecedent is not used as a premise below.

All aliases, all four spinor coordinates, and all three adjoint-color
coordinates remain. The formulas below use whole spinor matrices; the
free color factor is the identity. The alias sum is never cut off.

## Statement

For the original symbols in the sources, including their continuous
values at zero momentum,

\[
\sup_{b\in\{1,3,9,\ldots\}\cup\{\infty\}}
\sup_{p\in\mathbb T^4}
\|\partial^\alpha\varepsilon_b(p)\|_{\mathrm{HS}}<\infty
\qquad\text{for every fixed }\alpha.
\tag{1}
\]

Here \(\mathbb T^4\) is the real momentum cube with opposite faces
identified, \(\alpha=(\alpha_1,\alpha_2,\alpha_3,\alpha_4)\) lists the
nonnegative derivative orders, \(|\alpha|=\sum_\mu\alpha_\mu\), and
\(\|A\|_{\mathrm{HS}}^2=\operatorname{tr}(A^\dagger A)\) is the norm of
the complete spin-and-color matrix. This is an assertion about each
fixed derivative order, not a claimed bound on its growth with that
order.

The lattice norms used below are
\(|z|_1=\sum_\mu|z_\mu|\),
\(|z|_2=(\sum_\mu|z_\mu|^2)^{1/2}\), and
\(|z|_\infty=\max_\mu|z_\mu|\).

In particular the original Fourier coefficients

\[
E_b(z)=(2\pi)^{-4}\int_{[-\pi,\pi]^4}
\varepsilon_b(p)e^{-ip\cdot z}\,dp
\]

obey the exact, level-independent conclusion

\[
\boxed{\quad
\sup_{b\in\{1,3,9,\ldots\}\cup\{\infty\}}
\sum_{z\in\mathbb Z^4}(1+|z|_1)^2\|E_b(z)\|<\infty .
\quad}
\tag{2}
\]

No numerical complex-strip enclosure is an input. In particular, this
proof does not import the decimal values of the moments or the explicit
plaquette threshold asserted in section 6 of blocked_art_uniform_safe.md.

## 1. Bounds for every alias-weight derivative

For finite odd \(b\), retain the centered alias set
\(\{-(b-1)/2,\ldots,(b-1)/2\}^4\), the source normalization
\(\theta_b=2/(b+1)\), and

\[
t_n=\frac{p+2\pi n}{b},\qquad
w(t_n)=\prod_{\mu=1}^4
\left[
\frac{\sin(p_\mu/2)}
{b\sin((p_\mu+2\pi n_\mu)/(2b))}
\right]^2.
\tag{3}
\]

Every removable scalar zero in (3) has its continuous value. For a
single coordinate, every nonnegative integer \(j\), and every allowed
alias coordinate, we prove

\[
\left|
\frac{d^j}{dp^j}
\left[\frac{\sin(p/2)}
{b\sin((p+2\pi n)/(2b))}\right]^2
\right|
\le
\frac{9\,4^j(j+1)!}{(1+|n|)^2},
\qquad -\pi\le p\le\pi.
\tag{4}
\]

For \(n\ne0\), put \(q=p+2\pi n\) within this calculation. The centered
range gives

\[
\pi(2|n|-1)\le |q|\le b\pi,\qquad
|b\sin(q/(2b))|\ge |q|/\pi\ge1.
\tag{5}
\]

The sine inequality in (5) follows from concavity on
\([0,\pi/2]\). Every positive-order derivative of
\(b\sin(q/(2b))\) has absolute value at most
\(2^{-j}b^{1-j}\le1\).

For any nonzero scalar function whose absolute value is at least one
and whose positive-order derivatives are bounded by one, differentiating
its product with its reciprocal proves inductively that its reciprocal
has \(j\)-th derivative bounded by \(j!2^j\) times the reciprocal's
absolute value. The induction uses the exact inequality

\[
\sum_{r=1}^{j}\frac1{2^r r!}\le1.
\]

The product rule then bounds the \(j\)-th derivative of its reciprocal
square by \((j+1)!2^j\) times its reciprocal square. Each derivative of
\(\sin^2(p/2)=(1-\cos p)/2\) has absolute value at most one. Thus the
left-hand side of (4), when \(n\ne0\), is bounded by

\[
\frac{2^{j+1}(j+1)!}{|b\sin(q/(2b))|^2}
\le
\frac{2^{j+3}(j+1)!}{(1+|n|)^2}
\le
\frac{9\,4^j(j+1)!}{(1+|n|)^2}.
\tag{6}
\]

The first product-rule bound uses
\(\sum_{r=0}^j(2^r r!)^{-1}\le2\); the second uses
\((1+|n|)/(2|n|-1)\le2\).

For \(n=0\), the ratio before squaring in (4) is exactly

\[
\frac{\operatorname{sinc}(p/2)}
{\operatorname{sinc}(p/(2b))},
\qquad
\operatorname{sinc}(x)=\int_0^1\cos(tx)\,dt.
\tag{7}
\]

The integral defines its value at \(x=0\) and every derivative there.
The denominator in (7) is at least \(2/\pi>1/2\); its derivatives and
the numerator's derivatives are bounded by one. The reciprocal product
identity now gives the bound \(2j!4^j\) for the denominator's reciprocal.
The product with the numerator has \(j\)-th derivative bounded by
\(3j!4^j\), because
\(2\sum_{r=0}^j(4^r r!)^{-1}\le 8/3\le3\).
Squaring yields \(9(j+1)!4^j\), proving (4) also for \(n=0\).

Consequently,

\[
|\partial^\alpha w(t_n)|
\le
9^4\,4^{|\alpha|}
\prod_{\mu=1}^4(\alpha_\mu+1)!
\prod_{\mu=1}^4(1+|n_\mu|)^{-2}.
\tag{8}
\]

This includes aliases with some zero coordinates, even when the
corresponding \(p_\mu=0\). It also includes the extreme centered aliases
at \(p_\mu=\pm\pi\): the denominator in (5) then has absolute value \(b\),
so there is no endpoint singularity. Finally,

\[
\sum_{n\in\mathbb Z^4}
\prod_{\mu=1}^4(1+|n_\mu|)^{-2}
\le
\left(1+2\sum_{m=1}^\infty\frac1{m(m+1)}\right)^4
=81.
\tag{9}
\]

## 2. The complete nonzero-alias sum is uniformly smooth

Use the source's functions

\[
\kappa(t)=\sum_\mu(1-\cos t_\mu)-1,\qquad
\omega(t)^2
=1+2\sum_{\mu<\nu}(1-\cos t_\mu)(1-\cos t_\nu),
\qquad
g(t)=\frac{\sin t}{\omega(t)+\kappa(t)}.
\tag{10}
\]

The positive real square root satisfies \(\omega\ge1\). The denominator
\(\omega+\kappa\) can vanish on the real principal cube only at \(t=0\):
vanishing requires every \(\sin t_\mu=0\) and \(\kappa\le0\), and a
nonzero corner with \(r\ge1\) coordinates equal to \(\pm\pi\) has
\(\kappa=2r-1>0\).

For each fixed derivative order the following finite bound holds:

\[
\sup_{\substack{t\in[-\pi,\pi]^4\\t\ne0}}
|t|_2^{\,1+|\alpha|}
\|\partial^\alpha g(t)\|_2<\infty .
\tag{11}
\]

Here is the local proof of (11), including the derivative order at the
pole. In the ball \(|t|_2\le1/2\), rationalization gives

\[
g(t)=
\frac{(\omega(t)-\kappa(t))\sin t}
{\sum_\mu\sin^2t_\mu},
\qquad
\sum_\mu\sin^2t_\mu\ge\frac4{\pi^2}|t|_2^2.
\tag{12}
\]

Every derivative of order \(j\) of the denominator in (12) is bounded
by a finite constant times \(|t|_2^{2-j}\). For \(j=0,1\) this follows
from \(|\sin t_\mu|\le|t_\mu|\); for \(j\ge2\) all derivatives are
bounded trigonometric functions and \(|t|_2^{2-j}\ge1\). Differentiating
the reciprocal identity inductively therefore bounds every derivative
of order \(j\) of its reciprocal by a finite constant times
\(|t|_2^{-2-j}\).

The numerator is smooth, vanishes at zero, and has bounded derivatives
on this ball. Its derivative of order \(j\) is bounded by a finite
constant times \(|t|_2^{1-j}\): use its zero and the mean-value formula
when \(j=0\), bounded first derivatives when \(j=1\), and
\(|t|_2^{1-j}\ge1\) for higher orders. The full product rule now gives
\(|t|_2^{-1-j}\) for every derivative of \(g\).
On the compact region \(|t|_2\ge1/2\), (10) is real analytic with
nonzero denominator; all the derivatives there are bounded. This proves
(11) on the entire closed cube, including all its faces.

Retain the *whole* nonzero-alias remainder from the source:

\[
\rho_b(p)=\frac1b\sum_{n\ne0}w(t_n)g(t_n).
\tag{13}
\]

The sum in (13) is over every nonzero centered alias. For each of them
\(|p+2\pi n|_2\ge\pi\). The chain rule and (11) give exactly

\[
\partial_p^\alpha\!\left[b^{-1}g((p+2\pi n)/b)\right]
=b^{-1-|\alpha|}(\partial^\alpha g)((p+2\pi n)/b),
\tag{14}
\]

whose norm is bounded by the finite constant in (11) times
\(|p+2\pi n|_2^{-1-|\alpha|}\). This is uniform in \(b,p,n\).
Combining (14), all terms of the product rule, (8), and (9) proves

\[
\sup_b\sup_{p\in[-\pi,\pi]^4}
\|\partial^\alpha\rho_b(p)\|_2<\infty
\quad\text{for every fixed }\alpha.
\tag{15}
\]

Neither a coordinate zero nor a cutoff endpoint changes this argument:
the weight factors are already covered by (4), and the nonzero
four-vector \(p+2\pi n\) remains at least distance \(\pi\) from zero.

For each fixed nonzero \(n\), the complete summand and all of its
derivatives converge uniformly on the closed cube as \(b\to\infty\).
For the vector factor this follows by rationalizing as in (12):

\[
\frac1b g((p+2\pi n)/b)
\longrightarrow
2\,\frac{p+2\pi n}{|p+2\pi n|_2^2}.
\tag{16}
\]

After dividing the denominator by \(b^{-2}\), it tends to
\(|p+2\pi n|_2^2\ge\pi^2\); all factors are smooth in \(1/b\) near
zero. The weight factors converge, with all their derivatives, to

\[
\prod_\mu
\left[\frac{2\sin(p_\mu/2)}{p_\mu+2\pi n_\mu}\right]^2,
\tag{17}
\]

where the zero-coordinate ratios have the sinc interpretation (7).
Extend each finite summand by zero outside its centered alias set.
The summable derivative majorant (8), (14) is independent of that set.
First control its infinite tail by (9), and then take the limit of
each term of a fixed finite head. This proves uniform convergence of
every derivative in (13) to the full infinite sum. No truncated sum
replaces the symbol.

## 3. Algebraic removal of the zero-alias pole

Use the source notation

\[
P_b(p)=b\sin(p/b),\qquad
\Sigma_b=P_b\cdot P_b,\qquad
a_b=w(t_0)(\omega(t_0)-\kappa(t_0)).
\tag{18}
\]

The \(b=\infty\) values are \(P_\infty=p\) and
\(a_\infty=2\prod_\mu\operatorname{sinc}(p_\mu/2)^2\).
All functions in (18) and all their fixed-order derivatives are bounded
uniformly on the cube and converge uniformly with those derivatives
as \(b\to\infty\). This follows directly from (7), (10),
\(0\le1/b\le1\), and \(\omega\ge1\).

The original auxiliary vector is exactly

\[
v_b=b\theta_b\left(\frac{a_bP_b}{\Sigma_b}+\rho_b\right),
\qquad 1\le b\theta_b=\frac{2b}{b+1}\le2.
\tag{19}
\]

In the source's zero-alias algebra use the entire \(\rho_b\), not its
finite near-alias part:

\[
N_b=a_bP_b+\Sigma_b\rho_b,\qquad
\widetilde N_b=a_b^2+2a_bP_b\cdot\rho_b+\Sigma_b\rho_b\cdot\rho_b,
\qquad
f_b=\Sigma_b+(b\theta_b)^2\widetilde N_b.
\tag{20}
\]

The exact identity \(N_b\cdot N_b=\Sigma_b\widetilde N_b\) gives the
original complete spinor symbol

\[
D_b(p)
=\frac{\Sigma_b+i\,b\theta_b\,\slashed N_b}{f_b},
\qquad
\varepsilon_b(p)=\chi(2D_b(p)-1)
=\chi\,
\frac{\Sigma_b-(b\theta_b)^2\widetilde N_b
      +2i\,b\theta_b\,\slashed N_b}{f_b}.
\tag{21}
\]

The slash and chirality matrix are exactly those of the source.
Equation (21) follows first where \(\Sigma_b\ne0\); it removes the
auxiliary pole without altering any spinor, color, or source degree.

At \(p=0\),

\[
P_b=0,\qquad \Sigma_b=0,\qquad a_b=2,\qquad
f_b(0)=4(b\theta_b)^2\ge4.
\tag{22}
\]

Equations (15), (18), and (20) give a common finite bound for
\(|\nabla f_b|\), and likewise for every higher fixed-order derivative.
The mean-value inequality applied to (22) therefore gives one radius
\(\delta>0\), independent of \(b\), such that

\[
|p|_2\le\delta\quad\Longrightarrow\quad f_b(p)\ge2.
\tag{23}
\]

For example, if the uniform gradient bound is \(M\), one may take
\(\delta=\min(1/2,2/(1+M))\). This \(M\) is a finite consequence of
(15), (18), and (20), not an added hypothesis or a numerical input.
The reciprocal product identity and the full product rule in (21)
now bound every fixed-order derivative of \(\varepsilon_b\) uniformly
throughout this ball. The value there is
\(D_b(0)=0\), \(\varepsilon_b(0)=-\chi\).
The same proof applies to the \(b=\infty\) coefficients.

On the rest of the cube, \(|p|_2\ge\delta\), the zero-alias term also
has uniformly bounded derivatives by (11), (14). Hence (19), or the
original full alias sum, has uniformly bounded derivatives there.
For real momenta its original denominator satisfies

\[
1+v_b(p)\cdot v_b(p)\ge1,\qquad
\varepsilon_b(p)
=\chi\,\frac{1-v_b(p)\cdot v_b(p)+2i\slashed v_b(p)}
{1+v_b(p)\cdot v_b(p)}.
\tag{24}
\]

Differentiating (24) proves the uniform bounds on this remaining compact
region. In particular \(b=1\) is covered: its empty nonzero-alias sum
is zero, (21) treats the origin, and (24) treats every other momentum,
including the doubler corners. No division by \(\Sigma_b\) is used at
such corners.

## 4. Momentum-face matching and the infinite level

For finite odd \(b\), moving \(p_\mu\) by \(2\pi\) permutes the complete
alias set by \(n_\mu\mapsto n_\mu+1\) modulo \(b\). At its wraparound
\(t_{n,\mu}\) changes by \(2\pi\). Both \(g(t_n)\) and
\[
\frac{\sin(bt_{n,\mu}/2)}
{b\sin(t_{n,\mu}/2)}
=b^{-1}\sum_{j=-(b-1)/2}^{(b-1)/2}e^{ij t_{n,\mu}}
\]
are \(2\pi\)-periodic. Thus the complete symbol and all its derivatives
match across every pair of momentum faces. The algebraic extension
(21) agrees with the original symbol on their common open region;
it supplies the periodic smooth value at the sole pole as well.

The uniform derivative convergence of the complete nonzero-alias sum
was proved after (17). Equations (18)--(23) transfer it to the full
symbol in the common pole ball. Away from that ball it follows from
(24), whose denominator is at least one. Therefore
\(\varepsilon_b\to\varepsilon_\infty\) with every fixed number of
derivatives on the entire closed cube. The finite-level face
identities pass to this limit.

Combining (16), (17), and \(b\theta_b\to2\), the limit is precisely the
source's untruncated expression

\[
v_\infty(p)
=4\sum_{n\in\mathbb Z^4}
\prod_\mu
\left[\frac{2\sin(p_\mu/2)}{p_\mu+2\pi n_\mu}\right]^2
\frac{p+2\pi n}{|p+2\pi n|_2^2}.
\tag{25}
\]

This proves (1) on the real momentum torus, with the original
infinite-level symbol.

## 5. Exact Fourier moment estimate

The multi-index factorial means
\(\alpha!=\prod_\mu\alpha_\mu!\). Applying Parseval to the complete
matrix and every derivative through order five gives

\[
\begin{aligned}
&\sum_{z\in\mathbb Z^4}
(1+|z|_2^2)^5\|E_b(z)\|_{\mathrm{HS}}^2\\
&\qquad=
\sum_{|\alpha|\le5}
\frac{5!}{(5-|\alpha|)!\,\alpha!}\,
(2\pi)^{-4}\int_{[-\pi,\pi]^4}
\|\partial^\alpha\varepsilon_b(p)\|_{\mathrm{HS}}^2\,dp .
\end{aligned}
\tag{26}
\]

The supremum of (26) over all levels is finite by (1).
The number of \(z\in\mathbb Z^4\) with \(|z|_\infty=j\) is
\((2j+1)^4-(2j-1)^4=64j^3+16j\). Consequently,

\[
\begin{aligned}
\sum_{z\in\mathbb Z^4}(1+|z|_2^2)^{-3}
&\le1+\sum_{j=1}^\infty
\frac{64j^3+16j}{(1+j^2)^3}\\
&\le1+80\sum_{j=1}^\infty j^{-3}\\
&\le1+80\left(1+\int_1^\infty x^{-3}\,dx\right)=121.
\end{aligned}
\tag{27}
\]

Since \(|z|_1\le2|z|_2\), Cauchy--Schwarz in two coordinates gives
\((1+|z|_1)^2\le5(1+|z|_2^2)\).
Cauchy--Schwarz on the lattice sum, with
\(\|E_b(z)\|\le\|E_b(z)\|_{\mathrm{HS}}\), now yields the explicit
inequality

\[
\boxed{
\begin{aligned}
&\sum_z(1+|z|_1)^2\|E_b(z)\|\\
&\quad\le55
\left[
\sum_{|\alpha|\le5}
\frac{5!}{(5-|\alpha|)!\,\alpha!}\,
(2\pi)^{-4}\int_{[-\pi,\pi]^4}
\|\partial^\alpha\varepsilon_b(p)\|_{\mathrm{HS}}^2\,dp
\right]^{1/2}.
\end{aligned}}
\tag{28}
\]

This proves (2). The estimate uses the full spin-and-color matrix trace;
no matrix coefficient or physical field is discarded.

Periodizing onto a finite thermal torus of side length \(L\) retains
the same bound when
the distance is the minimal representative distance. Indeed its
kernel is the complete sum of \(E_b(z+L\ell)\) with the unit-modulus
thermal factors. The triangle inequality and
\(|z|_1\le|z+L\ell|_1\) bound its weighted sum by (2).
Thus the assertion is also uniform in every allowed finite volume.

## 6. What the estimate supplies

Equation (2) supplies the qualitative uniform second spatial moment
needed by the real-gauge commutator estimates cited in section 6 of
blocked_art_uniform_safe.md. All its unweighted, first, and mixed
second moments are therefore uniformly finite. The proof applies
independently of that note's complex-strip numerical receipt and
cross-checks the existing analytical conclusion in equation (5.2) of
along_levels_uniform.md.

The statement does not supply a numerical bound for the right-hand
side of (28), a particular complex strip, an exponential moment,
gauge derivatives, or the donor's explicit plaquette threshold.
It concerns the original free kernel. Further applications to curved
transporters must explicitly prove their comparison inequalities and
state the required coarse gauge condition.
