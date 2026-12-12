# Wilson source minors at low singular values and variation of the positive comparison

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana, C14 and C18.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **9cc248044e78044d4f25d7c2b365d0b67b80a875**.

## 1. All original rows, including zeros of the vacuum

Use the [canonical thermal integral (1)–(4)](../november_majorana_transfer_20261201/wilson_signed_source_moments_dec12.md)
on any integer side $N\ge 4$, periodic links and space,
antiperiodic gluino time, $V=N^4$, $\beta=4/g^2$.
Here we use its source conventions only. Write
$D=D_W(m)$ at real $m>-1$, $C$ for charge, and

$$
 I_m(H)=\frac1{\operatorname{Pf}(C)}
       \int d\lambda\, e^{-\lambda^T CD\lambda/2}
                    \prod_{i=1}^{2k}(H\lambda)_i,\qquad
 P_m=I_m(\varnothing).
$$

The product is in row order. Use the [clipped weight](physical_1212/signed_radius.md)
$C(u)=\prod_{i\ \mathrm{skew\ pairs}}\max(\sigma_i,u)$,
with $\sigma_i$ the singular value once per pair of $CD$.
Set $N^{-2}\le u\le1$, $b=\max(0,-m)$ and
$B_1=W+u$ with $W=\operatorname{Re} D-m$ the positive
Wilson form. Let $M$ be the sum of independent zero-one
variables, one for each pair below $u$, with probabilities
of one equal to $1-\sigma_i/u$. This auxiliary probability
is evaluated at the given field only.

For $0\le k\le6V$, on **every** link configuration,

$$
 \boxed{\begin{aligned}
 |I_m(H)| &\le C(u)\Pr(M\le k)(5+b/u)^k
                    \prod_{i=1}^{2k}\|H_i B_1^{-1/2}\|_2,\\
 \|H_i B_1^{-1/2}\|_2
     &\le C_4\min\{\|H_i\|_{4/3},u^{-1/2}\|H_i\|_2\}.
 \end{aligned}}                                                       \tag{1}
$$

$C_4$ is absolute. Rows can depend on the links. This keeps
the suppression from the unsaturated pairs even when the
total number of such pairs grows. In particular, if $l$ pairs
have singular value at most $u/2$, the probability is at
most $\min(1,2^k(3/4)^l)$ by applying Markov to $2^{-M}$.
At $k=0$ the first line is exact. No equivalence between
$C(u)$ and the original signed denominator is assumed.

## 2. Proof by filling the small blocks

By unitary skew congruence write

$$
 CD=U\left(\bigoplus_{i\ \mathrm{skew\ pairs}}\sigma_i J\right)U^T,
 \qquad J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

Such blocks follow by choosing a unit right singular vector
$v$ at a positive singular value $\sigma$ and its partner
$w=\overline{CDv}/\sigma$. Then $v^*w=0$,
$CDw=-\sigma\bar v$, by skewness. Taking columns
$\bar w,\bar v$ for $U$ gives the indicated block, and
skewness kills the off-block entries in the congruence.
Iterate and pair the remaining even kernel arbitrarily.

With rows fixed, the Berezin coefficient is affine in each
block amplitude separately. Indeed its quadratic exponential
in those two transformed coordinates has just the constant
and the single pair term. Set each small amplitude to zero
when its auxiliary variable equals one, and to $u$ otherwise.
By independence the mean coefficient is the original one.
If $M>k$ at least one of the $2M$ zero positions must be
missing, so the coefficient vanishes. At the remaining
outcomes replace each zero block by $+u$ or $-u$ with equal
probabilities independently. Again the mean is exact, now
using only **invertible** charge-skew matrices $CD_*$.
Their vacuum moduli are $C(u)$, and

$$
 \|D_*-D\|\le2u,\qquad \|D_*^{-1}\|\le1/u,\qquad
        \operatorname{Re}D_*\ge B_1-(3+b/u)u .
$$

Here $\operatorname{Re}$ denotes the Hermitian part. These
auxiliary matrices need no locality, reality or positive
vacuum orientation.

Put $a=3+b/u$. For $v=D_*^{-1}f$,

$$
 \|B_1^{1/2}v\|_2^2
 \le\operatorname{Re}(v^* f)+a u\|v\|_2^2
 \le (1+a)\|f\|_2^2/u .
$$

The adjoint has the same estimate, so
$\|D_*^{-1} B_1^{1/2}\|\le\sqrt{(1+a)/u}$. Take
$f=B_1^{1/2}w$ with $\|w\|_2=1$. Then
$x=\|B_1^{1/2}v\|_2$ satisfies $x^2\le x+a(1+a)$,
so $x\le1+a\le5+b/u$. Since $B_1$ is real symmetric
and commutes with $C$, the contraction matrix is

$$
 H D_*^{-1} C^{-1}H^T
 = (H B_1^{-1/2}) (B_1^{1/2}D_*^{-1}B_1^{1/2})
                   C^{-1}(H B_1^{-1/2})^T .
