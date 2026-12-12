# Physical overlap sources with complete gauge words and four-leaf clovers

Issue [305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305);
task overlap-adjoint-20261205; route adjoint_overlap; C14/C15/C18 supplier.
Human operator Li Botao. Author ChatGPT GPT-6 Astra Pro,
/root/overlap_supplier, at root's request following the source-log review.
Date 12 December 2026. Input main
**b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4**.

This extends [the complete physical source-log bound](overlap_physical_source_log_dec12_followup.md)
from fixed fine rows to a specified finite family of gauge-dependent rows.
The original physical positive-mass law, full field content, normalized
UV20 identity, shared coarse links **and original fine frames**, thermal
seam, mass range $0<m\le1$, $\beta\ge960^2$, and the input's sufficiently
large thermal family are unchanged.

## 1. Deterministic site bounds and complete endpoint differences

Use $M_{\rm phys}$ and $S=(1+256/m)^4$ from the preceding note.
For a gauge-dependent original fine row $F_i(U)$, prescribe deterministic
sitewise bounds $\|F_i(x)\|$ such that

$$
 \|F_i(U;x)\|\le\|F_i(x)\|\quad\hbox{on every original admitted field},
 \qquad \|F_i\|^2=\sum_x\|F_i(x)\|^2.                            \tag{1}
$$

Here the notation $\|F_i\|$ denotes this deterministic Euclidean bound;
it does not denote an expectation or a pointwise supremum of a whole-row
norm taken after integration. The site bounds are needed before the
resolvent argument. For the same-coarse, same-frame physical copies,
suppose the source family has the explicit finite word budget $L\ge0$:

