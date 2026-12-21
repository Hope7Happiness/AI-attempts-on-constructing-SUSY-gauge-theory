# Conditioning every prescribed set of overlap lines on the exact total mass degree

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **cafb63c257cbaeed40dd4ef8a0c57cba8c44b615**.

## 1. What changes when a total degree is fixed

Use [the occupation formula (1)–(4)](chiral_occupation_source_integral.md)
at **eaffc1943c9863a1db644a69e95d858708d93d52** and
[the positive mass tilt §3](overlap_mark_covariance_dec13.md)
at **0c0b3c341992d5f885ea6c7094f8a426a217509c**. Keep the physical
thermal half overlap $D$, single positive Majorana exponent, full
smooth gauge collar and the original untwisted quartet and index
hypothesis. Work first at any fixed field and $m>0$.
Use a chiral frame of quaternionic lines, each a pair of complex
coordinates related by the original antiunitary of square $-1$.
The frame may depend on the links. Call an empty positive line or
an occupied negative line a mismatch. Its mass weight is $m$.
Write $\Pr_m$ here for the **conditional** measurement at that field.
The total number of mismatches is $2J$.

Let $E$ prescribe the status of each of $L\ge1$ distinct lines,
in any chiralities. For a supported pattern take the mass for
which $\mathbb E_m J=j$ is an integer. Write
$\sigma^2=\operatorname{Var}_m J$,
$\Delta=\mathbb E_m[J\mid E]-j$. For sufficiently large
$\sigma^2$ and $L\le c\sigma^2$ with a small absolute $c$,
$$
 \boxed{\begin{aligned}
 |\Delta|&\le L,\\
 \left|\log\frac{\Pr_m(E\mid J=j)}{\Pr_m(E)}
                    +\frac{\Delta^2}{2\sigma^2}\right|
       &\le C\left(\frac{L+1}{\sigma^2}
                         +\frac{L^3}{\sigma^4}\right).
 \end{aligned}}                                                     \tag{1}
$$
In particular every positive pattern has positive conditioned
weight. A pattern of weight zero stays zero. The simpler
multiplicative bounds $\exp(\pm C L^2/\sigma^2)$ hold also for
every nonnegative function of those lines, by summation.
There is no inverse power of the pattern probability. Below we
place (1) under the original homogeneous coefficient law, including
the actual terminal frame.

## 2. The rank cost of a prescribed outcome

At any positive mass the tilted measurement uses the subspace
spanned by the positive Wilson frame after scaling its positive
chiral rows by $m^{-1/2}$ and negative rows by $m^{1/2}$,
then orthonormalizing. Call the resulting plane $W$, its
quaternionic dimension $k$, and let $n_-$ count occupied negative
lines. Then
$$
 J=n_-+(3V-k)/2,\qquad
 \mathbb E_m z^{n_-}
       =\prod_{i\ {\rm eigenlines}}(1-\mu_i+z\mu_i).
$$
Indeed there are $3V$ positive reference lines and $k-n_-$ of
them are occupied. Here $V$ is the number of fine sites.
The shift is integral by the untwisted index assumption.
The $\mu_i$ are the eigenvalues on the negative subspace of
the orthogonal projection onto $W$ compressed to that subspace,
one per quaternionic eigenline. The generating identity follows
from occupation (1) at weights $z$ on negative occupied lines,
using the equal nonzero spectra of the two Gram products. Thus
$J$ is an integer shift of a sum of independent Bernoulli
variables, allowing probabilities zero and one.

For a measured line $e$, condition on occupation by replacing
$W$ with $e\oplus(W\cap e^\perp)$. Condition on vacancy by
replacing $W$ with its projection into $e^\perp$. Use each rule
only when the outcome has positive probability. For occupation,
choose all but one frame column in the intersection, then expand
each supported square minor along the $e$ row. The extracted
factor is common. For vacancy the projected columns are independent
or every supported minor would vanish. Orthonormalizing them
multiplies all the full minors by a common volume factor.
These computations use absolute complex determinants in paired
coordinates, exactly as in occupation (3). Both new planes have
dimension $k$ and enforce the sampled line. The argument iterates
on the remaining lines.