$$

Take the determinant, bounding the middle exterior power
by $(5+b/u)^{2k}$ and each outer row volume by the
product of its row norms. Its square root bounds the
absolute Pfaffian. Wick's identity with the original
exponent and the two expectations above prove the first
line of (1). The second follows by duality from the
[scalar Sobolev inequality and unitary edge bound, §5](seventy_1212/wilson/README.md),
$\|v\|_4^2\le C(2v^* Wv+N^{-2}\|v\|_2^2)$, and $B_1\ge u$.
Its interpolation over periodic unit cubes applies to
$|v|$ for either parity of $N$.

## 3. Local variation through arbitrary crossings

For the smooth weight of [the complete exterior identity (3)](../joint60_followup_20261209/wilson/full_source_negative_mass_bound.md)
put $F(u)=\tfrac14\operatorname{Tr}\log(D^*D+u^2)$.
Thus $e^{F(u)}$ is the full Hilbert norm there with $h^2=u$.
If only one positive link is moved through round angle
$\theta$ on the unit quaternion sphere, with a prime for
the changed value, then

$$
 \boxed{
 |\log C'(u)-\log C(u)|+|F'(u)-F(u)|
                       \le C_5(1+b/u)\theta .}                       \tag{2}
$$

The constant is absolute. In particular there is a uniform
one-link comparison throughout $m\ge-M_0/\beta$ at
$u=\beta^{-1}$ for each fixed $M_0$, as soon as
$1\le\beta\le N^2$.

For the hard clipping take an auxiliary inverse as in §2,
but with **unbiased** signs on all pairs strictly below $u$.
Its mean $R$ is the inverse of $D$ on the high singular
slots and zero on the low ones, more explicitly

$$
 R=\bar U\left(\bigoplus_{i\ \mathrm{skew\ pairs}}
          -J\,\mathbf1_{\{\sigma_i\ge u\}}/\max(\sigma_i,u)\right)U^*C .
$$

Thus $\|B_1^{1/2}R B_1^{1/2}\|\le 5+b/u$.
On the varying link use arc length and a dot for differentiation.
The ordered singular values are Lipschitz by min–max,
so the clipped log is absolutely continuous. Almost everywhere

$$
       (\log C(u))^{\displaystyle\cdot}
                      =\tfrac12\operatorname{ReTr}(R\dot D).
$$

Indeed within a cluster of positive equal singular values the
derivative of their log sum is the trace of the inverse times
the variation on that cluster. This follows by differentiating
the spectral trace of $\log(D^*D)/2$ on its isolated positive
band, where the projection derivative has zero diagonal blocks.
At the clipping level the individual derivatives vanish almost
everywhere on the level set by absolute continuity. Slots below
the level have zero weight. The outer half counts each pair once.

For $F(u)$ the same trace identity holds with
$R=(D^*D+u^2)^{-1}D^*$. With $\mathrm{chir}$ the Wilson
chirality matrix, $\mathrm{chir}\,D$ is Hermitian and

$$
 R=\tfrac12[(D-iu\,\mathrm{chir})^{-1}+(D+iu\,\mathrm{chir})^{-1}].
$$

Both terms satisfy the same weighted norm bound by the argument
of §2 since the perturbation has norm $u$ and the inverse
norm is at most $1/u$. Each tested site block of either
$R$ therefore costs at most $C(5+b/u)$ by (1) applied to
unit test vectors. Only two hopping blocks occur in $\dot D$,
each of rank at most six and norm at most two by the
Wilson spin projectors and the derivative of adjoint
conjugation. Integration proves (2).

## 4. Local source derivatives

For $r$ distinct links, differentiate the original coefficient
once along a unit tangent at each link with the external rows
held fixed. The differentiated Gaussian inserts the product
of $r$ bilinears $-\lambda^TC\dot D\lambda/2$.
Each bilinear is a sum of decomposable pairs of unit rows
with sum of absolute coefficients at most twelve, by the
nuclear norm bound on the two hopping blocks. No bilinear
has a mixed derivative on distinct links. Consequently (1)
gives

$$
 |\partial_{e_1}\cdots\partial_{e_r} I_m(H)|
 \le C(u)\Pr(M\le k+r)
      [C_6(1+b/u)]^{k+r}
       \prod_{i=1}^{2k}\min\{\|H_i\|_{4/3},u^{-1/2}\|H_i\|_2\}.       \tag{3}
$$

For excess degree the derivative is zero. Products in (3)
keep insertions at shared sites in the same Berezin integral.
For varying external rows the product rule adds their own
derivatives. Equations (1)–(3) leave the integrated price
$\int C(u)\,d\mu_\beta/Z_m$ to be estimated, with $d\mu_\beta$
the original Wilson gauge weight. They give no sign condition
on $P_m$.

[Finite checks](check_wilson_clipped_rows_dec12.py) exercise the
skew-block averages, saturation, weighted inverses and both
variation formulas.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