$$
 \mathbb E_{\rm phys}\|F_i(U)-F_i(U')\|^2
                    \le4L^2M_{\rm phys}\|F_i\|^2.                \tag{2}
$$

All norms in (1)--(2) act on the complete fine spin-color row. No field
coordinate is removed. Sections 3--4 below prove these hypotheses for
actual finite gauge words and for the original full clover polynomial.

The full two-source coefficient then satisfies

$$
\begin{split}
 &\mathbb E_{\rm phys}
 \left|F_i(U)D_m(U)^{-1}C^{-1}F_j(U)^T
       -F_i(U')D_m(U')^{-1}C^{-1}F_j(U')^T\right|^2\\
 &\quad\le M_{\rm phys}
 \left[\frac{4L}{m}+\frac{32\sqrt2}{m^2}(1-m)S\right]^2
                         \|F_i\|^2\|F_j\|^2.                    \tag{3}
\end{split}
$$

For proof, change the two endpoints in their exact order:

$$
\begin{split}
 &[F_i(U)-F_i(U')]D_m(U)^{-1}C^{-1}F_j(U)^T\\
 &+F_i(U')[D_m(U)^{-1}-D_m(U')^{-1}]C^{-1}F_j(U)^T\\
 &+F_i(U')D_m(U')^{-1}C^{-1}[F_j(U)-F_j(U')]^T.                  \tag{4}
\end{split}
$$

The first and last terms each have $L^2$ norm at most
$2L\sqrt{M_{\rm phys}}\|F_i\|\|F_j\|/m$ by (1)--(2) and the
pointwise physical inverse bound $1/m$.

For the middle term the right vector is gauge dependent. The exact
endpoint proof of PR 511 still applies because (1) supplies a deterministic
site envelope. With its original
$\alpha=m/128$ and periodic graph distance $d$,
the full resolvent kernel obeys

$$
 \left\|[(H(U')\mathbin{\pm}it)^{-1}D_m(U')^{-1}]_{x,y}\right\|
          \le\frac4{m\sqrt{1/2+t^2}}e^{-\alpha d(x,y)}.
$$

Applying this to $C^{-1}F_j(U)^T$ gives the deterministic envelope

$$
              \frac4{m\sqrt{1/2+t^2}}
                  \sum_y e^{-\alpha d(x,y)}\|F_j(y)\|.            \tag{5}
$$

This holds for every pair of endpoint fields, even though the row and
resolvents are correlated with the link differences. Its Euclidean norm
is at most $4S\|F_j\|/(m\sqrt{1/2+t^2})$. Thus each of the eight hopping terms is
bounded by its actual link difference times this fixed envelope before
expectation. The original adjoint chord factor two and the copy moment
then give $16\sqrt{M_{\rm phys}}$ times (5). Integrate the ordered
sign-resolvent identity, with the left inverse bounded by $1/m$ and
$\int_0^\infty(1/2+t^2)^{-1}dt=\pi/\sqrt2$. The middle term in (4) has
$L^2$ norm at most

$$
       \frac{32\sqrt2}{m^2}(1-m)S
                  \sqrt{M_{\rm phys}}\|F_i\|\|F_j\|.
$$

The left row is bounded pointwise by (1). No independence of that row,
the right row, and the links was used. Minkowski for all three terms
proves (3).

## 2. The entire source polynomial and its original physical logarithm

Use every row $F_i(U)$ in the exact physical quadratic

$$
 A_U=\sum_{i<j}\eta_i\eta_j
                 F_i(U)D_m(U)^{-1}C^{-1}F_j(U)^T,
 \qquad m^{-1/2}\sum_i h_i\|F_i\|\le\frac12.                       \tag{6}
$$

The same even exterior algebra and the actual joint physical probability
as in the preceding source-log theorem give

$$
\begin{split}
 &\mathbb E_{\rm coarse,frames}
 \left\|\log\mathbb E_{\rm hard}e^{A_U}
                      -\mathbb E_{\rm hard}A_U\right\|_h\\
 &\quad\le
 \min\left\{
 \frac6{85}M_{\rm phys}
 \left[\frac{4L}{m}+\frac{32\sqrt2}{m^2}(1-m)S\right]^2,
 \frac{48}{85m^2}\right\}
                     \left(\sum_i h_i\|F_i\|\right)^4,            \tag{7}\\
 &\left\|\log\mathbb E_{\rm coarse,frames}\mathbb E_{\rm hard}e^{A_U}
    -\log\mathbb E_{\rm coarse,frames}
                          e^{\mathbb E_{\rm hard}A_U}\right\|_h\\
 &\quad\le
 \min\left\{
 \frac1{11}M_{\rm phys}
 \left[\frac{4L}{m}+\frac{32\sqrt2}{m^2}(1-m)S\right]^2,
 \frac8{11m^2}\right\}
                    \left(\sum_i h_i\|F_i\|\right)^4.             \tag{8}
\end{split}
$$

The coefficients follow exactly from independent-copy variance $1/2$,
the squared unordered-pair budget $1/4$, and the preceding logarithm
factors $48/85$ and $8/11$:

$$
       \frac12\frac14\frac{48}{85}=\frac6{85},
       \qquad \frac12\frac14\frac8{11}=\frac1{11}.
$$

At $L=0$, the square bracket recovers exactly the fixed-row constants
$12288/85$ and $2048/11$. The three full quartic pairings and the distinct
connected-composite formula of the preceding theorem remain literal
identities with these moving rows. All higher source degrees remain.
At $m=1$, the row term can survive: gauge-dependent source rows need not
have a Gaussian gauge mixture even when the fine physical inverse is one.

## 3. Finite adjoint words

For an ordered link word of length at most $L$, including reversed links,
unitary telescoping bounds the difference of the two adjoint transports by
twice the sum of the $L$ original fundamental link chords. The same copy
moment bounds every occurrence, including repeated edges. Minkowski gives
the exact squared budget $4L^2M_{\rm phys}$. Spin factors and seam signs
are unchanged unitary factors.

For a finite sum of such transported deterministic row coefficients at
each site, use their complete sum of coefficient norms as $\|F_i(x)\|$.
Minkowski at a site gives (2), and summing its squared site estimates
gives the full row estimate. The coefficients can include prescribed
smearing, finite differences, spacing factors, couplings and spin matrices;
their actual norms remain in (1). The bound is not a claim that those
coefficients stay bounded under physical rescaling.

## 4. All four clover leaves and all six current planes

Only the original gauge/source definitions (4)--(5) of
[current_and_ward.md](../stage30_20261124/wilson/ward/current_and_ward.md)
are used here. They are inserted into the overlap law just described.
No Wilson action identity, Ward identity, transfer theorem, conserved
current or renormalized-current status is transferred.

In the original anti-Hermitian generators $T_a=-i\sigma_a/2$,
$F_{\rho\sigma}=\sum_aF_{\rho\sigma}^aT_a$ and
$|F_{\rho\sigma}|_{\rm color}=2\|F_{\rho\sigma}\|_{\rm op}$.
The original clover is

$$
 F_{\rho\sigma}(x)=\frac18
        \sum_{p\in{\rm clover}_{\rho\sigma}(x)}(U_p-U_p^{-1}).      \tag{9}
$$

Keep all four oriented paths
$(+\rho,+\sigma,-\rho,-\sigma)$,
$(+\sigma,-\rho,-\sigma,+\rho)$,
$(-\rho,-\sigma,+\rho,+\sigma)$ and
$(-\sigma,+\rho,+\sigma,-\rho)$.
Every leaf has four ordered link occurrences. Compact unitarity gives
$|F_{\rho\sigma}|_{\rm color}\le2$. In an endpoint difference the inverse
leaf costs the same chord as the leaf. Thus

$$
 |F_{\rho\sigma}(U)-F_{\rho\sigma}(U')|_{\rm color}
 \le\frac12\sum_{\substack{\text{four leaves}\\
                           \text{four occurrences per leaf}}}
                                  \|U_e-U'_e\|_{\rm op},
$$

where a reversed occurrence uses the equal inverse chord. Consequently

$$
 \mathbb E_{\rm phys}
 |F_{\rho\sigma}(U)-F_{\rho\sigma}(U')|_{\rm color}^2
       \le64M_{\rm phys}.                                       \tag{10}
$$

For the original full polynomial
$S_\mu=\sum_a\gamma(F^a)\gamma_\mu\lambda^a$,
$\gamma(F^a)=\sum_{\rho<\sigma}\gamma^{\rho\sigma}F_{\rho\sigma}^a$,
retain the four spinor positions and all six unordered planes.
For a prescribed commuting spinor test $f_i(x)$, the row of the full
source $\sum_xf_i(x)^TS_\mu(x)/g$ has the deterministic site bound

$$
       \|F_i(x)\|=\frac{12}{|g|}\|f_i(x)\|,\qquad
       \|F_i\|=\frac{12}{|g|}\|f_i\|.                             \tag{11}
$$

Each Euclidean spin matrix $\gamma^{\rho\sigma}\gamma_\mu$ has norm one.
The factor twelve is exactly six planes times the complete color bound
two. The six terms and (10) give

$$
 \mathbb E_{\rm phys}\|F_i(U)-F_i(U')\|^2
           \le\frac{2304}{g^2}M_{\rm phys}\|f_i\|^2
           =16M_{\rm phys}\|F_i\|^2.                            \tag{12}
$$

Thus the full current source satisfies (1)--(2) with $L=2$.
This value is a verified row budget, not a replacement of the four-link
leaves by two-link paths. Appending an actual adjoint stem of length at
most $\ell$ changes the relative copy bound from $4$ to $4+2\ell$,
so (7)--(8) hold with $L=\ell+2$. At each actual source endpoint use
the sum of the norms of all arriving deterministic coefficients, as in
section 3. When distinct stems terminate at the same site, their contributions
are added before the Euclidean site sum in (1); an unchanged global row
bound is not asserted in that case.
Finite products of $s$ specified individual curvature factors and a word
of length at most $\ell$ have budget $L=\ell+2s$ by the full ordered product
difference. Their site coefficient envelope includes every factor $2^s$,
every prescribed contraction operator norm, and the specified powers of
$g^{-1}$. If a factor is a full plane-summed current, all six-plane sums and
their actual coefficient norms remain in this envelope; $2^s$ alone is
not their complete source bound.

For the unmoved full current row, the common bracket in (7)--(8) is

$$
                   \frac8m+\frac{32\sqrt2}{m^2}(1-m)S,
 \qquad
 \left(\sum_i h_i\|F_i\|\right)^4
       =\frac{20736}{g^4}\left(\sum_i h_i\|f_i\|\right)^4.        \tag{13}
$$

The factors in (13) stay explicit. When $g^2=4/\beta$,
the last coefficient is $1296\beta^2$, while $M_{\rm phys}$ contains
only one inverse power of $\beta$. The crude deterministic source
envelope therefore does not give vanishing or bounded physically scaled
current errors. It proves the displayed finite positive-mass physical
source estimate with the complete original clover.

## 5. Original physical current-row moment and two-current coefficient

The actual positive physical gauge probability gives a stronger averaged
bound for the full current row of (11). This is separate from the
deterministic envelope used in (5). For every original clover,

$$
 |F_{\rho\sigma}(x)|_{\rm color}^2
       \le2\sum_{p\in{\rm clover}_{\rho\sigma}(x)}
                     (1-\operatorname{tr}_{\mathbf2}U_p/2).
$$

Indeed the color vector is one-half the sum of the four leaf quaternion
vectors; its squared norm is at most their squared-norm sum. Each leaf
quaternion vector has squared norm at most twice its fundamental deficit.
Summing over all fine sites and the six unordered planes counts every
fundamental face exactly four times. Thus the full clover sum is at most
eight times the original total energy $E$. The original physical law is
invariant under fine translations: when a temporal translation moves the
antiperiodic seam, the corresponding full spinor sign conjugation restores
it and has Berezin determinant one. Therefore

$$
 \mathbb E_{\rm phys}\sum_{\rho<\sigma}
                    |F_{\rho\sigma}(x)|_{\rm color}^2
           \le\frac8V\mathbb E_{\rm phys}E.                       \tag{14}
$$

No equality between spatial and temporal orientation expectations is used.
The six-plane row Cauchy--Schwarz inequality, (14), and the original
physical energy bound (18) of PR 511 give

$$
\begin{split}
 \mathbb E_{\rm phys}\|F_i(U)\|^2
 &\le\frac{48}{g^2V}\mathbb E_{\rm phys}E\,\|f_i\|^2\\
 &\le\frac{32}{27g^2\beta}
       \left(C+11000+\frac{6\log\beta}{V_c}\right)\|f_i\|^2.
                                                                    \tag{15}
\end{split}
$$

The first line remains valid for a smeared row because its Euclidean
norm square is the sum of the complete site-row squares; translation
invariance bounds each site with its actual test weight.
The second line uses
$\mathbb E_{\rm phys}E\le
2[(C+11000)V_c+6\log\beta]/\beta$ and $V=81V_c$.
This row-moment estimate holds for $0\le m\le1$, including zero,
as a statement about the original positive physical gauge probability.
With the original coupling convention $g^2\beta=4$, it becomes

$$
 \mathbb E_{\rm phys}\|F_i(U)\|^2
 \le\frac8{27}
       \left(C+11000+\frac{6\log\beta}{V_c}\right)\|f_i\|^2.
                                                                    \tag{16}
$$

For $m>0$ there is consequently an actual physically normalized two-current
source estimate, including coincident positions:

$$
\begin{split}
 &\mathbb E_{\rm phys}
  |F_i(U)D_m(U)^{-1}C^{-1}F_j(U)^T|\\
 &\quad\le\frac{32}{27g^2\beta m}
       \left(C+11000+\frac{6\log\beta}{V_c}\right)
                                   \|f_i\|\|f_j\|\\
 &=\frac8{27m}
       \left(C+11000+\frac{6\log\beta}{V_c}\right)
                                   \|f_i\|\|f_j\|,
            \qquad g^2\beta=4.                                  \tag{17}
\end{split}
$$

This follows by the complete inverse norm $1/m$, the unchanged unitary
charge form, and Cauchy--Schwarz under the original physical probability.
It bounds the absolute value after the complete two-source Berezin reading.
A bounded gauge spectator contributes its supremum norm. Both rows can
use any prescribed current direction $\mu$, with all original spinor
positions, six planes and four leaves retained.

Equation (17) has no remaining deterministic inverse power of $g$.
It still has $1/m$ and the actual test-row norms; the physical engineering
rescalings are not absorbed into a constant. Equation (16) at zero mass
does not define a mass-zero physical inverse. A random row moment cannot
replace the deterministic site envelope in the correlated-resolvent proof
(5). These two distinct bounds retain their respective scopes.

## 6. Scope, exact verification and source pins

The unchanged missing requirements are the massless physical source
hierarchy, the needed physical scaling and current-row moments, calibrated
coarse/frame mean control, the next full interaction/complement norm and
arbitrary-depth admission. Neither C14 nor C15 nor C18 is completed.
The source logarithms have their original physical denominator; every
contact and saturation coefficient of their source polynomial is retained.

The input physical-copy proof has Git blob
811434d856895a272c14a55992e59a220797a380 at the pinned main.
The gauge clover and current definitions have Git blob
05529a8a27a14f7d99d927dc5f1daac5a51e85f5 at that same main.
The preceding full physical source-log proof and checker are the companion
inputs in this research packet, with their separate signed review.

Run

~~~sh
python -I -B n1/research/joint65_20261211/check_overlap_gauge_rows_dec12_followup.py
~~~

The check verifies original ordered four-leaf words, reversed-edge endpoint
differences, the clover and six-plane constants, the full three-term
row/inverse/row identity, complete gauge-dependent-row Gaussian source
mixtures and the positive-mass logarithm constants. Finite exact arithmetic
does not perform physical Haar integration or certify a massless limit.
The analytic envelope step (5) and its complete source consequences require
the separately attributed internal AI review.
