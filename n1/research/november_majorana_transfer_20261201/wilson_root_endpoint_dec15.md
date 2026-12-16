# Wilson propagation, subthreshold current weight and the inverse square-root endpoint

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**e44ad93339fb660ee185daee73dc0e9892415fd5**.

## 1. Original signed coefficients

Use [the sparse penalty (1)–(7)](wilson_sparse_penalty_dec15.md)
**eed16f661b8650a2cd661968ba8d7b10f1b909d4**
at **6a92bc5ecbf8f89f045ba12a94582bf39e84c3bc**.
The radius-five test there includes the outward faces
of the graph-distance-four neighborhood. The previous
radius-four version would omit a face with base
$x+4e_i$ moving in axes $i,j$, where $e_i$ is a
positive coordinate step and $j\ne i$.

Keep the full original integral $I^\eta$ with negative
Wilson–Majorana exponent, original charge divisor, periodic
gauge links and all sixteen real spin sign choices.
Take every sufficiently large integer $N$, $V=N^4$,
$\beta=4/g^2$ with $\beta/\log N$ in a fixed compact
positive interval. Put $Z_\eta=I^\eta[1]$, $Z_4$ for
four antiperiodic signs and $Z_1$ for antiperiodic time
only. Use [the restoration and product bounds §§1–5](wilson_root_scale_dec15.md)
**d96aab5bf4458125b79e466254d1495469ef5fe0**
at **057235d39b16c83e4a13cfa824228cd58bb40fef**.
Fix $0<\xi<1/2$, $\epsilon>0$, $\sigma=\xi/16$,
$A\ge\max(10^8,1000/\sigma)$. With $R$ the sparse
penalty degree bound, take

$$
 \ell=1+\log\beta,\qquad
 K_*/\sqrt\beta\le u=|m|\le1/2592,\qquad
 E_*=|\log(1+m)|,\qquad L=8\lceil R\ell^7/8\rceil .
$$

Here $K_*$ is sufficiently large and fixed. Then

$$
 \boxed{\begin{aligned}
  0&\le1-Z_\eta/Z_4\le e^{-(1-\xi)E_*N},\\
  \frac1{Z_\eta}\left|I^\eta\!\left[
           P\prod_{i=1}^{2h}\lambda(r_i)\right]\right|
   &\le C_{h,\xi} u^{-h}
      e^{\epsilon k+C(p+\Lambda/L)-(1-\xi)E_*D}
                  \prod_{i=1}^{2h}\|r_i\|_2 .
 \end{aligned}}                                                     \tag{1}
$$

Here $P$ has $k$ ordinary factors and $p$ fixed-endpoint
transport entries of total length $\Lambda$ as in
sparse penalty §1. For fixed $h$ the $r_i$ are ordered
deterministic Majorana rows on arbitrary supports, also
allowing the stated fixed-cube polynomial multipliers.
Use the full Euclidean norms and supports of the
deterministic lists. $D$ is the least sum of the
paired distances over matchings, zero for the empty
matching, using minimum distance of supports and maximum
shortest cyclic distance on sites. For deterministic
site rows at arbitrary $h$ replace
$C_{h,\xi}u^{-h}e^{-(1-\xi)E_*D}$ by
$2(Cu^{-5})^h e^{-E_*D/200000}$. The constants including
$K_*$ may depend on fixed $h$ only in the fixed-degree
estimate. Odd total degree vanishes.

To verify the application of restoration, the site
function is now tied to chosen boxes. In
[the fixed-link identities (3), (4), (6)](wilson_onsite_propagation_dec13.md)
**53926e898560127caa892216830ed95bde90a012**,
all seams at fixed links use that same function.
It has no hopping terms, commutes with the site
charge times chirality and preserves the skew
congruence. The singular bound (5) of sparse penalty
holds even when the original matrix has a kernel.
The Neumann expansion of the shifted inverse has
the old finite hop range per step. The larger link
support of the diagonal entries cannot change the
lift signs. In the comparison of traces the
leading coefficients at infinity are again equal.

For each open system or marked collection restore
the remaining shifted Pfaffian to $I^\eta$ with
$1-\mathrm i q_x\lambda_1\lambda_2$ per shifted pair
in its ordered charge basis. This lists at most
twelve potentials per site even including the
potential on each pair edge. The enlarged-box
polynomial in $q_x$ occurs only at its initial
corner. Thus the fixed site multiplicity is exactly
the one required in sparse penalty §5. Apply (7)
there to the complete term before bounding by
unrestricted numerical sums.

