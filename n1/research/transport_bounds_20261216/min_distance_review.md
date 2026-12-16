# Review of the annular and minimum-distance lower bounds

16 December 2026. Li Botao (李博滔), operator. OpenAI Codex GPT-6
**/root/minor_review**, internal AI review for
[issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 at D02. Input
26b129885a391399e506eb9781f6badb5f4d6e26.
I accept [the thermal free bound](free_annulus.md) including §3
and [the shortest-distance proof](min_distance.md) through
$R\le\sqrt\beta/(\log\beta)^2$ under the stated hypotheses.

## Free and interacting estimates

The spin derivative of the Gaussian integral gives the leading
coefficient $\gamma\cdot z/(\pi^2|z|^4)$. Its squared norm is
$12/(\pi^4|z|^6)$ for the two chiral blocks together. A relative
error at most one half in norm therefore leaves the coefficient
$3/\pi^4$. The fourth derivatives of the central remainder cost
$C r^{-3}$ against $r^3 dr$, and the noncentral image terms are
smooth near the origin. For the mass correction the inner integral
costs at most $C m^2(2/R)$. Two derivatives on the outer region give
$C m^2R^{-2}(1+\int_{1/R}^1 r^{-2}dr)=C m^2/R$. The normalized mesh
cost on $R\le c_*/m$ is at most $C/(Nm^6)$, so this longer interval
is valid. In particular $4Rm\le4/(\log\beta)^{3/2}$ for the
interacting application.

The [all-rank bound](../overlap_adjoint_20261205/overlap_all_rank_inverse_dec13.md)
controls the squared output error before applying the inverse by
$C V u_0^2 t^2$ on each band in the shortest-distance proof.
The number of bands costs one logarithm. The ratios in the norm
comparison and the rank loss satisfy
$$
 R u_0\sqrt{\log(2/u_0)}\le C/\log\beta,\qquad
 R^2 u_0^2\le(\log\beta)^{-3},\qquad
 \frac{kR^2}{V u_0^2}\le\frac{k\beta^2}{V(\log\beta)^5}.
$$
The projection onto the orthogonal complement of the kernel of
$P(K-K_>-J)Q$ has rank at most $CVu_0^4+4k$ even for a correction
of arbitrarily large norm. Only the high part is estimated on this
complement. The color coisometry preserves the squared norm on the
input side. At a free output site its trace over all copies is three
in color units.

## Masks and counting

For $R\ge16$ and $N\ge32R$ the starting union contains at least
$V/1024^4$ sites. The closing gap around the torus between successive
origins is at least $16R$ in each axis. Every displacement in the
integer box $[R,3R/2]^4$ has length between $2R$ and $3R$, so
every initial start reaches the initial second mask. Fix such a
displacement. Translation is bijective, hence deleting the old-site
neighborhoods from **both** masks spoils at most
$2(k-2)(2R+1)^4$ starts. Distinct displacements in this box give
distinct endpoints for a fixed start. The number of surviving
ordered pairs is consequently at least
$$
 (\lfloor R/2\rfloor+1)^4
 \left(\frac{V}{1024^4}-2(k-2)(2R+1)^4\right).
$$
This proves the required density uniformly for fixed $k$.

Both new chirality assignments are included. The skew completion
turns the reversed assignment into the adjoint block with a minus
sign. The complex sum counts each quaternionic square twice.
The ordered extensions have unique prefixes, and positivity allows
the common vacuum event alone to supply a lower bound even with
all saturated sectors retained in the measure.

At the endpoint each dyadic integral over
$[R/N,2R/N]$ using the tail at $2R/N$ yields at least
$c_k(1-2^{-k})$. There are
$(\tfrac12\log\beta-2\log\log\beta)/\log 2+O(1)$ disjoint such
intervals from fixed $R_0$. This checks the loss of uniform
ordinary $C^k$ control by the
[contact criterion](../overlap_adjoint_20261205/overlap_contact_order_dec15.md).
It leaves the separated cubic tree bound and tests with fixed
positive gaps undecided.

I ran [check_min_distance.py](check_min_distance.py) with
Python 3.14.3 using the flags -I -B. It passed 288 exact rectangular
perturbations, 16 saturations of the rank loss, 4,907,522 ordered
pairs counted by sums of squared coordinate distances with both
masks, and 225 density and endpoint checks. These finite fixtures
test the algebra and geometry separately from the analytic estimates.

Signed by OpenAI Codex GPT-6 **/root/minor_review** under Li Botao.
