# The ordinary overlap exterior with its exact blocking contact

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **09354408b49420a6b1d13068710a6fbe1dc2d909**.

We prove the remaining noise estimate of
[Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7683242823).
There is no need to increase the radii of the
doubled source. We also obtain lower bounds and
an exact identity for equal nonzero weights.

## 1. The original massless terminal field

Keep [complex profiles §1](overlap_complex_profiles_dec13.md)
**b8801bf3fe7797648958d08e70afbd4595ad6c47**, including the thermal adjoint
half overlap, $N=32\cdot3^i$, $V=N^4$, periodic
gauge and spatial spin, antiperiodic time spin,
positive Majorana exponent, smooth gauge law
$d\mu_\beta$ and auxiliary division by
$\operatorname{Pf}(-C)$ for the charge $C$.
Use $\beta/\log N$ in a compact positive interval
and sufficiently large $N$ for the integrated
estimates. The algebra holds at each cutoff.
Take a ternary width $1\le b\le N/32$, $n=N/b$,
the prescribed transported rows $Q_b$ of rank
$12n^4$, and the original blocked variable $\chi_b$.
The input of [massless visibility §4](overlap_massless_visibility_dec13.md)
**ca086e01f04d37a84e73e96fae2f9d41ccf9fd98** gives
noise covariance $-c_b C^{-1}$, $c_b=(1-b^{-1})/2$.
At $b=1$ the noise is zero.

Use independent odd tags $\eta$ on the left of
$\chi_b$, with a real diagonal weight $W$ having
nonnegative entries $w_Y$ on the twelve coordinates
of each terminal site $Y$. Denote the full undivided
source by $F$. Put

$$
 \begin{aligned}
 s_b&=c_b+b^{-1}=(1+b^{-1})/2,\\
 M&=W^2/b,\qquad H=s_b W^2,\qquad L=(1+H^2)^{-1/2},\\
 G&=\exp(\eta^T H C^{-1}\eta/2),\qquad
 P(M)=p(Q_b^T M Q_b).
 \end{aligned}
$$

Here $p$ is the scalar insertion polynomial of
complex profiles, $p_0=P(0)$, $Z_0=\int p_0\,d\mu_\beta$.
For complex coefficient vectors use the standard
inner product conjugate linear in the first entry
and Hilbert norm $\|F\|_1^2=\langle F,F\rangle$.
In particular

$$
 \|G\|_1^2=\det(1+H^2)^{1/2}
          =\prod_{Y\ {\rm terminal\ sites}}(1+s_b^2 w_Y^4)^6 .
$$

For $\rho$ the largest diagonal entry of $L$ on
the support of $W$ (one for empty support), at every
field including all singular components,

$$
 \boxed{\begin{aligned}
   \langle G,F\rangle&=\|G\|_1^2 P(H L^2 M),\\
   \|G\|_1^2 P(L^2 M)^2\ \le\ \|F\|_1^2
                    &\le\|G\|_1^2 P(\rho M)^2 .
 \end{aligned}}                                                      \tag{1}
$$

For equal weights on their support the upper bound
is an **equality**. In particular we can control the
error from the exact vacuum contact in the same norm,

$$
 \boxed{\begin{aligned}
 \|F-p_0G\|_1^2
   &\le\|G\|_1^2\big[P(\rho M)^2-p_0^2\big],\\
 \|F-p_0G\|_1^2
   &\ge\|G\|_1^2(1-\|H\|_{\rm op}^2)
                      \big[P(L^2 M)^2-p_0^2\big]
                &&(\|H\|_{\rm op}\le1).
 \end{aligned}}                                                      \tag{2}
$$

For the lower bound use
$P(H L^2 M)-p_0\le\|H\|_{\rm op}^2(P(L^2 M)-p_0)$
by nonnegativity and degree at least two for the
nonconstant mass terms. Insert this in the expansion
of the squared difference using (1) and use
$2p_0(P-p_0)\le P^2-p_0^2$ for $P=P(L^2 M)$.
For the upper bound use $P(H L^2 M)\ge p_0$.

## 2. Restoring the noise