In either case the old and new planes contain a common plane
of dimension at least $k-1$. After compression, each projection
is the compression of the common projection plus a positive
update of quaternionic rank at most one. For each threshold
the eigenvalue counts above it differ by at most one, by
min–max on the kernel of the update. After $L$ outcomes they
differ by at most $L$. Integrate the counts against the
derivatives of $u$ and $u(1-u)$ on $[0,1]$ to get, at **every**
mass,
$$
 \left|\mathbb E_m[J\mid E]-\mathbb E_m J\right|\le L,\qquad
 \left|\operatorname{Var}_m(J\mid E)-\operatorname{Var}_m J\right|
                                                    \le L/2 .       \tag{2}
$$
In particular, changing $m$ to $m e^{t/2}$ changes
$\log\Pr_m(E)$ by at most $L|t|$, since differentiation in $t$
gives the mean difference. Each configuration is reweighted by
$e^{tJ}$, with support unchanged.

## 3. Local probability with its relative error

For any integer shift of a Bernoulli sum with integer mean $j$
and variance $v$ tending to infinity, its probability at $j$ is
$$
                  (2\pi v)^{-1/2}(1+O(1/v)).                       \tag{3}
$$
Here and below the constant is independent of the probabilities.
Indeed the centered characteristic function $\phi$ has modulus
at most $\exp[-2v\sin^2(u/2)]$ for frequency $|u|\le\pi$ by
squaring each factor. Near zero the log of a centered factor
with parameter $p$ is
$\log(1-p+p e^{\mathrm i u})-\mathrm i p u$.
Its second derivative is
$-p(1-p)e^{\mathrm i u}/(1-p+p e^{\mathrm i u})^2$.
The next two derivatives cost $C p(1-p)$ on $|u|\le1/4$
by the lower bound on the real part of the denominator's base.
The third derivative at zero is imaginary. Thus on
$|u|\le v^{-2/5}$,
$$
 |\operatorname{Re}\phi(u)-e^{-v u^2/2}|
    \le C e^{-v u^2/2}(v u^4+v^2 u^6).
$$
The real exponent error is bounded by $C v u^4$ and the
imaginary part of the exponent by $C v |u|^3$.
Integrating gives $C v^{-3/2}$. The remaining integral and
Gaussian tails are exponentially small in $v^{1/5}$ by the
modulus bound and $\sin(|u|/2)\ge |u|/\pi$. Fourier extraction
at $j$ proves (3).