For the first passages of levels spaced by
$S+1$, $S=\lceil A\log\beta/E_*\rceil$, the selected
starting radius is now $4R$. There are still at most
$C(1+R/(S+1))$ selected cubes through each site per
selected path, by projection onto an arc of length
$8R$ instead of $6R$, including the last step and
two extra residuals. The ratio is bounded independently
of $K_*$. One winding suffices for the partition
comparison and at most $h$ paths for the open estimate.
All numerical prices and $\tau=1-8\sigma=1-\xi/2$
of restoration §3 persist. Explicitly the weighted
residual sum at heights through $\beta^2$ is at most

$$
 C\beta^3(\beta^{-5\sigma A}+\beta^{-3A/200000})
                \le\beta^{-100}.
$$

A nonfinal inverse and pair with possible reinsertion
cost at most $C\beta^{2A}\beta^{-30A}$. A final inverse
at fixed endpoints costs $C_\sigma/u$. For endpoint
blocks keep the direct matrix element. In other terms
the loss $Cw^4\le C\beta^2$, $w=\lceil1/u\rceil$,
is paid by one residual or internal pair. For the
arbitrary-degree bound use no selected cubes on open
paths and the four-dimensional ordinary row sum
$C u^{-5}$, as in restoration §4. At heights $t>\beta^2$
a trace difference requires a residual, costing
$C/t^2$ with its final inverse.

Consequently the absolute partition difference in
$Z_4$ units costs at most

$$
 CV\beta^{3A}e^{-\tau E_*N}
                \exp\!\left(CV\beta^{3A}e^{-E_*N/200000}\right).
$$

Since $E_*N/\log N\to\infty$, reality and the empty
reflection bound prove the first line of (1).
The open weighted sums give $C_\sigma/u$ per path in
boxes. The remaining box kernel has bounded row and
column sums since $w^2<N$, $E_*w\ge1/2$. Summation
of box restrictions by Cauchy–Schwarz and
$Z_4/Z_\eta\le2$ give the second line, as in that
same §4. There is no translation average of the
auxiliary boxes in these identities.

## 2. Rare current transitions

Let $p_\pm$ be the even and odd probabilities in
the physical thermal partition $Z_N=Z_1$, using
the plus sign for even. Set $x=e^{-(1-\xi)E_*N}$.
From (1) and the thermal parity identity,

$$
  0<2p_-=1-Z_{\rm periodic}/Z_1\le x/(1-x),\qquad
  \frac{p_-}{p_+}\le\frac{x}{2-3x}\le x .
$$

Use the full centered clover–gluino row $R$ in
[balanced derivatives (1)–(6)](wilson_balanced_derivatives_dec14.md)
**f41a57a5a74ffc8eea959369157cdefe5a646198**,
where $R$ now denotes a unit combination of the
eight outputs divided by $g$, with both placements
and spatial profile $N^{-3/2}$. For parity
$\sigma=+,-$ here the conditional transition measure
$\mu_{\sigma,R}$ puts weight
$|R_{ji}|^2\lambda_i^N/(p_\sigma Z_N)$ at
$E=\log(\lambda_i/\lambda_j)$ for each transition
from transfer state $i$ of parity $\sigma$ to the
opposite state $j$. The $\lambda_i$ are transfer
eigenvalues. Both probabilities are positive by
the cited §1. The measures have uniformly bounded
mass by that §2, also for the adjoint. Detailed
balance now gives, on every real cut $y$,

$$
 \boxed{\begin{aligned}
 \mu_{+,R}((-\infty,y])
  &=\frac{p_-}{p_+}\int_{E\le y}
                  e^{NE}\,d\mu_{-,R^\dagger}(-E)\\
  &\le C\exp\!\left(-N((1-\xi)E_*-y)\right).
 \end{aligned}}                                                     \tag{2}
$$

The reflected measure denotes pushforward under
energy reversal. Thus even after including the
minority contribution, for $0\le y\le(1-\xi)E_*$,

$$
 p_+\mu_{+,R}((-\infty,y])+p_-\mu_{-,R}((-\infty,y])
                \le C e^{-N((1-\xi)E_*-y)} .
$$

For example if $u\sqrt\beta\to\infty$ on the cap,
at any fixed $0\le\theta<1$ the logarithm of this
last left side at $y=\theta E_*$ divided by $NE_*$
has limit superior at most $-(1-\theta)$, counting
zero weight as log minus infinity. Use (2) first
at each fixed $\xi<\min(1/2,1-\theta)$, then send
$\xi$ to zero. This does not bound the odd
conditional law alone by the same exponential.

## 3. The physical clock