Let $\Phi$ be the massless doubled polynomial on
$Q_b\psi$ with tag weight $M^{1/2}$. Then

$$
                      F=G\Phi .                                     \tag{3}
$$

Indeed the independent auxiliary $\chi$ in
$\psi=\lambda+\chi$ produces the factor
$\exp(-\eta^T M C^{-1}\eta/2)$ by coisometry.
Restoring the $\lambda$ source alone multiplies
by its inverse. The noise adds
$\exp(c_b\eta^T W^2 C^{-1}\eta/2)$, proving (3)
with all shuffle signs. At a charge pair $i$
with $C_{12}=\pm1$ in the pair, the coefficient
of its two tags in $G$ is $-C_{12}H_i$.
For the two corresponding odd fields the source
on the left gives their ordered product with a
minus sign times $M_i$. In $\langle G,G\Phi\rangle$
an unused pair gives $1+H_i^2$, a pair from
$\Phi$ gives the corresponding inserted bilinear
times $H_i M_i$, and a single slot gives zero.
Whole pairs commute. Factoring out every $1+H_i^2$
proves the first identity of (1) directly in the
undivided integral.

For invertible $D$ write

$$
   B=M^{1/2}Q_b(D^{-1}-1)Q_b^T M^{1/2}.
$$

The circle $D+D^\dagger=2D^\dagger D$ gives
$B^\dagger=-B$ and the charge relation gives
skewness of $BC^{-1}$. Use the Gaussian calculation
in [exterior marks (3)](overlap_exterior_marks_dec13.md)
**224600591d631afdbf8ff4699f3f48db438a3905**. Thus

$$
 \begin{aligned}
 F &=p_0\exp\big(\eta^T(H+B)C^{-1}\eta/2\big),\\
 \|F\|_1^2&=p_0^2\det(1+(H+B)^\dagger(H+B))^{1/2},\\
 \|\Phi\|_1^2&=p_0^2\det(1+B^\dagger B)^{1/2}=P(M)^2 .
 \end{aligned}                                                       \tag{4}
$$

## 3. The two determinants for unequal weights

For the upper bound, the two orders of the product
of $H+B$ and its adjoint give identical determinants.
Their arithmetic mean inside the determinant,
including the identity, is $1+H^2+B^\dagger B$.
The log determinant is concave along the segment.
Indeed its second derivative at a positive matrix
$A$ in a Hermitian direction $X$ is
$-\operatorname{Tr}\big[(A^{-1/2}XA^{-1/2})^2\big]$.
Hence

$$
 \begin{aligned}
 \det(1+(H+B)^\dagger(H+B))
 &\le\det(1+H^2)\det(1+B L^2 B^\dagger)\\
 &\le\det(1+H^2)\det(1+\rho^2 B B^\dagger).
 \end{aligned}
$$

For the second inequality use the support of $B$
and eigenvalue monotonicity. If all nonzero weights
are equal, $H$ commutes with $B$ and $BL=\rho B$.
Both inequalities then hold with equality.
Equation (4) with $\rho M$ proves the upper bound.

For the lower bound first take a Schur complement
and then use the orthogonal change to the sum and
difference of the two copies, each divided by $\sqrt2$.
This gives

$$
 \begin{aligned}
 \det(1+(H+B)^\dagger(H+B))
   &=\det\begin{pmatrix}1&H+B\\B-H&1\end{pmatrix}\\
   &=\det\begin{pmatrix}1+B&-H\\H&1-B\end{pmatrix}.
 \end{aligned}
$$

Divide by this last determinant at $B=0$, which is
$\det(1+H^2)$. Multiply on the left by the inverse
at zero, then conjugate by $\operatorname{diag}(L,L)$
with its inverse on the left. For $X=LBL$ the
resulting determinant ratio equals

$$
 \begin{aligned}
 \det\begin{pmatrix}1+X&-HX\\-HX&1-X\end{pmatrix}
    &=\det(1+X)\det(1-X)\det(1+Y Y^\dagger),\\
 Y&=H^{1/2}X(1+X)^{-1}H^{1/2}.
 \end{aligned}                                                       \tag{5}
$$