Let $f(t)=\log\mathbb E_m[e^{t(J-j)}\mid E]$.
Then $f(0)=0$, $f'(0)=\Delta$, $f''(0)=\sigma^2+O(L)$ by
(2), and $|f'''|\le f''$ since the tilted Bernoulli parameters
$p$ contribute $p(1-p)(1-2p)$ to the third derivative.
Therefore on $[-1,1]$ the second derivative lies between
$c_1\sigma^2$ and $C_1\sigma^2$ for absolute positive constants
when $L\le c\sigma^2$. Taking $c$ smaller if needed, the
unique $t_*$ with $f'(t_*)=0$ satisfies
$$
 \begin{aligned}
 |t_*|&\le C L/\sigma^2,\qquad
 t_*=-\Delta/\sigma^2+O(L^2/\sigma^4),\\
 f(t_*)&=-\Delta^2/(2\sigma^2)+O(L^3/\sigma^4),\qquad
 f''(t_*)=\sigma^2+O(L).
 \end{aligned}
$$
The first line uses the mean value theorem and the Taylor
remainder $C\sigma^2 t_*^2$ in $f'$.
For the second insert the first line in
$\Delta t_*+\sigma^2t_*^2/2+O(Lt_*^2+\sigma^2|t_*|^3)$.
By Bayes' rule the probability ratio in (1) equals
$\Pr_m(J=j\mid E)/\Pr_m(J=j)$. Tilting the numerator to $t_*$
extracts $e^{f(t_*)}$ times a centered local probability. Apply
(3) to both local probabilities and use the variance estimate.
This proves (1).

## 4. The actual coefficient law

Keep $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a compact
positive interval, $\ell=1+\log\beta$, $s=\ell^{33}\beta^{-3/2}$,
$\rho=\ell^{53/4}\beta^{-5/8}$ and $q=(\log\beta)/\sqrt\beta$.
The homogeneous coefficient $p_{2j}(U)$ is the coefficient of
$m^{2j}$ in
$$
 p_m=\operatorname{Pf}(C D_m)
     =\prod_{i\ {\rm quartets}}[v_i+m^2(1-v_i)],
 \qquad v_i\ \text{the squared singular values of }D
                         \text{ once per quartet}.
$$
Use the original gauge law with density $p_{2j}/P_{2j}$ relative
to $d\mu_\beta$, $P_{2j}=\int p_{2j}\,d\mu_\beta$. The measurement
at fixed field in this ensemble is exactly the measurement
conditioned on $J=j$ at any positive mass. Keep $m_j$ given by
$j_{\rm f}(m_j)=j$ in [coefficient laws §1](overlap_coefficient_laws_dec13.md)
at **f1bdb3b2c080a8cce7deff7c4cdb87c084bf6128**.
For a large fixed $K$, on one event with failure probability
at most $\exp(-cVs)$ in each of these laws, simultaneously for
$$
      K V\rho^4\le j\le j_{\rm f}(1/2),\qquad 1\le L\le c j ,
$$
one has for every nonnegative function $g$ of any $L$ measured
lines, with arbitrary dependence on $U$,
$$
 \boxed{\displaystyle
 e^{-C L(q^2+V\rho^4/j+L/j)}\mathbb E_{m_j}g
 \ \le\ \mathbb E_{m_j}[g\mid J=j]\
 \le\ e^{C L(q^2+V\rho^4/j+L/j)}\mathbb E_{m_j}g .}                 \tag{4}
$$
All three expectations in (4) are at the **same field**.
Integrating uses the indicated coefficient gauge law on all
three terms. For $0\le g\le1$ one can remove the event, with
an additive error at most $\exp(-cVs)$ in each direction
using the prefactor at most one on the lower side.
No comparison of two different gauge marginals is assumed.

Indeed use the event of [physical response (1)](overlap_path_response_dec20.md)
at **a4457c8c815d3437b3d3fb05a54c02c55f1a3146** with the
intermediate band from coefficient laws §2. The latter contains
at least $d V$ quartets in $[d,1-d]$ for a fixed $d>0$. Its
pure failure probability at most $e^{-c'V}$ transfers by
[corner pressure (3)](overlap_corner_pressure_dec19.md) at
**2308b625ea94d9812a908e29ab7cac40c6e59246** and Cauchy–Schwarz.
At $m_j$ the mean of $J$ differs from $j$ by at most
$C(jq^2+V\rho^4)$ by physical response (1) and $Vm_j^2$
between constant multiples of $j$. For $|t|\le1$ the
derivative of the mean at $m_j e^{t/2}$ is the variance.
It is at least $c' j$ by the intermediate band, since the
Bernoulli probabilities are $m^2(1-v_i)/(v_i+m^2(1-v_i))$.
It is at most $Cj$ by the bound on the mean and the factor
$e$ for a unit tilt. Thus the mean equals $j$ at a unique
$|t|\le C(q^2+V\rho^4/j)$ if $K$ is large. Apply (1) there,
then (2) to compare each pattern probability to its value at
$m_j$. Summation gives (4). All zero quartets stay forced.

For $L=6\cdot32^4$ one may specify **every** terminal line,
including the rare event of no terminal mismatch. The exponent
tends to zero for $j/(V\rho^4)\to\infty$. Requiring no mismatch
on the entire complement of the terminal lines would have
$L=6V-6\cdot32^4$, outside this result.

[Exact checks](check_overlap_row_conditioning_dec21.py) enumerate
occupation minors, changes of plane, both chiralities, singular
patterns, mass changes and integer conditioning.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