Now take $3\mid N$, $\beta=4/g^2=4\log N$, $t=N/3$.
Keep the mixed determinant $\widehat\delta_t$ and
numerator $P_t$ of restoration §5, with the original
two independent integrations, point probe, spatial
sink, both clover placements and centered unit
difference. Let $\alpha_*=2G_0+4I_W$ denote the
magnitude of the [one-loop mass coefficient §1](wilson_one_loop_exclusion_dec13.md)
**8356333b95a52ba2c8135ff5ea0c855ca514ebca**.
On the entire cap $|m|\le1/2592$, for every fixed
$\kappa>0$ there is a fixed constant $K_*$ such that
eventually

$$
 \boxed{\begin{gathered}
 \max\left(\frac{N^9|\widehat\delta_t|}{Z_N^2g^4},
           \frac{N^{10}|P_t|}{Z_N^2g^4}\right)\ge\kappa\\
 \Longrightarrow\qquad
       -K_*/\sqrt\beta<m
          \le-\alpha_*g^2+C_\kappa g^{2+1/100}.
 \end{gathered}}                                                     \tag{3}
$$

Indeed $a=N^{-1}\log(p_+/p_-)\ge(1-\xi)E_*$ in
the range of (1) by §2. Using balanced derivatives
(6) for orders zero and one and
[spectral rate (1)](wilson_spectral_rate_dec15.md)
**c5f9acd7ae0dde98a537873ceb39a8d85fe0964b**
gives restoration (4) now on this entire range,

$$
 \frac{1}{Z_N^2g^4}
 \left(\frac{|\widehat\delta_t|}{E_*+1/t}
      +\frac{|P_t|}{(E_*+1/t)^2}\right)
 \le C e^{-2(1-\xi)E_*t}
       \left(t^{-4}+
        \left(\frac{\ell}{\lfloor\beta^{1/12}\rfloor}\right)^{1/4}
       \right)^2 .                                                   \tag{4}
$$

Each product costs two current readings and respectively
one and two differences. The replacement of $a$ uses
monotonicity of $(v+1/t)^j e^{-vt}$ for $j=0,1$,
$v\ge0$. With $\xi=1/4$ the maximum in (3) consequently
tends uniformly to zero on $u\ge K_*/\sqrt\beta$,
since $E_*t\ge NK_*/(6\sqrt\beta)$. The right endpoint
is [moving exclusion (2)](wilson_moving_exclusion_dec15.md)
**1404a44f59046f1b6c84db17166b9c9de54104bd**.
No division by $\widehat\delta_t$ occurs.

Thus on any sequence satisfying either floor, eventually

$$
  \alpha_*g^2-C_\kappa g^{2+1/100}
                   \le |m|<K_*g/2,\qquad m<0 .
$$

The lower bound for $|m|$ is of order $g^2$, the
upper bound of order $g$. In particular the proof
does not imply $\sqrt\beta\,|m|\to0$.

## 4. Consequence for separated odd tests

With fixed $h$ and $k,p$ bounded, take two odd row
groups at distance at least $\rho N$ for fixed
$\rho>0$, and allow $\Lambda\le C N$. Each matching
has a crossing, so $D\ge\rho N$. Along the range in
(1) the contribution of any sum with total absolute
coefficient times row norms bounded by $N^d$ for
fixed $d$ tends to zero, using

$$
 \frac{N/L}{uN}=\frac1{uL}\to0,\qquad
              \frac{\log N}{uN}\to0 .
$$

If one such sum on the cap has a strictly positive
lower limit in modulus, it therefore requires
$|m|<K_*/\sqrt\beta$ eventually. Equivalently under
the dense odd-sector and common supercharge hypotheses
of onsite propagation §5, a nonzero translation
generator requires a bound of this form. Indeed if
$\sqrt\beta\,|m|$ were unbounded, take a subsequence
diverging to infinity. Every fixed odd test from
that span has zero reflected norm on the subsequence,
even if the fixed thresholds differ from test to test.
Density and bounded parity projection would remove
the odd subspace, forcing the odd charges, and by the
mixed algebra the closed translation generators, to
vanish.

For example take the same bare mass at a diverging
integer separation $t_N$ in the interval of
[the signed zero theorem (1)](wilson_signed_clock_roots_dec13.md)
**4b2d1a8a98464eb35baac35a75947aeca4881e90**.
If it is a zero there and meets either physical floor
of (3), then

$$
 t_N^4 |m|\longrightarrow21/2,\qquad
 \liminf\frac{t_N}{\beta^{1/8}}\ge
                 \left(\frac{21}{2K_*}\right)^{1/4}.
$$

This uses only the stated short-time interval of
that theorem. A floor at the prescribed separation,
the retained negative sign, a common trajectory and
a two-sided one-loop law remain open.

[Exact checks](check_wilson_root_endpoint_dec15.py)
test the new selection radius, parity reversal,
the physical product weights and clock powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
