# A uniform bound on single-site occupation by a chiral overlap kernel

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**8609bef29759ff6a5b72832e53b27aed12bca160**.

## 1. A one-site bound on the original kernel

Use the [admitted support §1](gauge_weight.md)
**b48862a87ad76d1e70707bb647f582671a73238f**,
the [thermal Majorana measure §§1–3](measure_and_chiral.md)
**1fd51842e3580d4434ec28a75565c891257b1d13**
and the [low-mode forms (2)–(3)](plaquette_low_mode_count.md)
**eabdc56e95619b72c8ac73711bea90fe9a2a365f**.
The [November Wilson frame, lines 37–48 and 128–216](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L37-L216)
**db71bd3e8cf38dc64154e75552717e434acbc64d**
fixes the stencil and the mixed-pair estimate.
Take $N=32\cdot3^j$, $j\ge0$, $V=N^4$, periodic gauge
and spatial spin, antiperiodic time. The following
bound holds on every field in the closed gauge support.
It uses the adjoint representation, the full half
overlap $D$ and the unmodified site norm.

Write $L$ for the sum of the four covariant differences
$1-(T_i+T_i^*)/2$ with the unitary forward shifts
$T_i$ including the seam. For the minus-one Wilson
operator $H_0$ in the low-mode forms put
$S=(H_0^*H_0)^{1/2}$ and $X=(H_0H_0^*)^{1/2}$.
The adjoint face chord is at most $1/60$, hence
$S,X\ge 1/\sqrt2$ by the six-pair bound with
constant thirty. As $2D=1+H_0 S^{-1}$,

$$
 L=2DSD^*+1-(S+X)/2 .
$$

For any unit column $z$ in $\ker D$ we have $D^*z=0$
by normality, so

$$
            \langle z,Lz\rangle\le1-1/\sqrt2<293/1000 .
$$

We show, uniformly in the site $x$,

$$
      \boxed{\displaystyle |z(x)|^2
                  \le\frac{203629}{2000000}<\frac19 .}               \tag{1}
$$

Let $t=1/32$ and use the positive inverse $(L+t1)^{-1}$.
For a unit spin-color column $v$ at $x$, Cauchy–Schwarz
in the form of $L+t1$ gives

$$
 |v^* z(x)|^2
  \le (293/1000+t)\left\|[(L+t1)^{-1}](x,x)\right\| .
$$

Divide the sum of the eight oriented shifts by eight
to obtain the Hermitian contraction
$P=\sum_{i\ {\rm axes}}(T_i+T_i^*)/8$.
Write $P_0$ for its free scalar periodic counterpart
and $\rho=4/(4+t)$. We have $L=4(1-P)$, and the
path expansion by unitarity gives
$\|P^n(x,x)\|\le P_0^n(x,x)$ including winding.
Odd returns vanish since $N$ is even. Even return
probabilities are nonincreasing by the scalar
spectral theorem on $[-1,1]$. For $0\le n\le15$
we have $2n<N$, hence no wraparound returns and

$$
 P_0^{2n}(x,x)=8^{-2n}
       \sum_{\substack{0\le i\le n\\{\rm return\ pairs\ in\ first\ plane}}}
         \binom{2n}{2i}\binom{2i}{i}^{\!2}
                              \binom{2n-2i}{n-i}^{\!2} .
$$

Indeed choose the steps in the first two coordinate
directions. In each plane use coordinates given by
the sum and difference of the two original ones.
Every planar step then chooses two independent signs
and each sign sequence must be balanced.

The Neumann series therefore gives the rational bound

$$
 \left\|[(L+t1)^{-1}](x,x)\right\|
  \le\frac{1}{4+t}\left(
   \sum_{\substack{0\le n<15\\{\rm even\ returns}}}
                  \rho^{2n}P_0^{2n}(x,x)
    +\frac{\rho^{30}}{1-\rho^2} P_0^{30}(x,x)
           \right)<\frac{157}{500}.
$$

The last comparison follows by direct integer
multiplication with $\rho=128/129$.
Taking the supremum over $v$ proves (1), since
$(293/1000+1/32)157/500=203629/2000000$.

## 2. Occupation at a prescribed site

Fix a chirality. Use [the position law (1)–(6)](overlap_chiral_positions_dec15.md)
**c480bc750f47d20342d9b38fca2e3aedcc6e1d87**.
Keep the positive Majorana exponent, charge orientation
and all centered line factors. At degree $d=2k\ge2$
only a kernel of exactly $4k$ complex zero modes solely
of that chirality contributes. Use its paired isometric
frame $E$ and let $H_{\mathbf1_x}=E^*\mathbf1_x E$
be the compression of the indicated site projection,
with $x$ identified with its fine-grid position on the
unit torus.
Here $\tau$ denotes half the complex trace. From (1)
on **every** unit kernel column and the presence of
three quaternionic lines at each site,

$$
 0\le H_{\mathbf1_x}\le\frac{203629}{2000000}\,1,\qquad
 \tau H_{\mathbf1_x}\le\frac{610887}{2000000}<1/3 .                  \tag{2}
$$

The trace bound uses rank at most three over the
quaternions, independently of $k$. The ordered
positions $X_1,\ldots,X_d$ sampled at fixed links
by the position law have expected count
$\tau H_{\mathbf1_x}$ at $x$. Their conditional
one-site marginal is $\tau H_{\mathbf1_x}/d$.
This is a bound before any averaging in the gauge
variables. The corresponding integrated marginal
is exactly uniform by translation covariance.

For example at $d=2$ let $\lambda_1,\lambda_2$ at
a given site be the two eigenvalues of $H_{\mathbf1_x}$
counted once per quaternionic line. The conditional
probability that both positions equal that site is
$\lambda_1\lambda_2$ by the count polynomial. Thus

$$
 \Pr(X_1=X_2\mid U)
 \le\frac{203629}{2000000}
    \sum_{x\ {\rm sites}}\frac{\tau H_{\mathbf1_x}}2
           =\frac{203629}{2000000}.
$$

The inequality is also valid after integrating with
the original reduced weight. It controls exact
coincidence. It does not bound the mass within a
fixed physical distance as the mesh is refined.

[Exact checks](check_overlap_site_occupation_dec15.py)
verify the integer return counts, tail and compression
constants and the occupation bound.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