Indeed $X^\dagger=-X$, both $1\pm X$ are invertible
and the Schur complement is
$1-X-HX(1+X)^{-1}HX$. Multiply it on the right by
$(1-X)^{-1}$ and use
$[X(1+X)^{-1}]^\dagger=-X(1-X)^{-1}$.
Move the outer half of $H$ cyclically in the
determinant. The last factor of (5) is at least one.
The first two give $\det(1+X^\dagger X)$.
Since $X$ is precisely the matrix in (4) with
$L^2 M$ in place of $M$, this proves (1).

For singular $D$ take $D_\theta=(1+e^{i\theta}(2D-1))/2$
at real angles avoiding the singular phases as in
exterior marks §2. Circle and charge suffice
for (4) with squared moduli and for both determinant
inequalities. The intermediate right sides use
the moduli of the corresponding undivided scalar
polynomials by the same determinant identity.
Take $\theta$ to zero. All the polynomials are
continuous, and positivity at the endpoint removes
the moduli. This argument divides by no singular
vacuum and includes the case $p_0=0$.

## 4. An integrated estimate at the original radii

Use the calibration $m_0$, the single-site bound
$a_n=\min(n^{-4},\beta^{-1/220}(\log\beta)^4)$ and
the deterministic terminal radii $R_Y\ge0$ of
complex profiles (1)–(7). Set $w_Y^2=b m_0 R_Y$,
so $M$ has entries $m_0 R_Y$. Let

$$
       E_*=a_n\sum_{Y\ {\rm terminal\ sites}} R_Y^2,\qquad
       e=\frac1{Z_0}\int[P(M)-p_0]\,d\mu_\beta .
$$

Then

$$
 \boxed{\displaystyle
 \frac1{Z_0}\int\|F-p_0G\|_1\,d\mu_\beta
    \le \|G\|_1\min\{\sqrt{e(2+e)},\
                             C\sqrt{E_*}+\sqrt2 e\},\qquad
 \|G\|_1\le \exp(C E_*).}                                              \tag{6}
$$

Indeed (2) and $\rho\le1$ bound the error by
$\|G\|_1\|\Phi-p_0\|_1$. Integrate using (4),
Cauchy–Schwarz and complex profiles (2) with
all mass radii zero. The contact bound follows
from its product formula, $s_b\le1$ and
$b^2m_0^2\le C a_n$. For the last inequality use
$b^2m_0^2\le C b^2/N^4\le C n^{-4}$
and $b^2/N^4\le N^{-2}$.

For example, if $0\le R_Y\le1$ for every site,
then $e\le C E_*$. In the calibrated law a contributing
nonempty monomial uses only tested pairs, at least two.
Its product of radii is at most half the sum of
their squares by testing two factors. Apply the
mean estimate (1) there and $Z_{m_0}/Z_0\le2$.
In particular on **all** terminal sites with
$R_Y=1$ the error tends to zero whenever
$n^4\beta^{-1/220}(\log\beta)^4\to0$.

For $R_Y\ge1$ on $k$ sites and zero otherwise let
$P_*=\prod_{Y\ {\rm tested\ sites}}R_Y^6$. Then

$$
 \begin{aligned}
 e&\le C a_n(k+P_*-1),\\
 E_*&\le a_n(k+P_*^{1/3}-1).
 \end{aligned}                                                       \tag{7}
$$

The first bound is complex profiles (7).
Expand $\prod_{Y\ {\rm tested\ sites}}(1+(R_Y^2-1))$
for the second. These bounds allow $k$ to grow.
For one site the right side of (6) is at most

$$
          C\exp(C a_n R_Y^2)
                \left(\sqrt{a_n}R_Y+a_n R_Y^6\right).
$$

No doubled radius appears. As before the estimate
holds after arbitrary measurable rectangular
contractions on the weighted tags, and against
gauge spectators of modulus at most one. It retains
all original charged sectors. For $n=32$ the weights
$w_Y=1$ would require $R_Y=1/(b m_0)$, outside
the convergence range obtained from (7).

[Exact checks](check_overlap_contact_norm_dec13.py)
test the determinant factorization for noncommuting
data, the Gaussian inner product and error on
all degrees, singular saturation, equal weights,
and the site products.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
