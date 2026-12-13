# Signed Wilson estimates on disjoint low boxes without a divisibility constraint

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18 at the B08 interface. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **d65fb0c241e1230ee64617846ee531ca4fd7ebfd**.
[Joint probabilities (1) and smooth expansion (5)–(6)](wilson_disjoint_marks_dec12.md)
**373f9b1478757de9972cb1de213c0ff92fb4d2d5**.
[Color gluing §§2–3](wilson_straight_reflections_dec12.md)
**8b404a343d266089f6e4c6ea94e46aa2565d848e**.
[Clipped moment §§2–3](wilson_many_line_dec12.md)
**1c3c04887a561cae7a6aac684468a886ec187fbb**.

## 1. Statement with ordered insertions

Use the boxes, thresholds and real functions $y_T$
of the joint probability estimate, $\beta=4\log N/K$
at fixed $K>0$, and the complete original signed
Wilson integral $I^\eta$ of the gluing proof on every
large integer side $N$. In particular the charge
normalization and negative exponent are unchanged.
Take any real $m\in J\Subset(-1,\infty)$ and any of
the sixteen spin choices. Keep $Z_4$ for the original
four-antiperiodic partition. For $k\ge1$ vertex-disjoint
boxes and $h$ ordered unit or smaller site Majorana rows
supported **inside their union**, with deterministic
coefficients, the following holds for each fixed $M\ge1$
at sufficiently large $N$:

$$
 \boxed{\displaystyle
 \frac1{Z_4}\left|I^\eta\!\left[
       \prod_{T\ \mathrm{boxes}}y_T
       \prod_{i=1}^{h}\lambda(r_i)\right]\right|
          \le e^{-c k\beta^2}(C\sqrt{\beta/M})^h .}                  \tag{1}
$$

The constants $c,C>0$ are independent of $M$.
The threshold on $N$ is allowed to depend on $M$.
This order of choices permits summation of complete
local mass exponentials below. The estimate is
**after** signed integration.

## 2. Variable clipping level

Let $C_m^\eta(M/\beta)$ be the product of the singular
values of the original charged Wilson matrix, once per
skew pair, floored at $M/\beta$. For the pure gauge
integral $Z_{\rm g}$, $s=\beta^{-221/220}$,

$$
   \mathbb E_{\rm g}
   \left[\left(\frac{Z_{\rm g}}{Z_4}C_m^\eta(M/\beta)\right)^2\right]
                             \le e^{C_{J,M} V s}.                   \tag{2}
$$

To see this, the real determinant
$\det(D_W^\dagger D_W+(M/\beta)^2 1)^{1/4}$
dominates the floor product. Changing to the thermal
spin costs at most $\exp(C_{J,M}N^3\log\beta)$
by the seam rank, since changing each of four seams
alters the stencil on at most $2N^3$ sites and
all regularized singular values lie between
$M/\beta$ and a fixed upper bound. Use singular
value interlacing under a rank perturbation.
The logarithm of that determinant in thermal spin
is the function $F(t)$ in
[the clipped comparison (4)–(5)](wilson_many_line_dec12.md)
at $t=M/\beta$. The proof there applies to every
fixed $M\ge1$: the dyadic error on the counting set
is bounded by $C_M V(\beta^{-2}+\beta^{-4/3})$,
and the same fourth-moment bound on its complement
has the additional term $C_M V/\beta^2$ in the log.
The seam cost is absorbed by $V s$, as is the
partition change from thermal to $Z_4$ by
[the exact comparison (1)](wilson_signed_pressure_dec12.md).
This proves (2). A term with $h'$ site unit rows
costs at most $(\beta/M)^{h'/2}$ times that product
at each gauge field by complementary skew reduction.
Exact kernels are allowed.

## 3. Rare intact boxes versus cut boxes

Use

$$
         L=\sqrt\beta\,(\log\beta)^2,\qquad
         a=\lfloor N/L\rfloor
$$

and $a$ independent translated cuts in each of the
four axes in succession. As in the gluing proof, for
each cut retain one half fairly, form its reflected
norm and average logarithms. This argument applies
to the full Berezin integral. An intact box missed
by both planes is duplicated or discarded as a whole.
In a reflection its scalar test is the same function
on the reflected box, by gauge and spin covariance
of the constrained operator and the symmetric
convolution in the joint estimate. The rows on that
box need not have any symmetry with the scalar.
All surviving intact boxes stay disjoint.

When a plane first meets a box, **before** using
the two-half inequality, expand this box's scalar
using (6) of the joint estimate. In the absolute sum
charge the dimension $l+1$ per new matrix element.
Equivalently use the matrix element divided by $l+1$
and multiply the absolute coefficient by $l+1$.
The triangle inequality costs at most $C\beta^2\log\beta$
in the logarithm. One may then take the supremum
of the remaining log bounds over the normalized
terms. This expansion has absolute convergence, so
the argument holds with arbitrary finite truncations
and passage to the limit or by approximating the
supremum. In each term the new entries have length
one. All row slots, also those of this cut box, are
kept and reflected as in §2 of the gluing proof.
The cut box is no longer counted as intact.

Here is the bookkeeping for the paid dimensions.
At a node record
$\sum_{l\ge1\ \mathrm{spin\ labels}} (\Lambda_l/N)\log(l+1)$
for the list of generated straight paths, where
$\Lambda_l$ counts lengths with multiplicity, and
add the log of its scalar normalization (zero at
the root). Each scalar assigned outside a cut can be
carried unchanged into both estimates after using
Cauchy–Schwarz. At creation the dimension division
adds $-\log(l+1)$ per path, more than paying for
its length contribution. At every subsequent cut
the conditional mean of the displayed length sum
is unchanged by [the exact color counts (3)](wilson_straight_reflections_dec12.md).
The final unnormalized traces cost at most that
length sum since each winds at least once. Thus
all these costs, **including arbitrary later cuts
on the same factor**, have nonpositive net contribution
to the averaged log. This conclusion also follows
by backward induction with the recorded length sum
as a budget at each node, so there is no interchange
of an infinite supremum and a random unbounded
logarithm.

The expected number of intact boxes never increases.
At each step each one meets a plane with probability
at most $C\sqrt\beta/N$. Consequently for the final
number $k'$ of intact boxes and total number $k_{\rm cut}$
of first expansions,

$$
     \mathbb E k_{\rm cut}\le C k/(\log\beta)^2,\qquad
     \mathbb E k'\ge k(1-C/(\log\beta)^2).                           \tag{3}
$$

In particular the expected log expansion cost is
at most $C k\beta^2/\log\beta$. The mean final row
count is $h$, counting even formal descendants of
a word which vanishes on coincidences. The row basis
changes over the four runs cost at most $h\log(12^2)$
in the averaged log.

For a nonempty final list, some original box must
intersect the image of the full torus under the
composed folds. Indeed every midpoint of a created
path and every original row site was in such a box,
and uncut rectangles project back inside one as well.
The projection property also holds for bisected
edges by gluing. For each axis the expected image
length is at most $8+32N/a$, hence at most $C L$.
An integer translate of an arc of length $d$ meets
a given box interval for a fraction at most
$(d+2\sqrt\beta+2)/N$ of translations. By invariance
and independence in the four axes,

$$
              \Pr(\mathrm{nonempty})\le C k L^4/V .                 \tag{4}
$$

For this upper bound one may track all potential
footprints even for discarded constant terms.
The choices of terms after each cut do not affect
the image of the torus.

## 4. Terminal estimate

The empty integrated leaf in $Z_4$ units has value
one before its carried scalar. Otherwise use (2)
and Cauchy–Schwarz in pure gauge probability.
After paying the row and color factors already
tracked, the remaining log price is at most

$$
             C_{J,M} V s-c_0 k'\beta^2 .
$$

Indeed $\prod y_T^2$ on the intact boxes is bounded
by the joint event of (1) in the disjoint-box proof.
This uses positivity only for the pure reference.
The clipped comparison on the full integral has
preserved the original sign up to this final bound.
From (3)–(4) the averaged non-row terms are at most

$$
 -c_0 k\beta^2(1-C/(\log\beta)^2)
     + C k\beta^2/\log\beta
     + C_{J,M}k\beta^2(\log\beta)^8 s .
$$

For any fixed $M$ this is at most $-c_0 k\beta^2/2$
eventually. This proves (1).

## 5. Adding a scalar mass inside the prescribed boxes

Let $Y_0(T)=y_T$. For a fixed $a_0>0$ put
$H=(a_0/\beta)/(1+\lambda a_0/\beta)$ on the
prescribed sites and use the original charge form
$C$ in

$$
 Y_1(T)=y_T(1+\lambda a_0/\beta)^{6|T|}
       \exp\left(-\frac H2\!
          \sum_{x\in T\ \mathrm{sites}}\lambda_x^T C\lambda_x\right).
$$

Here $\lambda_x$ denotes the Majorana column,
whereas the unindexed $\lambda>0$ is the constrained
form parameter. The real coefficient $H$ shifts the
original **bare** mass with its negative exponent.
For any choices $i_T\in\{0,1\}$,

$$
       \boxed{\displaystyle
       \frac1{Z_4}
       \left|I^\eta\left[\prod_{T\ \mathrm{boxes}}Y_{i_T}(T)\right]\right|
                  \le e^{-c' k\beta^2}.}                             \tag{5}
$$

In a unitary spin frame reducing the charge matrix
to canonical skew pairs each exponential gives
six two-slot factors per site. Their new rows have
norm one. Expand all these factors and apply (1).
Per site the scalar and row sums cost at most

$$
             (1+\lambda a_0/\beta)^6 (1+C^2 a_0/M)^6 ,
$$

using the numerical constant from (1). There are at
most $16 k\beta^2$ sites. Choose $M$ sufficiently
large that $96\log(1+C^2a_0/M)<c/4$, then $N$
large for the same bound on the first logarithm.
This proves (5). It is an estimate for the full
ordered expansion, without any restriction on
how many internal mass insertions occur.

[Finite checks](check_wilson_signed_marks_dec12.py)
test the footprint and cut arithmetic, determinant
floors and the complete onsite mass price. The marks
here are auxiliary tests, with no exclusion of links
from the physical integral.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
